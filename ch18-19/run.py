import pyoxigraph as px, sys
def run(data, fmt, queries):
    s=px.Store()
    s.load(data.encode(), format=fmt)
    for q in queries:
        print("----", q.strip().splitlines()[-1][:60])
        r=s.query(q)
        if isinstance(r,bool) or hasattr(r,'__bool__') and type(r).__name__=='QueryBoolean':
            print(bool(r)); continue
        if type(r).__name__=='QueryTriples':
            for t in r: print(t)
            continue
        vars=[v.value for v in r.variables]
        print(" | ".join(vars))
        for row in r:
            print(" | ".join(fmtv(row[v]) for v in vars))
def fmtv(t):
    if t is None: return "-"
    if isinstance(t,px.NamedNode):
        v=t.value
        return ":"+v.split("/")[-1] if v.startswith("http://example.org/") else ("rdf:"+v.split("#")[-1] if "rdf-syntax" in v else v)
    if isinstance(t,px.Literal): return t.value
    return str(t)
