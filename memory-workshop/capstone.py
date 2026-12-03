#!/usr/bin/env python3
"""Replay a complete memory loop through Tiramemsu 0.13.0 MCP; no live LLM call."""
import argparse
import json
import os
from pathlib import Path
import queue
import shutil
import subprocess
import tempfile
import threading

HERE = Path(__file__).resolve().parent
PREFIX = 'urn:tiramemsu:v:'

def iri(name):
    return {'iri': PREFIX + name}

def statement(eid):
    return {'iri': f'urn:tiramemsu:stmt:{eid}'}

def require(condition, message):
    if not condition:
        raise AssertionError(message)

class Client:
    """Minimal client for the pinned server's 2025-06-18 stdio interface."""
    def __init__(self, binary, output, db=None):
        self.trace = []
        self.serial = 0
        self.stderr = (output / 'server.log').open('w')
        self.process = subprocess.Popen(
            [binary, '--db', str(db or output / 'memory.db')], stdin=subprocess.PIPE,
            stdout=subprocess.PIPE, stderr=self.stderr, text=True, bufsize=1)
        self.responses = queue.Queue()
        def read():
            for line in self.process.stdout:
                self.responses.put(line)
            self.responses.put(None)
        self.reader = threading.Thread(target=read, daemon=True)
        self.reader.start()

    def rpc(self, method, params, notification=False):
        self.serial += 1
        request = {'jsonrpc': '2.0', 'method': method, 'params': params}
        if not notification:
            request['id'] = self.serial
        self.process.stdin.write(json.dumps(request) + '\n')
        self.process.stdin.flush()
        if notification:
            return None
        while True:
            try:
                raw = self.responses.get(timeout=20)
            except queue.Empty as exc:
                raise RuntimeError('MCP response timed out; inspect server.log') from exc
            if raw is None:
                raise RuntimeError('MCP server exited; inspect server.log')
            response = json.loads(raw)
            if response.get('id') == self.serial:
                break
        self.trace.append({'request': request, 'response': response})
        if 'error' in response:
            raise RuntimeError(response['error'])
        return response['result']

    def call(self, tool, **arguments):
        result = self.rpc('tools/call', {'name': tool, 'arguments': arguments})
        if result.get('isError'):
            raise RuntimeError(result)
        return result['structuredContent']

    def rows(self, text, view=None):
        args = {'language': 'sparql', 'text': text}
        if view:
            args['view'] = view
        return self.call('query', **args)['result']['rows']

    def start(self, name='book-capstone'):
        handshake = self.rpc('initialize', {'protocolVersion': '2025-06-18', 'capabilities': {},
                             'clientInfo': {'name': name, 'version': '1'}})
        require(handshake['serverInfo']['version'] == '0.13.0', 'requires MCP server 0.13.0')
        require(handshake['protocolVersion'] == '2025-06-18', 'unexpected negotiated protocol')
        self.rpc('notifications/initialized', {}, notification=True)
        return self

    def close(self):
        self.process.stdin.close()
        try:
            self.process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            self.process.kill()
            self.process.wait()
        self.reader.join(timeout=1)
        self.stderr.close()
        self.process.stdout.close()


def gate(proposal, turns):
    """Small allowlist gate. A substring check alone does not establish entailment."""
    if proposal.get('turn') not in turns:
        return 'unknown turn'
    if not proposal.get('quote') or proposal['quote'] not in turns[proposal['turn']]:
        return 'quote not in turn'
    if (proposal.get('subject'), proposal.get('predicate')) != ('report1', 'format'):
        return 'unknown subject or predicate'
    if proposal.get('object') not in {'slides', 'markdown'}:
        return 'unsupported format'
    return None


def select_context(client):
    """Current format claims, each bound to its statement ID and source turn."""
    selected = client.rows('''SELECT ?id ?format ?source ?text WHERE {
       v:report1 v:format ?format ~ ?id . ?id v:source ?source . ?source v:text ?text }''')
    return [{'id': r['id']['stmt'],
             'format': r['format']['iri'].removeprefix(PREFIX),
             'source': r['source']['iri'].removeprefix(PREFIX), 'text': r['text']} for r in selected]


def serialize(context):
    return 'MEMORY: cite only the supplied statement IDs.\n' + '\n'.join(
        f"[#{r['id']}] report1 format {r['format']}; source {r['source']}: {r['text']}" for r in context)


def answer(context):
    if not context:
        return {'text': 'I cannot determine the current report format.', 'citations': []}
    require(len(context) == 1, 'ambiguous context requires a separate resolution policy')
    row = context[0]
    return {'text': f"Use {row['format']} for report1.", 'citations': [row['id']]}


def check_answer(candidate, context):
    """Exact template contract, not general natural-language entailment verification."""
    return candidate == answer(context)


def run(binary, output, fixture_path):
    fixture = json.loads(fixture_path.read_text())
    (output / 'input.json').write_text(json.dumps(fixture, indent=2) + '\n')
    turns = {t['id']: t['text'] for t in fixture['turns']}
    accepted, decisions = [], []
    for proposal in fixture['proposals']:
        reason = gate(proposal, turns)
        decisions.append({'proposal': proposal, 'accepted': reason is None, 'reason': reason})
        if reason is None:
            accepted.append(proposal)
    require([p['object'] for p in accepted] == ['slides', 'markdown'], 'unexpected accepted sequence')
    require(len(decisions) - len(accepted) == 2, 'expected two rejected proposals')
    (output / 'gate.json').write_text(json.dumps(decisions, indent=2) + '\n')
    print('GATE: 2 accepted, 2 rejected')
    client = Client(binary, output)
    try:
        client.start()
        for name, text in turns.items():
            client.call('assert', s=iri(name), p=iri('text'), o=text)
        first, corrected = accepted
        old = client.call('assert', s=iri(first['subject']), p=iri(first['predicate']), o=iri(first['object']))
        old_id = old['eid']
        client.call('assert', s=statement(old_id), p=iri('source'), o=iri(first['turn']))
        derived = client.call('derive', s=iri('draft1'), p=iri('layout'), o=iri('slideDeck'), support=[old_id])
        query = 'SELECT ?layout WHERE { v:draft1 v:layout ?layout }'
        saved = client.call('save_answer', name='draft-layout', language='sparql', text=query)
        require(saved['answer']['status'] == 'fresh', 'initial saved answer must be fresh')
        before_tx = derived['t']
        print('STORE: slides recorded with source turn1; slideDeck derived')
        new = client.call('supersede', eid=old_id, patch={'o': iri(corrected['object'])})
        invalidations = client.call('check_answers')['invalidations']
        require(any(x['name'] == 'draft-layout' and x['status'] == 'stale' for x in invalidations),
                'correction must invalidate the saved answer')
        require(client.rows(query) == [], 'old derived layout must disappear from the live view')
        print('CORRECT: markdown replaces slides; saved layout is stale')
        new_id = new['eid']
        source_query = f'SELECT ?source ?e WHERE {{ <urn:tiramemsu:stmt:{new_id}> v:source ?source ~ ?e }}'
        replayed = client.rows(source_query)
        require(len(replayed) == 1 and replayed[0]['source'] == iri('turn1'), 'expected replayed source')
        source_id = replayed[0]['e']['stmt']
        client.call('supersede', eid=source_id, patch={'o': iri(corrected['turn'])})
        require(client.rows(source_query)[0]['source'] == iri('turn2'), 'correction provenance must change')
        print('PROVENANCE: replayed turn1 source replaced by turn2')
        earlier = client.rows('SELECT ?format WHERE { v:report1 v:format ?format }',
                              {'kind': 'asOf', 'tx': before_tx})
        require(earlier == [{'format': iri('slides')}], 'historical preference must survive')
        earlier_sources = client.rows('''SELECT ?source WHERE {
            v:report1 v:format v:slides ~ ?e . ?e v:source ?source }''',
            {'kind': 'asOf', 'tx': before_tx})
        require(earlier_sources == [{'source': iri('turn1')}], 'historical source must survive')
        print('HISTORY: earlier view still returns slides')
        client.call('derive', s=iri('draft1'), p=iri('layout'), o=iri('markdownDocument'), support=[new_id])
        refreshed = client.call('refresh_answer', name='draft-layout')
        require(refreshed['answer']['status'] == 'fresh', 'recomputed saved answer must be fresh')
        require(client.rows(query) == [{'layout': iri('markdownDocument')}], 'new derivation missing')
        context = select_context(client)
        require(context == [{'id': new_id, 'format': 'markdown', 'source': 'turn2', 'text': turns['turn2']}],
                'context must keep each claim bound to its current source')
        prompt = serialize(context)
        (output / 'context.json').write_text(json.dumps(context, indent=2) + '\n')
        (output / 'prompt.txt').write_text(prompt + '\nQUESTION: Which format should report1 use?\n')
        result = answer(context)
        require(check_answer(result, context), 'answer must match the template contract')
        require(not check_answer({'text': 'Use slides for report1.', 'citations': [old_id]}, context),
                'stale answer must fail')
        require(not check_answer({'text': result['text'], 'citations': [999999]}, context),
                'unknown citation must fail')
        require(check_answer(answer([]), []), 'empty context must abstain')
        (output / 'answer.json').write_text(json.dumps(result, indent=2) + '\n')
        print('RETRIEVE: one current claim with its source and statement ID')
        print('ANSWER: ' + result['text'])
        print('CHECK: stale answer and unknown citation rejected; empty context abstains')
        print('CAPSTONE PASS (replay proposals and template answer; no live LLM evaluation)')
    finally:
        client.close()
        (output / 'mcp-trace.json').write_text(json.dumps(client.trace, indent=2) + '\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mcp', default=os.environ.get('TIRAMEMSU_MCP') or 'tiramemsu-mcp')
    parser.add_argument('--output', type=Path, help='new directory for DB, transcript, trace, context and answer')
    parser.add_argument('--fixture', type=Path, default=HERE / 'capstone-input.json')
    args = parser.parse_args()
    binary = shutil.which(args.mcp) or str(Path(args.mcp).resolve())
    if args.output:
        args.output.mkdir(parents=True, exist_ok=False)
        run(binary, args.output, args.fixture)
    else:
        with tempfile.TemporaryDirectory(prefix='book-capstone-') as tmp:
            run(binary, Path(tmp), args.fixture)

if __name__ == '__main__':
    main()
