#!/bin/bash
# Damage a copy in six ways. Each one must be caught by the checker named beside it.
cd "$(dirname "$0")"; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT; ok=0; n=0
try(){ n=$((n+1)); rm -rf "$T/c"; mkdir "$T/c"; cp -r ./* "$T/c/"; (cd "$T/c"; eval "$2"); cmp -s registry.jsonl "$T/c/registry.jsonl" && cmp -s experiments.json "$T/c/experiments.json" && cmp -s data/cie1.tsv "$T/c/data/cie1.tsv" && { echo "NO CHANGE MADE: $1"; return; }
 if (cd "$T/c"; eval "$3") >/dev/null 2>&1; then echo "MISSED: $1"; else echo "caught: $1"; ok=$((ok+1)); fi; }
R='python3 -B genreg.py verify registry.jsonl'; X='python3 -B check_experiments.py'
try "a score raised in the registry" "sed -i '8s/\"score\": 30.4/\"score\": 40.4/' registry.jsonl" "$R"
try "a generation deleted" "sed -i 4d registry.jsonl" "$R"
try "an unearned label, with its hash recalculated" "python3 -c \"
import json; from genreg import *
r=Registry.load('registry.jsonl'); e=r.ev[-1]; e['body']['labels']['RSI-IMPROVEMENT-QUALIFIED']='x'; e.pop('hash'); e['hash']=H(e); r.save()\"" "$R"
try "a failed hypothesis marked as supported" "python3 -c \"
import json; E=json.load(open('experiments.json')); next(h for e in E for h in e['hypotheses'] if h['id']=='CIE1-T9')['outcome']='SUPPORTED'; json.dump(E,open('experiments.json','w'))\"" "$X"
try "a score shown for a test that is still running" "python3 -c \"
import json; E=json.load(open('experiments.json')); next(h for e in E for h in e['hypotheses'] if h['id']=='IMP1-P1')['points']=3; json.dump(E,open('experiments.json','w'))\"" "$X"
try "a solved count changed in the data" "sed -i '3s/\t34\t/\t54\t/' data/cie1.tsv" "sha256sum --quiet -c SHA256SUMS"
echo "$ok of $n caught"; [ $ok = $n ]
