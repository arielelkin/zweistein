"""One old-edge matching independent of all tree splits."""
from penrose_vertex_expand import *
from penrose_spoke_geometry import seams
from pathlib import Path
import sys,json

out=Path(__file__).parent.parent/'certificates'/'penrose-vertex-matching.json'
if '--write' in sys.argv:
    m=cp_model.CpModel()
    xs={}
    for pair in seams.values():
        u=m.new_bool_var('')
        for key in pair:xs[key]=u
    for i in range(len(rhombs)):
        m.add_exactly_one(xs[i,j] for j in range(4))
    s=cp_model.CpSolver()
    s.parameters.num_search_workers=1
    assert s.solve(m)==cp_model.OPTIMAL
    out.write_text(json.dumps([next(j for j in range(4) if s.value(xs[i,j])) for i in range(len(rhombs))])+'\n')
selected=json.loads(out.read_text())
assert len(selected)==len(rhombs) and set(selected)<=set(range(4))
directed={(p[j],p[(j+1)%4]):j==selected[i] for i,p in enumerate(rhombs) for j in range(4)}
assert len(directed)==len(rhombs)*4
assert all(directed.get((b,a),v)==v for (a,b),v in directed.items())
print(len(selected),sum(v and (b,a) not in directed for (a,b),v in directed.items()))
