#!/usr/bin/env python3
"""Ask five statement-level questions of the Chapter 7 team memory.

Loads ch07/load_complete.sh into a temporary file, continues the session
(transactions 11-13, team_session.py), and compares each answer with the
expected statement IDs. A check on a fixed fixture, not a benchmark.
"""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

from capstone import Client, require
from team_session import continue_session

COMPANION = Path(__file__).resolve().parents[1]
DISTRUSTED = 'v:arxiv'


def ids(rows, var='e'):
    return sorted(r[var]['stmt'] for r in rows)


def questions(client, saved):
    q = client.rows
    stale = saved['check_answers']['invalidations']
    contested = q('''SELECT ?k ?a ?b ?by ?note WHERE { ?a v:conflictsWith ?b ~ ?k .
                     ?k v:by ?by . OPTIONAL { ?k v:resolvedAs ?note ~ ?n } }''')
    format_query = 'SELECT ?e WHERE { v:report1 v:format ?f ~ ?e }'
    return [
        (f'Which beliefs rest on {DISTRUSTED}, a source we now distrust?',
         ids(q(f'SELECT ?e WHERE {{ ?s ?p ?o ~ ?e . ?e v:source {DISTRUSTED} }}')), [18]),
        ('Which saved answers are stale, and which retraction caused it?',
         [(x['name'], x['cause'], x['event']['eid']) for x in stale],
         [('draft-layout', 'supportRetracted', 58)]),
        ('Which claims are contested, by whom, and is the dispute resolved?',
         [(r['k']['stmt'], r['a']['stmt'], r['b']['stmt'], r['by']['iri'].rsplit(':', 1)[1],
           'note' in r) for r in contested],
         [(47, 41, 18, 'critic', True)]),
        ('Which format statement held at end-of-day-1 (tx 11), and which holds now?',
         (ids(q(format_query, {'kind': 'asOf', 'tx': 11})), ids(q(format_query))), ([2], [60])),
        ('Which statement gives LoCoMo a year? (expected: none, so abstain)',
         ids(q('SELECT ?e WHERE { v:LoCoMo v:year ?y ~ ?e }')), []),
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tm', default=os.environ.get('TM') or 'tm')
    parser.add_argument('--mcp', default=os.environ.get('TIRAMEMSU_MCP') or 'tiramemsu-mcp')
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix='team-questions-') as tmp:
        db = Path(tmp) / 'team.db'
        subprocess.run(['sh', str(COMPANION / 'ch07/load_complete.sh'), str(db)],
                       env={**os.environ, 'TM': shutil.which(args.tm) or str(Path(args.tm).resolve())},
                       check=True, capture_output=True, text=True)
        client = Client(shutil.which(args.mcp) or str(Path(args.mcp).resolve()), Path(tmp), db=db)
        try:
            saved = continue_session(client.start('book-team-questions'), show=lambda _: None)
            results = questions(client, saved)
        finally:
            client.close()
    for n, (question, got, expected) in enumerate(results, 1):
        print(f'{"PASS" if got == expected else "FAIL"} Q{n} {question}\n       {got}')
    passed = sum(got == expected for _, got, expected in results)
    print(f'{passed}/{len(results)} statement-level answers match (fixed fixture, not a benchmark)')
    require(passed == len(results), 'unexpected answer')


if __name__ == '__main__':
    main()
