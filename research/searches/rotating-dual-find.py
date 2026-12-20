"""Generate positive finite degree certificates. No metric claim."""
from pathlib import Path
import runpy
import ortools
from ortools.sat.python import cp_model

data = runpy.run_path(str(Path(__file__).with_name('rotating-dual-check.py')))
B, patterns, choices = (data[k] for k in ('B','patterns','choices'))
print('OR-Tools',ortools.__version__)
for n in (6,7):
    model = cp_model.CpModel()
    val, option = [], []
    for i,c in enumerate(B.cells):
        faces = patterns(len(c))
        allowed = choices(i) if n==6 else [ff for ff in faces if all(len(f)==3 for f in ff)
                           and all((c[b][0]-c[a][0])*(c[t][1]-c[a][1])!=(c[b][1]-c[a][1])*(c[t][0]-c[a][0])
                                   for a,b,t in ff)]
        xs = [model.new_int_var(1,len(c)-2,'') for _ in c]
        v = model.new_int_var(0,len(faces)-1,'')
        model.add_allowed_assignments([v]+xs,
            [[faces.index(ff)]+[sum(j in f for f in ff) for j in range(len(c))] for ff in allowed])
        option.append(v)
        val.append(xs)
    for fan in B.fans.values():
        model.add(sum(val[i][j] for i,j in fan)==5+(n-5)*model.new_bool_var(''))
    s = cp_model.CpSolver()
    s.parameters.num_workers = 1
    s.parameters.random_seed = 0
    assert s.solve(model)==cp_model.OPTIMAL
    print(n, bytes(s.value(v) for v in option).hex())
