'''Enumerate affine angular signatures for opposite cuts with unequal marks.'''

from itertools import combinations
from math import gcd


def canonical(form):
    divisor = gcd(*form)
    if not divisor:
        return form
    if next(value for value in form if value) < 0:
        divisor = -divisor
    return tuple(value // divisor for value in form)


def equations():
    labels = [(i, s) for i in range(4) for s in (1, -1)]
    forms = set()
    for (i, s), (j, t) in combinations(labels, 2):
        for offset in range(-2, 3):
            form = tuple(s * (p == i) - t * (p == j) for p in range(4)) + (offset,)
            forms.add(canonical(form))
    return sorted(forms)


def signature_masks(forms):
    seen = set()

    def visit(restrictions):
        mask = sum(1 << i for i, form in enumerate(restrictions) if not any(form))
        if mask in seen:
            return
        seen.add(mask)
        for pivot in set(restrictions):
            j = next((i for i in range(4) if pivot[i]), None)
            if j is None:
                continue
            visit(tuple(canonical(tuple(pivot[j] * p - form[j] * q
                                        for p, q in zip(form, pivot)))
                        if form[j] else form for form in restrictions))

    visit(tuple(forms))
    return seen


if __name__ == '__main__':
    forms = equations()
    masks = signature_masks(forms)
    print(len(forms), len(masks))
    assert (len(forms), len(masks)) == (80, 40564)
