#!/usr/bin/env python3
"""Continue the Chapter 7 team memory over MCP: transactions 11-13.

Run after `sh ch07/load_complete.sh team.db`. The script checkpoints the
first evening (tx 11), derives a layout from the format preference and saves
an answer over it (tx 12), then applies the user's correction (tx 13) and
checks the saved answers. It refuses a file that is not at transaction 10.
"""
import argparse
import json
import os
from pathlib import Path
import shutil
import tempfile

from capstone import Client, iri, require

LAYOUT = 'SELECT ?layout WHERE { v:draft1 v:layout ?layout }'


def continue_session(client, show=print):
    """Write transactions 11-13 and return the stale-answer report."""
    tx = client.rows('SELECT (MAX(?t) AS ?n) WHERE { ?e tm:txAdded ?t }', {'kind': 'history'})
    if int(tx[0]['n']['tx']) != 10:
        raise SystemExit('team_session.py: expected a fresh ten-transaction team fixture')
    steps = [
        ('checkpoint', {'name': 'end-of-day-1'}),
        ('derive', {'s': iri('draft1'), 'p': iri('layout'), 'o': iri('slideDeck'), 'support': [2]}),
        ('save_answer', {'name': 'draft-layout', 'language': 'sparql', 'text': LAYOUT}),
        ('supersede', {'eid': 2, 'patch': {'o': iri('markdown'),
                                           'validFrom': '2026-12-01T08:00:00Z'}}),
        ('check_answers', {}),
    ]
    results = {}
    for tool, args in steps:
        results[tool] = client.call(tool, **args)
        shown = results[tool].get('answer', results[tool])
        shown = {k: shown[k] for k in ('eid', 'name', 't', 'status', 'dependencies', 'old',
                                       'retracted', 'invalidations') if k in shown}
        show(f'{tool}: {json.dumps(shown)}')
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('db', type=Path, help='team.db written by ch07/load_complete.sh')
    parser.add_argument('--mcp', default=os.environ.get('TIRAMEMSU_MCP') or 'tiramemsu-mcp')
    args = parser.parse_args()
    require(args.db.exists(), f'{args.db} does not exist; run ch07/load_complete.sh first')
    with tempfile.TemporaryDirectory(prefix='team-session-') as tmp:
        client = Client(shutil.which(args.mcp) or str(Path(args.mcp).resolve()), Path(tmp), db=args.db.resolve())
        try:
            continue_session(client.start('book-team-session'))
        finally:
            client.close()


if __name__ == '__main__':
    main()
