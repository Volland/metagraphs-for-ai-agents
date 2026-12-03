#!/usr/bin/env python3
"""Check the book's complete memory fixture and occurrence semantics in temp files."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

COMPANION = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tm', default=os.environ.get('TM') or 'tm')
    args = parser.parse_args()
    tm = shutil.which(args.tm) or str(Path(args.tm).resolve())
    def run(*cmd):
        return subprocess.run(cmd, check=True, capture_output=True, text=True).stdout
    version = run(tm, '--version').strip()
    if version != 'tm 0.13.0':
        raise SystemExit(f'Expected tm 0.13.0, got {version}; review before updating expectations')
    with tempfile.TemporaryDirectory(prefix='metagraph-memory-') as tmp:
        db = str(Path(tmp) / 'team.db')
        subprocess.run(
            ['sh', str(COMPANION / 'ch07/load_complete.sh'), db],
            env={**os.environ, 'TM': tm}, check=True, capture_output=True, text=True)
        def query(q, target=db, *flags):
            return run(tm, 'query', target, '--sparql', q, '--format', 'tsv', *flags)
        def rows(q, target=db):
            return [line.split('\t') for line in query(q, target).strip().splitlines()[1:]]
        checks = [
            ('fixture contains 56 statements',
             len(rows('SELECT ?e WHERE { ?s ?p ?o ~ ?e }')) == 56),
            ('two attributed year claims survive',
             len(rows('SELECT ?y ?src WHERE { v:LongMemEval v:year ?y ~ ?e . ?e v:source ?src }')) == 2),
            ('missing year yields no answer', not rows('SELECT ?y WHERE { v:LoCoMo v:year ?y }')),
            ('seven episodes retain valid times',
             len(rows('SELECT ?e ?t WHERE { ?s ?p ?o ~ ?e . ?e v:partOf v:session1 ; tm:validFrom ?t }')) == 7),
            ('conflict points to claims 41 and 18',
             rows('SELECT ?a ?b WHERE { ?a v:conflictsWith ?b }') ==
             [['<urn:tiramemsu:stmt:41>', '<urn:tiramemsu:stmt:18>']]),
        ]
        travel = str(Path(tmp) / 'travel.db')
        subprocess.run(
            ['sh', str(COMPANION / 'ch06/load_complete.sh'), travel],
            env={**os.environ, 'TM': tm}, check=True, capture_output=True, text=True)
        checks.extend([
            ('travel fixture contains eleven statements', len(rows(
                'SELECT ?e WHERE { ?s ?p ?o ~ ?e }', travel)) == 11),
            ('travel provenance resolves to the atlas', len(rows(
                'SELECT ?d WHERE { v:FRA v:route v:LHR ~ ?r . ?r v:distanceKm ?d ~ ?a . ?a v:source v:atlas }', travel)) == 1),
        ])
        # A separate database keeps the book fixture's numeric IDs unchanged.
        occurrences = str(Path(tmp) / 'occurrences.db')
        run(tm, 'create', occurrences)
        for _ in range(2):
            query('INSERT DATA { v:alice v:booked v:FRA_LHR }', occurrences)
        checks.append(('repeated assertion is idempotent', len(rows(
            'SELECT ?e WHERE { v:alice v:booked v:FRA_LHR ~ ?e }', occurrences)) == 1))
        query('''INSERT DATA {
          v:booking1 v:traveler v:alice ; v:route v:FRA_LHR .
          v:booking2 v:traveler v:alice ; v:route v:FRA_LHR .
          v:report1 v:about v:booking1 ; v:source v:calendar .
          v:report2 v:about v:booking1 ; v:source v:receipt . }''', occurrences)
        checks.extend([
            ('two bookings have distinct identities', len(rows(
                'SELECT ?b WHERE { ?b v:traveler v:alice ; v:route v:FRA_LHR }', occurrences)) == 2),
            ('two reports concern one booking', len(rows(
                'SELECT ?r ?s WHERE { ?r v:about v:booking1 ; v:source ?s }', occurrences)) == 2),
        ])
        for label, passed in checks:
            print(f'{"PASS" if passed else "FAIL"} {label}')
        if not all(passed for _, passed in checks):
            raise SystemExit(1)
        print(f'{len(checks)}/{len(checks)} checks passed ({version})')

if __name__ == '__main__':
    main()
