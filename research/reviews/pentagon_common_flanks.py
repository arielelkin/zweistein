"""Check the four additional rows directly from their literal table."""
from pathlib import Path
lines = (Path(__file__).parent.parent/'lemmas/pentagon-common-flanks-cutoff.md').read_text().splitlines()
for name in ['YADBC','YADCB','YCBAD','XADCB']:
    row, = [s for s in lines if s.strip().startswith(name)]
    q, *tests = row.split()
    assert 1 <= len(tests) <= 7
    for word in ('AXBCD', q):
        covered = set()
        for test in tests:
            signs = dict(zip(sorted(set('AXBCD'+q)), test, strict=True))
            assert set(test)=={'+','-'}
            pair, = [(x,y) for x,y in zip(word,word[1:]+word[:1]) if signs[x]==signs[y]]
            covered.update(pair)
        assert set(word) == covered
    print(name,len(tests))
