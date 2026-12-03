import sys
from pyshacl import validate
from rdflib import Graph

data = Graph().parse(sys.argv[1], format="nt")
shapes = Graph().parse(sys.argv[2], format="turtle")
conforms, _, text = validate(data, shacl_graph=shapes, advanced=True)
print(text)
