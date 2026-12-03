from run import *
P="""PREFIX : <http://example.org/>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
"""
d = """@prefix : <http://example.org/> .
:m1 :participant :Carol ~ :att3 {|
    :confidence 0.7 ~ :rev1 {| :reviewedBy :Alice ; :verdict :Accepted |}
|} .
"""
s=px.Store(); s.load(d.encode(), format=px.RdfFormat.TURTLE); print(len(s))
run(d, px.RdfFormat.TURTLE, [P+"""
SELECT ?conf ?reviewer ?verdict WHERE {
  :att3 :confidence ?conf ~ ?rev .
  ?rev :reviewedBy ?reviewer ; :verdict ?verdict .
}"""])
