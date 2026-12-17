"""Write experiments.json from the published plans and result files. usage: make_experiments.py DIR_WITH_CLONES LOOP_CLONE
Predictions are copied from the plans, which were public before the runs."""
import json,re,sys,os
C,LOOP=sys.argv[1:3]; G='https://github.com/cainstudio/'; num=r'([+\-]?\d+\.?\d*)'
def row(f,k): return next(l for l in open(f) if re.match(r'\|? ?\**'+k+r'\b',l))
E=[]
# CIE-1
r='cain42-cie-1-inheritance-study'; c='9c325586505c6f3e0a73f303c389846ba9795660'; H=[]
for i in range(1,14):
    p=[x.strip() for x in row(f'{C}/{r}/PLAN.md',f'T{i}').strip().strip('|').split('|')]; t=row(f'{C}/{r}/results/TESTS.txt',f'T{i}')
    m=re.search(num+r' \['+num+', '+num+r'\] bar '+num,t)
    H.append(dict(id=f'CIE1-T{i}',says=re.sub(r'^T\d+ ','',p[0]),comparison=p[1],condition=p[2],pass_mark=float(m[4]),predicted={'yes':'pass','no':'fail','unsure':'unsure'}[p[5]],points=float(m[1]),ci=[float(m[2]),float(m[3])],outcome='SUPPORTED' if 'NOT' not in t[:18] else 'NOT SUPPORTED'))
E.append(dict(id='CIE-1',question='Does inheriting what earlier generations learned help, and repay its cost?',repository=G+r,commit=c,state='COMPLETE',seeds='1001 to 1016 in three puzzle types, four conditions (192 lineages)',baseline='The same engine inheriting nothing, and never learning at equal total work',protected='New seeds. One puzzle type (grids) never run in development',compute='Search steps counted per task, learning included. About 41 processor seconds per lineage',made_by='AI agents (Claude). No human choice during runs',hypotheses=H))
# Unified loop
r='cain42-unified-loop-demo'; H=[]
for k in ('T1','T2a','T2b','T3','T4','T5','T6'):
    p=[x.strip() for x in row(LOOP+'/PLAN.md',k).strip().strip('|').split('|')]; t=[x.strip() for x in row(LOOP+'/results/ANALYSIS.txt',k).strip().strip('|').split('|')]
    m=re.match(num+r' \['+num+', '+num,t[1]); bar=re.search(r'-?\d+',p[1])
    H.append(dict(id=f'LOOP-{k}',says=re.sub(r'^T\w+ ','',p[0]),comparison=t[0].split(': ',1)[1],condition='made-up lists and text',pass_mark=float(bar[0]),predicted='pass' if p[2].startswith('Pass') else 'unsure',points=float(m[1]),ci=[float(m[2]),float(m[3])],outcome=t[-1].upper()))
E.append(dict(id='UNIFIED-LOOP',question='Does joining search, learning, invention and inheritance beat the parts?',repository=G+r,commit='d4e4df1badbc9709238f9089b7c8c562a56b6cc4',state='COMPLETE',seeds='101 to 124',baseline='Each part alone, and blind search with the same limit or three times the work',protected='New seeds',compute='222 processor seconds in all',made_by='AI agent (Claude). No human choice during runs',hypotheses=H))
# V13, read with its later audit
r='cain42-superorganism-v13-meta-eval-transfer'; H=[]
for l in open(f'{C}/{r}/README.md'):
    m=re.match(r'\| `(H\d+)_(\w+)` \| `(\w+)` \| `([^`]+)` \| \*\*([+\u2212\-]?[\d.]+)pp\*\* `\[([+\u2212\-]?[\d.]+), ([+\u2212\-]?[\d.]+)\]`.*\| \*\*(NOT SUPPORTED|SUPPORTED)\*\*',l)
    if m: f=lambda x:float(x.replace('\u2212','-')); H.append(dict(id='V13-'+m[1],says=m[2].replace('_',' ').lower(),comparison=m[4],condition=m[3],pass_mark=None,predicted=None,points=f(m[5]),ci=[f(m[6]),f(m[7])],outcome=m[8]))
assert len(H)==10,len(H)
E.append(dict(id='V13',question='Can the system discover rules that make its search better, and carry them to new domains?',repository=G+r,commit='3f47e40',state='COMPLETE, CORRECTED BY A LATER AUDIT',seeds='101 to 120',baseline='Search without duplicate removal. A later audit found this rival too weak',protected='New seeds, but the same 78 handwritten tasks in each',compute='Grid result used 1.91 times the work of its rival',made_by='AI agents',correction='With a fair rival at equal total work no advantage was shown in any of the three domains: '+G+'cain42-v13-fair-baseline-audit',hypotheses=H))
E.append(dict(id='RSI-LINEAGE-1-2B',question='Does a mechanism that is perfect in development work on protected tasks?',repository=G+'cain42-rsi-lineage1-stage2b-2026-12-14',commit='f8a489eb4f759dca6f5175414a27585fe793391d',state='COMPLETE',seeds='two lineages, generations 0 to 2',baseline='The simple starting engine: 0.625 on protected tasks',protected='Task families not used in development',compute='About 100 million steps a generation at most',made_by='AI agents',hypotheses=[dict(id='L1-2B',says='The chosen mechanism beats the starting engine on protected tasks',comparison='DISCOVERED - G0_BASELINE',condition='protected families',pass_mark=None,predicted=None,points=-50.0,ci=None,outcome='NOT SUPPORTED')]))
I=json.load(open('data/improver1.json'))
H=[('P1','The evolved improver makes better improvers','fail'),('P2','Improving itself is what mattered','fail'),('S1','It is better at improving solvers','pass'),('S2','So it is on sealed kinds of task','pass'),('S3','The improvers it makes are better on sealed kinds','fail'),('S4','Improving itself beats being improved by the original','unsure'),('S5','Later generations still add','fail'),('S6','It beats the original given all the compute','fail')]
E.append(dict(id='IMPROVER-1',question='Does an improver that improved itself make better improvers?',repository=G+'cain42-improver-1-self-improvement-test',commit=I['commit'],state='COMPLETE',seeds='24 new lineages',baseline='The original improver, from the same start and with the same compute',protected='Sealed task kinds',compute='Matched between arms',made_by='AI agents; scored by two separate sessions',hypotheses=[dict(id='IMP1-'+k,says=s,predicted=p,pass_mark=I['first'][k]['pass_mark'],points=I['first'][k]['points'],ci=I['first'][k]['ci'],p=I['first'][k]['p'],second_scoring={x:I['second'][k][x] for x in ('points','ci','p')},outcome='SUPPORTED' if I['first'][k]['outcome']==I['second'][k]['outcome']=='SUPPORTED' else 'NOT SUPPORTED') for k,s,p in H]))
E.append(dict(id='COMMON-CORE',question='On outside puzzles, does one joined engine beat its parts?',repository=G+'cain42-common-core',commit='8b58e36',state='DEVELOPMENT ONLY, FINAL TEST NOT RUN',seeds='685 development tasks; 727 final tasks untouched',baseline='Each part alone',protected='Final tasks not run. They are public, so the AI that wrote the engine may have seen them',compute='Same limit for all four versions',made_by='AI agent (Claude)',development_result='64 solved with neither part, 78 and 77 with one, 90 with both',hypotheses=[]))
E.append(dict(id='AXIS-B-HARNESS',question='From the same start, does a child generation improve a system better than its parent does?',repository=None,commit=None,state='IMPLEMENTED, DEVELOPMENT ONLY, NO RESULT',hypotheses=[]))
E.append(dict(id='CHECKED-ROUNDS',question='Do short rounds, each checked before it is kept, explain the gain seen in IMPROVER-1?',repository=None,commit=None,state='DEVELOPMENT ONLY, NO RESULT',hypotheses=[]))
json.dump(E,open('experiments.json','w'),indent=1,ensure_ascii=False)
for e in E: print(e['id'],len(e['hypotheses']),[h['outcome'][:3] for h in e['hypotheses']][:13])
