from run import *
P="""PREFIX : <http://example.org/>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
"""
print("=== triple term")
tt = """@prefix : <http://example.org/> .
:Bob :claims <<( :m1 :participant :Carol )>> .
:Dan :denies <<( :m1 :participant :Carol )>> .
"""
run(tt, px.RdfFormat.TURTLE, [P+"""ASK { :m1 :participant :Carol }""",
 P+"""SELECT ?who ?verb WHERE { ?who ?verb <<( :m1 :participant :Carol )>> }"""])
print("=== reifier")
re = """@prefix : <http://example.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:m1 :participant :Alice, :Bob .
:m1 :participant :Carol ~ :att3 {|
    :reportedBy :Calendar ;
    :confidence 0.7 ;
    :validFrom "2026-03-02T10:00:00Z"^^xsd:dateTime ;
    :validTo   "2026-03-02T11:00:00Z"^^xsd:dateTime
|} .
<< :m1 :participant :Carol ~ :att3b >>
    :reportedBy :TeamChat ;
    :confidence 0.5 .
"""
run(re, px.RdfFormat.TURTLE, [P+"""
SELECT ?r ?src ?conf WHERE {
  ?r rdf:reifies <<( :m1 :participant :Carol )>> ;
     :reportedBy ?src ; :confidence ?conf .
} ORDER BY DESC(?conf)""",
 P+"""SELECT (COUNT(*) AS ?n) WHERE { :m1 :participant ?who }""",
 P+"""
SELECT ?who ?src ?conf ?from WHERE {
  :m1 :participant ?who ~ ?r {| :reportedBy ?src ; :confidence ?conf |} .
  OPTIONAL { ?r :validFrom ?from }
  FILTER (?conf >= 0.6)
}""",
 P+"""
SELECT ?r ?from ?to WHERE {
  ?r rdf:reifies <<( :m1 :participant :Carol )>> ;
     :validFrom ?from ; :validTo ?to .
  FILTER (?from <= "2026-03-02T10:50:00Z"^^xsd:dateTime &&
          ?to   >= "2026-03-02T10:50:00Z"^^xsd:dateTime)
}"""])
print("=== pitfall")
pf = """@prefix : <http://example.org/> .
<< :m1 :participant :Carol >> :reportedBy :Calendar .
<< :m1 :participant :Carol >> :confidence 0.7 .
"""
run(pf, px.RdfFormat.TURTLE, [P+"""
SELECT ?r ?p ?o WHERE { ?r rdf:reifies <<( :m1 :participant :Carol )>> ; ?p ?o .
 FILTER (?p != rdf:reifies) }""", P+"""
SELECT ?src ?conf WHERE {
  ?r rdf:reifies <<( :m1 :participant :Carol )>> ;
     :reportedBy ?src ; :confidence ?conf . }"""])
