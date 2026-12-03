import real_ladybug as lb
def show(conn, q, params=None):
    try:
        r = conn.execute(q, params or {})
    except Exception as e:
        print(str(e)); return
    rs = r if isinstance(r, list) else [r]
    r = rs[-1]
    cols = r.get_column_names(); rows = r.get_all()
    if not rows and not cols: return
    def f(v):
        if v is None: return 'NULL'
        if isinstance(v, float): return f'{v:g}'
        if isinstance(v, list): return '[' + ', '.join(f(x) for x in v) + ']'
        return str(v)
    srows = [[f(v) for v in row] for row in rows]
    w = [max([len(c)] + [len(r[i]) for r in srows]) for i, c in enumerate(cols)]
    print(' | '.join(c.ljust(w[i]) for i, c in enumerate(cols)).rstrip())
    print('-+-'.join('-'*x for x in w))
    for row in srows: print(' | '.join(v.ljust(w[i]) for i, v in enumerate(row)).rstrip())
