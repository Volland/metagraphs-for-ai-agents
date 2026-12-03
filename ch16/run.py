"""Run every block in blocks/ in order against a fresh ch16.lbdb; print each output."""
import sys, os, shutil, glob, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.chdir(HERE)
import real_ladybug as lb
from tab import show

for g in glob.glob('ch16.lbdb*') + ['data/incidence.parquet']:
    if os.path.exists(g):
        (shutil.rmtree if os.path.isdir(g) else os.remove)(g)
for f in sorted(glob.glob('blocks/b*')):
    print(f'===== {f}')
    if f.endswith('.py'):
        env = dict(os.environ, PYTHONPATH=HERE)
        r = subprocess.run([sys.executable, f], capture_output=True, text=True, env=env)
        print((r.stdout + r.stderr).strip())
        continue
    db = lb.Database('ch16.lbdb'); conn = lb.Connection(db)
    text = open(f).read()
    stmts = [s.strip() for s in text.split(';\n') if s.strip()]
    stmts = [s for s in stmts if not all(l.strip().startswith('//') or not l.strip() for l in s.splitlines())]
    for st in stmts:
        show(conn, st.rstrip(';'))
    conn.close(); db.close()
