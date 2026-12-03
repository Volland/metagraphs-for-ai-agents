from run import *
P="""PREFIX : <http://example.org/>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
"""
print("=== edge about edge")
ee = """@prefix : <http://example.org/> .
:Outage17 :caused :m2 ~ :c1 {| :assertedBy :Alice ; :confidence 0.95 |} .
:Carol :disputes :c1 ~ :disp1 {| :reason "m2 was already scheduled" |} .
"""
run(ee, px.RdfFormat.TURTLE, [P+"""
SELECT ?cause ?effect ?claimant ?critic ?why WHERE {
  ?c rdf:reifies <<( ?cause :caused ?effect )>> ; :assertedBy ?claimant .
  ?critic :disputes ?c ~ ?d .
  ?d :reason ?why .
}"""])
print("=== nested in object OK? subject rejected?")
for t in ["""@prefix : <http://example.org/> .
:Dan :heard <<( :Bob :claims <<( :m1 :participant :Carol )>> )>> .""",
"""@prefix : <http://example.org/> .
:Dan :heard <<( <<( :m1 :participant :Carol )>> :reportedBy :Bob )>> ."""]:
    try:
        s=px.Store(); s.load(t.encode(), format=px.RdfFormat.TURTLE); print("OK", len(s))
    except Exception as e: print("ERR", e)
