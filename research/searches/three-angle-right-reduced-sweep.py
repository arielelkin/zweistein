"""Replay the reduced-closure test on the 78 remaining signatures."""

from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "three-angle-right-reduced-closure.py"
spec = spec_from_file_location("reduced", SCRIPT)
reduced = module_from_spec(spec)
spec.loader.exec_module(reduced)
flanks = {"0": ((0, 2), (1, 4)), "1": ((0, 3), (2, 4))}


def cases():
    for profile in ("00", "01", "11"):
        original = HERE.parent / f"certificates/three-angle-right-continuous-flow-{profile}.txt"
        rejected = set()
        for line in original.read_text().splitlines():
            match = re.fullmatch(r"\d\d (.+) unsat \d+", line)
            if match:
                rejected.add(match[1])
        for i, aliases in enumerate(reduced.continuous.survivors(profile)):
            has_flanks = any((5*s+a, 5*s+b) in aliases
                             for s, w in enumerate(profile) for a, b in flanks[w])
            if not has_flanks and str(aliases) not in rejected:
                yield profile, i, aliases


def test(case):
    profile, i, aliases = case
    result = subprocess.run([sys.executable, str(SCRIPT), profile, "--single", str(i)],
                            capture_output=True, text=True)
    if result.returncode:
        return f"{profile} {aliases} solver error {result.returncode}", "solver error"
    text = result.stdout.strip()
    status = text.split(") ")[-1].split()
    if status[0] == "iteration":
        return text, "iteration limit"
    return text, status[0]


if __name__ == "__main__":
    domain = list(cases())
    assert len(domain) == 78
    counts = Counter()
    with ThreadPoolExecutor(max_workers=3) as pool:
        for record, status in pool.map(test, domain):
            print(record, flush=True)
            counts[status] += 1
    print(dict(counts), flush=True)
