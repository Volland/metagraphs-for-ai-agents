from run import *
P="""PREFIX : <http://example.org/>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
"""
data = """@prefix : <http://example.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:m1 a :Meeting ;
    :participant :Alice, :Bob, :Carol ;
    :room :RoomA ;
    :date "2026-03-02"^^xsd:date ;
    :about :Atlas ;
    :decided :ShipV2 .
"""
run(data, px.RdfFormat.TURTLE, [P+"""
SELECT ?who WHERE { ?m a :Meeting ; :about :Atlas ; :participant ?who . }
ORDER BY ?who"""])
# classic reification
data2 = data + """
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
:st1 a rdf:Statement ;
    rdf:subject :m1 ;
    rdf:predicate :participant ;
    rdf:object :Carol ;
    :reportedBy :Calendar ;
    :confidence 0.7 .
"""
run(data2, px.RdfFormat.TURTLE, [P+"""
SELECT ?who ?src ?conf WHERE {
  ?st a rdf:Statement ; rdf:subject :m1 ; rdf:predicate :participant ;
      rdf:object ?who ; :reportedBy ?src ; :confidence ?conf .
  FILTER (?conf < 0.8)
}"""])
