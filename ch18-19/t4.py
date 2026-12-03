from run import *
P="""PREFIX : <http://example.org/>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
"""
trig = """@prefix : <http://example.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:minutes  { :m1 :participant :Alice, :Bob ; :decided :ShipV2 . }
:calendar { :m1 :participant :Alice, :Bob, :Carol ; :room :RoomA . }

:minutes  a :SourceGraph ; :source :MeetingNotesTool ;
          :confidence 0.95 ; :retrieved "2026-03-02"^^xsd:date ;
          :visibleTo :Alice, :Bob, :Carol .
:calendar a :SourceGraph ; :source :CalendarAPI ;
          :confidence 0.7 ; :retrieved "2026-03-01"^^xsd:date ;
          :visibleTo :Alice, :Bob, :Carol, :Dan .
"""
run(trig, px.RdfFormat.TRIG, [P+"""
SELECT ?g ?who WHERE { GRAPH ?g { :m1 :participant ?who } } ORDER BY ?g ?who""",
P+"""
SELECT ?s ?p ?o ?g1 ?g2 WHERE {
  GRAPH ?g1 { ?s ?p ?o } GRAPH ?g2 { ?s ?p ?o }
  FILTER (STR(?g1) < STR(?g2))
} ORDER BY ?o""",
P+"""
SELECT ?p ?o WHERE {
  GRAPH :minutes { :m1 ?p ?o }
  FILTER NOT EXISTS { GRAPH :calendar { :m1 ?p ?o } }
}""",
P+"""
SELECT ?g ?src WHERE {
  ?g a :SourceGraph ; :source ?src ; :confidence ?conf ; :retrieved ?d .
  FILTER (?d >= "2026-03-02"^^xsd:date && ?conf >= 0.9)
}""",
P+"""
SELECT ?g ?s ?p ?o WHERE {
  VALUES ?user { :Dan }
  ?g a :SourceGraph ; :visibleTo ?user .
  GRAPH ?g { ?s ?p ?o }
} ORDER BY ?p ?o"""])
