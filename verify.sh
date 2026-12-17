#!/bin/bash
# Offline check, python3 only, about 3 minutes. With a clone of CIE-1 as argument it also redoes the extract from the raw files.
cd "$(dirname "$0")"; e=0; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
sha256sum --quiet -c SHA256SUMS && echo "file hashes: match" || e=1
python3 -B test_genreg.py 2>&1 | tail -1
python3 -B genreg.py verify registry.jsonl || e=1
python3 -B check_experiments.py || e=1
python3 -B build.py "$T" > /dev/null
head -n "$(wc -l < "$T/registry.jsonl")" registry.jsonl | cmp - "$T/registry.jsonl" && echo "CIE-1 entries: rebuilt exactly" || e=1
cmp docs/index.html "$T/docs/index.html" && echo "dashboard: rebuilt exactly" || e=1
[ -n "$1" ] && { python3 -B extract.py "$1" | cmp - data/cie1.tsv && echo "extract from raw files: identical" || e=1; }
[ $e = 0 ] && echo PASS || echo FAIL; exit $e
