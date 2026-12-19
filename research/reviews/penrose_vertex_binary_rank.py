"""Replay the binary rank-three failures with independent propagation."""
from collections import Counter
import importlib.util
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "searches"))


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


audit = load("corona_audit", HERE / "penrose_vertex_corona.py")
rank = load("binary_subject", HERE.parent / "searches" / "penrose_vertex_binary_rank.py")


def main():
    audit.verify_board()
    thick = sys.argv[1]
    inventories = len(sys.argv) > 2 and sys.argv[2] == "--inventories"
    rank.restriction()
    count = 0
    for thin in rank.pairs[thick]:
        if inventories:
            audit.verify(thick, thin)
        raw = sorted(set(rank.projections(thick, thin)) | set(rank.dependent(thick, thin)))
        kept = rank.bitfilter(thick, thin, raw)
        failures = Counter(audit.propagate(thick, thin, z[:5], z[5:10], z[-1]) for z in kept)
        assert not failures[0]
        print(thick, thin, len(raw), len(kept), failures, flush=True)
        count += len(kept)
    assert count == {"00001": 360, "00011": 284, "00101": 36}[thick]


if __name__ == "__main__":
    main()
