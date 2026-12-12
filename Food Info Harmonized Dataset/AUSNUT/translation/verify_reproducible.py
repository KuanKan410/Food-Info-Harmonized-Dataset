#!/usr/bin/env python3
"""Gate: the deliverables must be byte-reproducible from the chunk files.

The translation skill's rule 12 makes chunks/*.zh.tsv the source of truth, so
merge_translations.py must be able to regenerate the delivered CSVs exactly. This
script proves it: hash the delivered files, re-run the merge, hash again, compare.

Run from USDA/translation:
    python verify_reproducible.py
Exit code 0 = reproducible. Non-zero = the deliverable was patched by hand (or a chunk
is stale) and the fix has to be back-ported with backport_to_chunks.py.
"""
import hashlib
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
TARGETS = ["foods_zh.csv", "food_nutrients_zh.csv"]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    before = {t: sha(HERE / t) for t in TARGETS}
    proc = subprocess.run([sys.executable, str(HERE / "merge_translations.py")],
                          cwd=HERE, capture_output=True, text=True, encoding="utf-8")
    print(proc.stdout.strip())
    if proc.returncode != 0:
        print(proc.stderr)
        sys.exit("merge failed")

    failed = 0
    for t in TARGETS:
        after = sha(HERE / t)
        ok = after == before[t]
        print(f"{'PASS' if ok else 'FAIL'}  {t}  {after[:16]}")
        failed += not ok
    if failed:
        sys.exit(f"{failed} deliverable(s) are NOT reproducible from chunks — "
                 "the regenerated file is on disk, diff it and back-port the fix")
    print(f"PASS  {len(TARGETS)}/{len(TARGETS)} deliverables byte-identical after re-merge")


if __name__ == "__main__":
    main()
