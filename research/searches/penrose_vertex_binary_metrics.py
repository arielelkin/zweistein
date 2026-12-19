"""Exact two-length closure checks for the binary low-rank survivors."""
from argparse import ArgumentParser
from ast import literal_eval
from collections import Counter, defaultdict
from functools import cache
from pathlib import Path
from zipfile import ZipFile

from sage.all import AA, QQbar, CyclotomicField
from sympy import Matrix

from penrose_vertex_binary_rank import pairs
from penrose_vertex_lines import rel, signatures
from penrose_vertex_binary_metric_line import metric_line


def sums(word, angles, h, zeta):
    total = [0, 0]
    exponent = 0
    for i, label in enumerate(word):
        if i:
            exponent += h - angles[i]
        total[int(label)] += zeta ** exponent
    return total


@cache
def field_for(h):
    return CyclotomicField(2 * h)


@cache
def shape_ratio(word, angles, h):
    a, b = sums(word, angles, h, field_for(h).gen())
    if not b:
        return ("zero coefficient", None) if a else (None, None)
    value = -a / b
    if value.conjugate() != value:
        return "nonreal ratio", None
    if not value:
        return "nonpositive ratio", None
    return None, value


def congruent(w, v, angles):
    for shift in range(5):
        for step in (1, -1):
            if all(angles[i] == angles[5 + (shift + step * i) % 5]
                   and w[i] == v[(shift + step * i - (step == -1)) % 5] for i in range(5)):
                return True
    return False


def endpoint_congruence(w, v, basis):
    # With four unit sides, the two corners of the exceptional side
    # determine the intervening two unit-circle intersection points up
    # to the choice fixed by strict convexity.
    if w != "00001" or v != "00001":
        return False
    return any(all(row[0] == row[5 + i] and row[4] == row[5 + j] for row in basis)
               for i, j in ((0, 4), (4, 0)))


def metric(w, v, angles):
    if congruent(w, v, angles) or endpoint_congruence(w, v, [angles]):
        return "congruent species"
    h = angles[-1]
    choices = []
    for word, shape in ((w, angles[:5]), (v, angles[5:10])):
        failure, choice = shape_ratio(word, shape, h)
        if failure is not None:
            return failure
        if choice is not None:
            choices.append(choice)
    if not choices:
        return "arbitrary positive ratio"
    ratio = choices[0]
    if any(other != ratio for other in choices[1:]):
        return "unequal ratios"
    if ratio == 1:
        return "equal numerical lengths"
    image = field_for(h).hom([QQbar.zeta(2 * h)], QQbar)(ratio)
    if AA(image) <= 0:
        return "nonpositive ratio"
    return f"positive ratio {ratio}"


def rejected_metric(outcome):
    return outcome in {"zero coefficient", "nonreal ratio", "unequal ratios", "nonpositive ratio", "equal numerical lengths", "congruent species", "line angle bounds", "line closure polynomials",
                       "line supplementary escape", "line closure roots"}


def shard_logs(paths):
    for path in paths:
        if path.suffix == ".zip":
            with ZipFile(path) as archive:
                for name in sorted(archive.namelist()):
                    if name.endswith(".log"):
                        yield Path(name), archive.read(name).decode().splitlines()
        else:
            yield path, path.read_text().splitlines()


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("logs", nargs="+", type=Path, help="shard logs or ZIP archives of shard logs")
    parser.add_argument("--assert-excluded", action="store_true",
                        help="require full coverage and metric exclusions for all twelve pairs")
    args = parser.parse_args()
    cases = set()
    intervals = defaultdict(list)
    inline = defaultdict(Counter)
    coverage = {}
    for path, contents in shard_logs(args.logs):
        w, v, *_ = path.stem.split("-")
        assert contents[-1].startswith("complete Counter(") and contents[-1].endswith(")")
        summary = contents[-1].removeprefix("complete Counter(").removesuffix(")")
        inline[w, v].update({k: n for k, n in (literal_eval(summary) if summary else {}).items()
                             if isinstance(k, str)})
        a, b, start, stop, total = contents[0].split()
        assert (a, b) == (w, v)
        start, stop, total = map(int, (start, stop, total))
        assert 0 <= start < stop <= total
        intervals[w, v].append((start, stop, total))
        for line in contents:
            if line.startswith("survivor "):
                cases.add((w, v, literal_eval(line.removeprefix("survivor "))))
    for (w, v), shards in sorted(intervals.items()):
        endpoints = sorted(shards)
        assert len({total for _, _, total in endpoints}) == 1
        assert all(stop <= start for (_, stop, _), (start, _, _) in zip(endpoints, endpoints[1:]))
        total = endpoints[0][2]
        count = sum(stop - start for start, stop, _ in endpoints)
        coverage[w, v] = count == total
        print("coverage", w, v, count, total, "inline metric", dict(inline[w, v]))
    counts = Counter()
    unexcluded = set()
    for w, v, z in sorted(cases):
        rows = [[1] * 5 + [0] * 5 + [-3], [0] * 5 + [1] * 5 + [-3]]
        rows.extend([sig.count(i) for i in range(10)] + [-2]
                    for sig in signatures(w, v) if rel(z, sig) == 0)
        kernel = Matrix(rows).nullspace()
        if endpoint_congruence(w, v, kernel):
            outcome = "congruent species"
        elif len(kernel) == 2:
            outcome = metric_line(w, v, kernel) or "positive-dimensional signature"
        elif len(kernel) != 1:
            outcome = "positive-dimensional signature"
        else:
            assert all(0 < angle < z[-1] for angle in z[:-1])
            outcome = metric(w, v, z)
        counts[outcome] += 1
        if not rejected_metric(outcome):
            unexcluded.add((w, v))
        print(w, v, z, outcome)
    print("complete", len(cases), counts)
    for (w, v), complete in coverage.items():
        if complete and (w, v) not in unexcluded:
            print("excluded", w, v)
    if args.assert_excluded:
        assert set(coverage) == {(w, v) for w, words in pairs.items() for v in words}
        assert all(coverage.values())
        assert not unexcluded, sorted(unexcluded)


if __name__ == "__main__":
    main()
