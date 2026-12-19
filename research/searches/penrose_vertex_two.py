"""Incidence only with fixed binary length words."""
import sys
from penrose_vertex_ternary import solve
from penrose_vertex_expand import board,rh
from penrose_spoke_geometry import seams
if __name__=="__main__":
    w=sys.argv[1]
    assert w in ('00001','00011','00101')
    data=[t[0]for t in rh],seams,list(board())
    for v in ('00000','00001','00011','00101','11100','11010','11110','11111'):
        solve(data,(v,w))
