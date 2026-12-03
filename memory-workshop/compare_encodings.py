#!/usr/bin/env python3
"""Deterministic memory-contract checks, not an LLM or performance benchmark.

Both encodings use SQLite, the same facts, and the same expected answers.
The specialized schema uses event, decision, report and support tables.
The statement schema uses a common row shape plus vocabulary constraints.
"""
import sqlite3

SPECIALIZED = '''
PRAGMA foreign_keys=ON;
CREATE TABLE event(id TEXT PRIMARY KEY, happened TEXT NOT NULL);
CREATE TABLE participant(event TEXT REFERENCES event, person TEXT,
                         PRIMARY KEY(event,person));
CREATE TABLE decision(id TEXT PRIMARY KEY, event TEXT REFERENCES event,
                      action TEXT, added INTEGER, withdrawn INTEGER);
CREATE TABLE report(id TEXT PRIMARY KEY, decision TEXT REFERENCES decision, source TEXT);
CREATE TABLE belief(id TEXT PRIMARY KEY, claim TEXT);
CREATE TABLE support(belief TEXT REFERENCES belief, decision TEXT REFERENCES decision);
CREATE TABLE containment(child TEXT, parent TEXT, PRIMARY KEY(child,parent));
INSERT INTO event VALUES ('m1','2026-03-02'),('m2','2026-03-10');
INSERT INTO participant VALUES ('m1','Alice'),('m1','Bob'),('m1','Carol');
INSERT INTO decision VALUES ('d1','m1','ship-v2',1,NULL);
INSERT INTO report VALUES ('r1','d1','minutes'),('r2','d1','calendar');
INSERT INTO belief VALUES ('b1','Atlas-v2-ready');
INSERT INTO support VALUES ('b1','d1');
INSERT INTO containment VALUES ('m1','Atlas-history');
'''
STATEMENTS = '''
CREATE TABLE stmt(id TEXT PRIMARY KEY, s TEXT NOT NULL, p TEXT NOT NULL, o TEXT NOT NULL,
                  added INTEGER NOT NULL, withdrawn INTEGER);
INSERT INTO stmt VALUES
 ('e1','m1','date','2026-03-02',1,NULL),
 ('e2','m2','date','2026-03-10',1,NULL),
 ('a1','Alice','attended','m1',1,NULL),
 ('a2','Bob','attended','m1',1,NULL),
 ('a3','Carol','attended','m1',1,NULL),
 ('d1','m1','decision','ship-v2',1,NULL),
 ('r1','d1','reportedIn','minutes',1,NULL),
 ('r2','d1','reportedIn','calendar',1,NULL),
 ('b1','Atlas-v2','status','ready',1,NULL),
 ('s1','b1','derivedFrom','d1',1,NULL),
 ('c1','m1','within','Atlas-history',1,NULL);
'''
QUERIES = {
 'specialized': {
  'participants': "SELECT person FROM participant WHERE event='m1' ORDER BY person",
  'sources': "SELECT source FROM report WHERE decision='d1' ORDER BY source",
  'current': 'SELECT action FROM decision WHERE withdrawn IS NULL ORDER BY action',
  'earlier': 'SELECT action FROM decision WHERE added<=1 AND (withdrawn IS NULL OR withdrawn>1)',
  'stale': '''SELECT DISTINCT s.belief FROM support s JOIN decision d ON d.id=s.decision
              WHERE d.withdrawn IS NOT NULL''',
  'missing': "SELECT action FROM decision WHERE event='unknown'",
  'edges': 'SELECT child,parent FROM containment',
 },
 'statements': {
  'participants': "SELECT s FROM stmt WHERE p='attended' AND o='m1' ORDER BY s",
  'sources': "SELECT o FROM stmt WHERE s='d1' AND p='reportedIn' ORDER BY o",
  'current': "SELECT o FROM stmt WHERE p='decision' AND withdrawn IS NULL ORDER BY o",
  'earlier': "SELECT o FROM stmt WHERE p='decision' AND added<=1 AND (withdrawn IS NULL OR withdrawn>1)",
  'stale': '''SELECT DISTINCT s.s FROM stmt s JOIN stmt d ON d.id=s.o
              WHERE s.p='derivedFrom' AND d.withdrawn IS NOT NULL''',
  'missing': "SELECT o FROM stmt WHERE s='unknown' AND p='decision'",
  'edges': "SELECT s,o FROM stmt WHERE p='within' AND withdrawn IS NULL",
 },
}

def acyclic(edges):
    """Validate the entire prospective containment relation, including batch writes."""
    adjacency = {}
    for child, parent in edges:
        adjacency.setdefault(child, set()).add(parent)
    visiting, done = set(), set()
    def visit(node):
        if node in visiting:
            return False
        if node in done:
            return True
        visiting.add(node)
        if not all(visit(parent) for parent in adjacency.get(node, ())):
            return False
        visiting.remove(node)
        done.add(node)
        return True
    return all(visit(node) for node in adjacency)

def add_challenge(db, name, challenge, report, challenger, reason):
    """Record an assessment; do not silently retract its target or supported claim."""
    with db:
        if name == 'specialized':
            # The new table's FK supplies the target-kind check.
            db.execute('INSERT INTO challenge VALUES (?,?,?,?)',
                       (challenge, report, challenger, reason))
        else:
            # A common row shape does not supply the domain rule by itself.
            target = db.execute("SELECT 1 FROM stmt WHERE id=? AND p='reportedIn' AND withdrawn IS NULL",
                                (report,)).fetchone()
            if target is None:
                raise ValueError('challenge target must be a live report')
            db.executemany('INSERT INTO stmt VALUES (?,?,?,?,1,NULL)', [
                (challenge, challenger, 'challenges', report),
                (challenge + ':reason', challenge, 'reason', reason),
            ])


def challenged_reports(db, name):
    if name == 'specialized':
        return db.execute("""SELECT r.decision,r.source,c.challenger,c.reason
            FROM challenge c JOIN report r ON r.id=c.report ORDER BY c.id""").fetchall()
    return db.execute("""SELECT r.s,r.o,c.s,why.o FROM stmt c
        JOIN stmt r ON r.id=c.o AND r.p='reportedIn'
        JOIN stmt why ON why.s=c.id AND why.p='reason'
        WHERE c.p='challenges' AND c.withdrawn IS NULL ORDER BY c.id""").fetchall()


def check_encoding(name, ddl):
    db = sqlite3.connect(':memory:')
    try:
        db.executescript(ddl)
        queries = QUERIES[name]
        def result(key):
            return [r[0] for r in db.execute(queries[key])]
        expected = [
            ('participants', ['Alice','Bob','Carol']),
            ('sources', ['calendar','minutes']),
            ('current', ['ship-v2']),
            ('missing', []),
        ]
        passed = 0
        for key, wanted in expected:
            actual = result(key)
            if actual != wanted:
                raise AssertionError((name,key,actual,wanted))
            passed += 1
        # Extend the requirement: a critic challenges one report of a decision.
        if name == 'specialized':
            db.execute("""CREATE TABLE challenge(
                id TEXT PRIMARY KEY, report TEXT NOT NULL REFERENCES report(id),
                challenger TEXT NOT NULL, reason TEXT NOT NULL)""")
        add_challenge(db, name, 'challenge1', 'r1', 'Critic', 'minutes omit the vote')
        wanted = [('d1', 'minutes', 'Critic', 'minutes omit the vote')]
        if challenged_reports(db, name) != wanted:
            raise AssertionError((name, 'attributed challenge'))
        passed += 1
        try:
            # d1 exists, but it is a decision, not a report.
            add_challenge(db, name, 'bad-challenge', 'd1', 'Critic', 'wrong kind')
        except (sqlite3.IntegrityError, ValueError):
            pass
        else:
            raise AssertionError((name, 'invalid challenge target accepted'))
        if challenged_reports(db, name) != wanted:
            raise AssertionError((name, 'invalid write changed evidence'))
        passed += 1
        if result('sources') != ['calendar', 'minutes']:
            raise AssertionError((name, 'challenge lost a source'))
        passed += 1
        if result('current') != ['ship-v2'] or result('stale'):
            raise AssertionError((name, 'challenge silently retracted a claim'))
        passed += 1
        # Explicit correction transaction; a withdrawn decision remains in history.
        with db:
            if name == 'specialized':
                db.execute("UPDATE decision SET withdrawn=2 WHERE id='d1'")
                db.execute("INSERT INTO decision VALUES ('d2','m2','hold-v2',2,NULL)")
            else:
                db.execute("UPDATE stmt SET withdrawn=2 WHERE id='d1'")
                db.execute("INSERT INTO stmt VALUES ('d2','m2','decision','hold-v2',2,NULL)")
        for key, wanted in [('current',['hold-v2']), ('earlier',['ship-v2']), ('stale',['b1'])]:
            actual = result(key)
            if actual != wanted:
                raise AssertionError((name,key,actual,wanted))
            passed += 1
        # Both applications enforce containment, rather than assuming a table shape does it.
        edges = db.execute(queries['edges']).fetchall()
        if not acyclic(edges) or acyclic(edges + [('Atlas-history','m1')]):
            raise AssertionError((name,'containment cycle'))
        passed += 1
        if acyclic(edges + [('x','y'),('y','x')]):
            raise AssertionError((name,'batch containment cycle'))
        passed += 1
        print(f'{name}: {passed}/13 checks passed')
    finally:
        db.close()

if __name__ == '__main__':
    check_encoding('specialized', SPECIALIZED)
    check_encoding('statements', STATEMENTS)
    print('Both encodings preserve the tested memory behavior.')
    print('Scope: fixed fixture; no extraction, answer-quality, concurrency or performance measurement.')
