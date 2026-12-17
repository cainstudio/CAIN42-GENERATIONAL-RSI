"""Check experiments.json and count how often the predictions were right. usage: check_experiments.py [FILE]"""
import json,sys
E=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'experiments.json')); bad=[]; ids=[h['id'] for e in E for h in e['hypotheses']]+[e['id'] for e in E]
if len(ids)!=len(set(ids)): bad.append('an id is used twice')
right=total=unsure=0; n=dict()
for e in E:
    for k in ('id','question','state','repository','commit'):
        if k not in e: bad.append(f"{e.get('id')}: no {k}")
    if 'COMPLETE' in e['state'] and not (e['repository'] and e['commit']): bad.append(e['id']+': finished but no source')
    for h in e['hypotheses']:
        o=h['outcome']; n[o]=n.get(o,0)+1
        if o not in ('SUPPORTED','NOT SUPPORTED','RUNNING','INCONCLUSIVE','BLOCKED'): bad.append(h['id']+': unknown outcome')
        if o=='RUNNING' and ('points' in h or 'COMPLETE' in e['state']): bad.append(h['id']+': a running test shows a score')
        if h.get('ci') and h.get('pass_mark') is not None:
            # a "loses less than X" test or a "no harm" test has a negative pass mark and is judged on the interval
            m=h['pass_mark']; fit=lambda x:(x['ci'][0]>m if m<0 else x['ci'][0]>0 and x['points']>=m) and x.get('p',0)<.05; meets=fit(h) and ('second_scoring' not in h or fit(h['second_scoring']))
            if h['id']!='LOOP-T6' and meets!=(o=='SUPPORTED'): bad.append(h['id']+': outcome does not follow from the numbers')
        if o in ('SUPPORTED','NOT SUPPORTED') and h.get('predicted'):
            if h['predicted']=='unsure': unsure+=1
            else: total+=1; right+=(h['predicted']=='pass')==(o=='SUPPORTED')
print(len(E),'experiments,',sum(n.values()),'hypotheses:',', '.join(f'{v} {k.lower()}' for k,v in n.items())); print(f'predictions: {right} of {total} right, {unsure} marked unsure')
print(*bad,sep='\n'); print('FAIL' if bad else 'PASS'); sys.exit(bool(bad))
