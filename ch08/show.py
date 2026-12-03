"""Run a SPARQL query with tm and print it as the book does.

Usage: python3 ch08/show.py DATABASE [tm query flags ...] 'SPARQL or @file.rq'

IRIs are shortened (v:x, stmt:n, sys:x, rdf:type), numbers and dateTimes are
printed bare, and other typed literals keep a short datatype (xsd:boolean).
"""
import os, re, shutil, subprocess, sys

XSD = "http://www.w3.org/2001/XMLSchema#"

def tm_path():
    if os.environ.get("TM"):
        return os.environ["TM"]
    return shutil.which("tm") or "tm"

def short(t):
    t = t.strip()
    if t.startswith("?"):
        return t[1:]
    t = re.sub(r"^<urn:tiramemsu:(v|stmt|sys|tm):([^>]*)>$", r"\1:\2", t)
    t = t.replace("<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>", "rdf:type")
    m = re.match(r'^"(.*)"\^\^<' + XSD + r"(integer|decimal|double|dateTime)>$", t)
    if m:
        return m.group(1)
    return re.sub(r"\^\^<" + XSD + r"([A-Za-z]+)>$", r"^^xsd:\1", t)

def table(tsv):
    lines = [l for l in tsv.splitlines() if l.strip()]
    rows = [[short(c) for c in l.split("\t")] for l in lines]
    hdr, body = rows[0], rows[1:]
    w = [max(len(r[i]) for r in rows) for i in range(len(hdr))]
    out = [" | ".join(h.ljust(w[i]) for i, h in enumerate(hdr)).rstrip(),
           "-+-".join("-" * x for x in w)]
    out += [" | ".join(c.ljust(w[i]) for i, c in enumerate(r)).rstrip() for r in body]
    out.append(f"({len(body)} row{'s' if len(body) != 1 else ''})")
    return "\n".join(out)

def query(db, sparql, *flags):
    r = subprocess.run([tm_path(), "query", db, *flags, "--format", "tsv",
                        "--sparql", sparql], capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr)
    return r.stdout

if __name__ == "__main__":
    db, *flags, sparql = sys.argv[1:]
    print(table(query(db, sparql, *flags)))
