from run import *
P="""PREFIX : <http://example.org/>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
"""
d = """@prefix : <http://example.org/> .
:m1 :participant :Carol ~ :att3 {| :confidence 0.7 |} .
:m1 :decided :ShipV2 ~ :dec1 {|
    :dependsOn :att3 ;
    :requiredConfidence 0.9
|} .
"""
run(d, px.RdfFormat.TURTLE, [P+"""
SELECT ?decision ?dep ?have ?need WHERE {
  ?dec rdf:reifies <<( :m1 :decided ?decision )>> ;
       :dependsOn ?dep ; :requiredConfidence ?need .
  ?dep :confidence ?have .
  FILTER (?have < ?need)
}"""])
