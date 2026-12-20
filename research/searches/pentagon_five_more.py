"""Replay the remaining 18 words with at least four distinct sides on each tile."""
import json
from pathlib import Path
import z3

from pentagon_marks import candidates
from pentagon_six_lengths import check, words, model
from pentagon_high_stars import model as anchored_model


def validate(w,cells):
    key = ''.join(map(str,w))
    anchored = key in ('0012301442','0012312413')
    if anchored:
        s,a,_,_ = anchored_model(w,4,False,True)
    else:
        s,a,_ = model(w)
    for cell in cells:
        eqs = check(w,*cell)
        s.add(z3.Or([sum(a[i] for i in indices) != 2 for indices in eqs]))
    status = s.check()
    print(key,len(cells),'anchored' if anchored else 'plain',status,flush=True)
    assert status == z3.unsat


if __name__ == '__main__':
    data = json.loads((Path(__file__).resolve().parents[1]/'certificates/pentagon-five-more.json').read_text())
    inputs = {''.join(map(str,w)):w for w in words(5)
              if min(len(set(w[:5])),len(set(w[5:])))>=4 and candidates(w) is None}
    assert set(inputs) == set(data)|{'0012301134'}
    for key,cells in data.items():
        validate(inputs[key],cells)
