"""Count raw mixed-crown pairs before support for k=1..4 without listing all crowns."""
from collections import Counter
from unrestricted_obtuse import palettes, count

EXPECTED = {
    # lengths -> patterns, both mixed crowns, pairs, patterns above one million pairs
    1: (1, 1, 35232873547182080, 1),
    2: (70, 69, 276500840628224, 68),
    3: (1239, 1005, 1866614427011, 487),
    4: (6355, 3275, 4423026625, 71),
}


if __name__ == '__main__':
    c = Counter()
    for words in palettes(1):
        k = len(set(words[0]+words[1]))
        if k <= 4:
            n = count(words,0)*count(words,1)
            c[k,0] += 1
            c[k,1] += n > 0
            c[k,2] += n
            c[k,3] += n > 10**6
    result = {k:tuple(c[k,j] for j in range(4)) for k in range(1,5)}
    print(result)
    assert result == EXPECTED
