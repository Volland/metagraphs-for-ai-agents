#!/usr/bin/env python3
"""One memory loop: extract -> gate -> write -> select -> answer -> cite-check.

With ANTHROPIC_API_KEY set, a model extracts proposals and writes the answer.
Without it, the loop replays capstone-input.json and uses the template answer.
"""
import json, os, re, shutil, sys, tempfile
from pathlib import Path
from capstone import (HERE, Client, answer, gate, iri, require, select_context,
                      serialize, statement)

MODEL = 'claude-sonnet-5-5'
LLM = None
if os.environ.get('ANTHROPIC_API_KEY'):
    import anthropic
    LLM = anthropic.Anthropic()
EXTRACT = ('Return JSON only: {"proposals": [{"subject": "report1", "predicate": "format", '
           '"object": FORMAT, "quote": EXACT SUBSTRING OF TURN}]}, one per format the user '
           'asks for, or an empty list.\nTURN: ')
QUESTION = 'Which format should report1 use? Cite statement IDs as [#id].'

def ask(prompt):
    reply = LLM.messages.create(model=MODEL, max_tokens=2048, messages=[
        {'role': 'user', 'content': prompt}])
    require(reply.stop_reason != 'refusal', 'model declined the request')
    return ''.join(b.text for b in reply.content if b.type == 'text')

def extract(turn_id, text, replay):
    if not LLM:
        return [p for p in replay if p['turn'] == turn_id]
    found = json.loads(re.search(r'\{.*\}', ask(EXTRACT + text), re.S).group())
    return [dict(p, turn=turn_id) for p in found['proposals']]

def write(client, p, current):
    if current is None:
        eid = client.call('assert', s=iri(p['subject']), p=iri(p['predicate']), o=iri(p['object']))['eid']
        client.call('assert', s=statement(eid), p=iri('source'), o=iri(p['turn']))
        return eid
    eid = client.call('supersede', eid=current, patch={'o': iri(p['object'])})['eid']
    src = client.rows(f'SELECT ?e WHERE {{ <urn:tiramemsu:stmt:{eid}> v:source ?s ~ ?e }}')
    client.call('supersede', eid=src[0]['e']['stmt'], patch={'o': iri(p['turn'])})
    return eid

def respond(context):
    if not LLM:
        return answer(context)
    text = ask(serialize(context) + '\nQUESTION: ' + QUESTION)
    return {'text': text, 'citations': [int(n) for n in re.findall(r'\[#(\d+)\]', text)]}

def run(client, fixture):
    turns = {t['id']: t['text'] for t in fixture['turns']}
    current, current_format = None, None
    for turn_id, text in turns.items():
        client.call('assert', s=iri(turn_id), p=iri('text'), o=text)
        for p in extract(turn_id, text, fixture['proposals']):       # 1. extract
            reason = gate(p, turns)                                  # 2. gate
            print(f"{'accept' if reason is None else 'REJECT ' + reason:30} {turn_id} {p['object']}")
            if reason is None and p['object'] != current_format:
                current, current_format = write(client, p, current), p['object']  # 3. write
    context = select_context(client)                                 # 4. select
    print(serialize(context))
    result = respond(context)                                        # 5. answer
    cited, allowed = set(result['citations']), {r['id'] for r in context}
    ok = cited <= allowed and (bool(cited) or not context)           # 6. cite-check
    print(f"ANSWER: {result['text']}\nCITE-CHECK: {'PASS' if ok else 'FAIL'} cited {sorted(cited)}, "
          f"allowed {sorted(allowed)} ({'live model ' + MODEL if LLM else 'replay and template'})")
    return ok

if __name__ == '__main__':
    mcp = os.environ.get('TIRAMEMSU_MCP') or 'tiramemsu-mcp'
    with tempfile.TemporaryDirectory(prefix='live-loop-') as tmp:
        client = Client(mcp, Path(tmp)).start('book-live-loop')
        try:
            ok = run(client, json.loads((HERE / 'capstone-input.json').read_text()))
        finally:
            client.close()
    sys.exit(0 if ok else 1)
