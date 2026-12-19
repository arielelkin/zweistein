"""Pack, verify and replay the checkpointed binary angle and metric searches."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import NamedTemporaryFile
from zipfile import ZIP_DEFLATED, ZipFile

from penrose_vertex_binary_low_rank import pairs, roots

SHARD_SIZE = 8192
MANIFEST = "manifest.json"
DRIVER = Path(__file__).with_name("penrose_vertex_binary_low_rank.py")


def hashed(data):
    return sha256(data).hexdigest()


def shard_record(name, data):
    lines = data.decode().splitlines()
    assert lines and lines[-1].startswith("complete Counter(")
    thick, thin, first, last, total = lines[0].split()
    assert thin in pairs[thick]
    first, last, total = map(int, (first, last, total))
    assert 0 <= first < last <= total
    assert name == f"{thick}-{thin}-{first}-{last}.log"
    return dict(name=name, sha256=hashed(data), thick=thick, thin=thin,
                first=first, last=last, total=total)


def verify_coverage(shards, exact):
    grouped = defaultdict(list)
    for record in shards:
        grouped[record["thick"], record["thin"]].append(record)
    if exact:
        assert set(grouped) == {(w, v) for w, words in pairs.items() for v in words}
    for (w, v), members in sorted(grouped.items()):
        members.sort(key=lambda member: member["first"])
        totals = {member["total"] for member in members}
        assert len(totals) == 1
        total, = totals
        coverage = 0
        stop = 0
        for member in members:
            assert stop <= member["first"]
            if exact:
                assert stop == member["first"]
                assert min(stop + SHARD_SIZE, total) == member["last"]
            coverage += member["last"] - member["first"]
            stop = member["last"]
        if exact:
            kernels, coronas = roots(w, v, False)
            assert coverage == stop == total == len(kernels) * len(coronas)
        print(w, v, coverage, total, flush=True)


def package(folder, destination, exact):
    shards, partial = [], []
    with NamedTemporaryFile(dir=destination.parent, suffix=".zip", delete=False) as handle:
        temporary = Path(handle.name)
    with ZipFile(temporary, "w", ZIP_DEFLATED) as archive:
        for path in sorted(folder.glob("*.log")):
            data = path.read_bytes()
            shards.append(shard_record(path.name, data))
            archive.writestr(path.name, data)
        for path in sorted(folder.glob("*.partial")):
            data = path.read_bytes()
            partial.append(dict(name=path.name, sha256=hashed(data)))
            archive.writestr(path.name, data)
        assert shards
        if exact:
            assert not partial
        manifest = dict(mode="exact" if exact else "reconnaissance",
                        shards=shards, partial=partial)
        archive.writestr(MANIFEST, json.dumps(manifest, indent=2) + "\n")
    verify(temporary, folder)
    temporary.chmod(0o644)
    temporary.replace(destination)


def verify(archive_path, replay_dir=None):
    with ZipFile(archive_path) as archive:
        manifest = json.loads(archive.read(MANIFEST))
        assert manifest["mode"] in ("exact", "reconnaissance")
        exact = manifest["mode"] == "exact"
        if exact:
            assert not manifest["partial"]
        listed = [MANIFEST]
        for record in manifest["shards"]:
            name = record["name"]
            data = archive.read(name)
            assert record == shard_record(name, data)
            listed.append(name)
            if replay_dir is not None:
                assert (replay_dir / name).read_bytes() == data, name
        for record in manifest["partial"]:
            name = record["name"]
            assert name.endswith(".partial")
            data = archive.read(name)
            assert hashed(data) == record["sha256"]
            if replay_dir is not None:
                assert (replay_dir / name).read_bytes() == data, name
            listed.append(name)
        assert len(set(listed)) == len(listed)
        assert sorted(archive.namelist()) == sorted(listed)
    verify_coverage(manifest["shards"], exact)
    return manifest


def replay(archive, folder, workers):
    assert 1 <= workers <= 4
    manifest = verify(archive)
    assert manifest["mode"] == "exact"
    groups = defaultdict(list)
    for record in manifest["shards"]:
        groups[record["thick"], record["thin"]].append(record)
    jobs = []
    for (w, v), records in groups.items():
        ordered = sorted(records, key=lambda member: member["first"])
        for i in range(0, len(ordered), 32):
            jobs.append((w, v, ordered[i]["first"], ordered[min(i + 31, len(ordered) - 1)]["last"]))
    jobs.sort(key=lambda job: job[3] - job[2], reverse=True)

    def launch(job):
        w, v, first, last = job
        subprocess.run(
            [sys.executable, "-u", str(DRIVER), w, v, str(first), str(last),
             "--metric-first", "--checkpoint-dir", str(folder)],
            check=True,
        )

    with ThreadPoolExecutor(max_workers=workers) as executor:
        for _ in executor.map(launch, jobs):
            pass
    verify(archive, folder)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    pack = commands.add_parser("pack")
    pack.add_argument("folder", type=Path)
    pack.add_argument("archive", type=Path)
    pack.add_argument("--exact", action="store_true")
    check = commands.add_parser("verify")
    check.add_argument("archive", type=Path)
    check.add_argument("--replay-dir", type=Path)
    run = commands.add_parser("replay")
    run.add_argument("archive", type=Path)
    run.add_argument("folder", type=Path)
    run.add_argument("--workers", type=int, default=1)
    args = parser.parse_args()
    if args.action == "pack":
        package(args.folder, args.archive, args.exact)
    elif args.action == "verify":
        verify(args.archive, args.replay_dir)
    else:
        replay(args.archive, args.folder, args.workers)


if __name__ == "__main__":
    main()
