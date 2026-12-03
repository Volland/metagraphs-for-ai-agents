"""Run the Chapter 15 SQL blocks in book order and print each output.

Each file is NN-DB.sql: NN is the block's order in the chapter, DB names the database it runs in.
  wide     scratch database for the wide-table example
  hyper    junction-table database (memory_hyper.db), blocks run cumulatively
  element  element/member database (memory.db), blocks run cumulatively
  named    scratch database for the named-graph tables
  duckdb   SQL/PGQ block, run in DuckDB 1.5 with duckpgq against memory.db
Requires the sqlite3 shell (3.44+) and, for the last kind, `pip install duckdb==1.5.6`.
"""
import glob, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
out_dir = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
os.makedirs(out_dir, exist_ok=True)
dbs = {"wide": "wide.db", "hyper": "memory_hyper.db", "element": "memory.db", "named": "named.db"}
for f in dbs.values():
    p = os.path.join(out_dir, f)
    if os.path.exists(p):
        os.remove(p)

for path in sorted(glob.glob(os.path.join(HERE, "[0-9][0-9]*-*.sql"))):
    name = os.path.basename(path)
    kind = name.split("-", 1)[1][:-4]
    sql = open(path).read()
    print(f"===== {name}")
    if kind == "duckdb":
        import duckdb
        con = duckdb.connect()
        os.chdir(out_dir)
        stmts = [s for s in sql.split(";") if s.strip()]
        for s in stmts[:-1]:
            con.sql(s)
        print(con.sql(stmts[-1]))
        continue
    r = subprocess.run(["sqlite3", "-cmd", "PRAGMA foreign_keys=ON", "-table",
                        os.path.join(out_dir, dbs[kind])],
                       input=sql, capture_output=True, text=True)
    print((r.stdout + r.stderr).rstrip())
