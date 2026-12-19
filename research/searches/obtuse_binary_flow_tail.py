"""Last eight palettes using the second arithmetic solver."""
import sys
import z3
from obtuse_binary_flow import solve

if __name__=='__main__':
    i=int(sys.argv[1])
    assert 62<=i<=69
    z3.set_param('smt.arith.solver',2)
    solve(i,1500000)
