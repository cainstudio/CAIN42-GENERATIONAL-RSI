"""Generation registry: a hash-chained list of events. Standard library only.

Every generation is judged on two axes that are never merged:
  axis A  is it better at solving?          axis B  is it better at producing improvements?
Either may be the string "not measured".

python3 genreg.py verify  REGISTRY              check the chain, the parents and every label
python3 genreg.py show    REGISTRY              list generations with their labels
python3 genreg.py compare REGISTRY ID ID        two generations side by side
python3 genreg.py approve REGISTRY ID PERSON    a named person makes a qualified generation the trusted one
python3 genreg.py rollback REGISTRY ID PERSON REASON   return to a generation that was trusted before
"""
import sys,json,hashlib
LABELS=['PROPOSED','EXPERIMENTAL','REPRODUCED','TRANSFER-QUALIFIED','INHERITANCE-QUALIFIED','RSI-QUALIFIED','COMPOUNDING-QUALIFIED','INDEPENDENTLY REPLICATED']
NM='not measured'
H=lambda o:hashlib.sha256(json.dumps(o,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
class Refused(Exception): pass
def ok(t):
    """a comparison counts when its 95% interval is above zero and the winner did no more work than its rival"""
    return isinstance(t,dict) and t['ci'][0]>0 and t['work_vs_rival']<=0
def labels(e):
    """Labels follow from the recorded measurements. Nobody can type one in."""
    a,b,out=e['axis_a'],e['axis_b'],['PROPOSED']
    if isinstance(a,dict): out.append('EXPERIMENTAL')
    p=e.get('planned',{})
    fresh=lambda k:ok(p.get(k)) and p[k]['plan_public_before_run'] and p[k]['fresh_seeds'] and p[k]['passed_its_bar']
    if fresh('better_than_rival'): out.append('REPRODUCED')
    if fresh('carried_to_unfamiliar_family'): out.append('TRANSFER-QUALIFIED')
    if fresh('useful_to_later_generations'): out.append('INHERITANCE-QUALIFIED')
    if isinstance(b,dict) and fresh('editor_beats_original_from_same_start') and p['editor_beats_original_from_same_start'].get('scored_by')!=e['author']: out.append('RSI-QUALIFIED')
    if 'RSI-QUALIFIED' in out and 'INHERITANCE-QUALIFIED' in out and p.get('successive_generations_better_on_both_axes',0)>=3: out.append('COMPOUNDING-QUALIFIED')
    if e.get('outside_replication'): out.append('INDEPENDENTLY REPLICATED')
    return out
# Rules 2 (17 December 2026): the twelve labels. Entries made under rules 1 keep their labels; a "relabel" event adds these.
NEEDS={'TASK-IMPROVEMENT-QUALIFIED':'better_than_rival','TRANSFER-QUALIFIED':'carried_to_unfamiliar_family','INHERITANCE-QUALIFIED':'useful_to_later_generations',
 'COMPUTE-EFFICIENCY-QUALIFIED':'beats_never_learning_at_equal_total_work','RSI-IMPROVEMENT-QUALIFIED':'editor_beats_original_from_same_start','META-IMPROVEMENT-QUALIFIED':'improver_better_at_improving_improvers'}
def labels2(e,extra=()):
    """{label: what earned it}. extra: planned tests added later by "measure" events."""
    p=dict(e.get('planned',{})); [p.update(x) for x in extra]; out={'PROPOSED':'registered with a parent, costs and limits'}
    c=e['checkpoint']
    if isinstance(c,dict) and c.get('commit'): out['IMPLEMENTED']='code at commit '+c['commit'][:10]
    if isinstance(e['axis_a'],dict): out['EXPERIMENTAL']='axis A measured'
    elif isinstance(e['axis_b'],dict): out['EXPERIMENTAL']='axis B measured'
    good=lambda t:ok(t) and t['plan_public_before_run'] and t['fresh_seeds'] and t['passed_its_bar'] and bool(t.get('evidence') or e['evidence'])
    won={k:p[k] for k in NEEDS.values() if good(p.get(k))}
    for k in ('editor_beats_original_from_same_start','improver_better_at_improving_improvers'):
        if k in won and won[k].get('scored_by') in (None,'',e['author']): del won[k]
    say=lambda t:f"{t.get('test','planned test')}, covering {t.get('covers','this generation')}"
    # Stricter since IMPROVER-1 (17 December 2026): beating the original is not enough. A second planned test must show that improving ITSELF was the reason.
    if not good(p.get('improving_itself_was_the_reason')): won.pop('editor_beats_original_from_same_start',None)
    # A second program that only rescored the recorded results did not repeat the run
    repeated=[t for t in won.values() if 'second_scoring' not in t]
    if repeated: out['REPRODUCED']='passed on fresh seeds: '+say(repeated[0])
    elif won: out['RESCORED']='a second program confirmed the scores, the run was not repeated: '+say(next(iter(won.values())))
    for l,k in NEEDS.items():
        if k in won: out[l]=say(won[k])
    if {'RSI-IMPROVEMENT-QUALIFIED','INHERITANCE-QUALIFIED'}<=set(out) and p.get('successive_generations_better_on_both_axes',0)>=3: out['COMPOUNDING-QUALIFIED']='better on both axes three generations in a row'
    if e.get('outside_replication'): out['INDEPENDENTLY-REPLICATED']=str(e['outside_replication'])
    return out
class Registry:
    def __init__(s,path): s.path=path; s.ev=[]
    @classmethod
    def load(c,path):
        r=c(path)
        with open(path,encoding='utf-8') as f: r.ev=[json.loads(l) for l in f]
        return r
    def save(s):
        with open(s.path,'w',encoding='utf-8') as f: f.write(''.join(json.dumps(e,ensure_ascii=False,sort_keys=True)+'\n' for e in s.ev))
    def add(s,kind,body): e=dict(n=len(s.ev),kind=kind,prev=s.ev[-1]['hash'] if s.ev else '0'*64,body=body); e['hash']=H(e); s.ev.append(e); return e['hash']
    def gens(s): return {e['body']['id']:e for e in s.ev if e['kind']=='generation'}
    def register(s,**g):
        G=s.gens()
        for k in ('id','parent','author','checkpoint','inherited','axis_a','axis_b','cost','rival','evidence','limits'):
            if k not in g: raise Refused('missing '+k)
        if 'labels' in g: raise Refused('labels are worked out, not supplied')
        if g['id'] in G: raise Refused(g['id']+' exists; a correction is a new entry')
        if g['parent'] is not None and g['parent'] not in G: raise Refused('unknown parent')
        if not g['evidence']: raise Refused('no evidence')
        for x in ('axis_a','axis_b'):
            if not isinstance(g[x],dict) and not str(g[x]).startswith(NM): raise Refused(x+' needs measurements or "not measured"')
        g['parent_hash']=G[g['parent']]['hash'] if g['parent'] else None; g['rules']=2; g['labels']=labels2(g); return s.add('generation',g)
    def extra(s,i,upto=None): return [e['body']['planned'] for e in s.ev[:upto] if e['kind']=='measure' and e['body']['id']==i]
    def measure(s,i,planned,evidence):
        """add a planned test to a registered generation; nothing already recorded changes"""
        if i not in s.gens(): raise Refused('unknown generation')
        if not evidence: raise Refused('no evidence')
        have=dict(s.gens()[i]['body'].get('planned',{})); [have.update(x) for x in s.extra(i)]
        if set(have)&set(planned): raise Refused('already measured; a correction needs a new generation entry')
        return s.add('measure',dict(id=i,planned=planned,evidence=evidence))
    def relabel(s,i):
        if i not in s.gens(): raise Refused('unknown generation')
        return s.add('relabel',dict(id=i,rules=2,labels=labels2(s.gens()[i]['body'],s.extra(i))))
    def current(s,i):
        L=[e['body']['labels'] for e in s.ev if e['kind']=='relabel' and e['body']['id']==i]; return list(L[-1] if L else s.gens()[i]['body']['labels'])
    def trusted(s): t=[e['body']['id'] for e in s.ev if e['kind'] in ('approve','rollback')]; return t[-1] if t else None
    def approve(s,i,person):
        g=s.gens().get(i)
        if not g: raise Refused('unknown generation')
        if not person.strip() or person==g['body']['author']: raise Refused('the author cannot approve its own generation')
        if 'REPRODUCED' not in s.current(i): raise Refused('not REPRODUCED')
        return s.add('approve',dict(id=i,person=person))
    def rollback(s,i,person,why):
        if i not in [e['body']['id'] for e in s.ev if e['kind']=='approve']: raise Refused('never trusted before')
        if not person.strip() or person==s.gens()[i]['body']['author']: raise Refused('the author cannot order this')
        return s.add('rollback',dict(id=i,person=person,why=why))
    def problems(s):
        out,prev,seen,trust=[],'0'*64,{},[]
        for n,e in enumerate(s.ev):
            b=e.get('body',{})
            if e.get('n')!=n or e.get('prev')!=prev: out.append(f'event {n}: chain broken')
            if H({k:v for k,v in e.items() if k!='hash'})!=e.get('hash'): out.append(f'event {n}: content changed')
            prev=e.get('hash')
            try:
                if e['kind']=='generation':
                    if b['parent_hash']!=(seen[b['parent']]['hash'] if b['parent'] else None): out.append(f"{b['id']}: wrong parent hash")
                    if b['labels']!=(labels2(b) if b.get('rules')==2 else labels(b)): out.append(f"{b['id']}: labels do not follow from the measurements")
                    if b['id'] in seen: out.append(f"{b['id']}: registered twice")
                    seen[b['id']]=dict(hash=e['hash'],**{k:b[k] for k in ('author','labels')})
                elif e['kind']=='measure':
                    seen[b['id']]
                    if not b['evidence']: out.append(f'event {n}: no evidence')
                elif e['kind']=='relabel':
                    if b['labels']!=labels2(s.gens()[b['id']]['body'],s.extra(b['id'],n)): out.append(f"event {n}: labels do not follow from the measurements")
                    seen[b['id']]['labels']=list(b['labels'])
                elif e['kind']=='approve':
                    g=seen[b['id']]; trust.append(b['id'])
                    if 'REPRODUCED' not in g['labels'] or b['person']==g['author'] or not b['person'].strip(): out.append(f'event {n}: approval not allowed')
                elif e['kind']=='rollback':
                    if b['id'] not in trust or b['person']==seen[b['id']]['author']: out.append(f'event {n}: rollback not allowed')
                else: out.append(f'event {n}: unknown kind')
            except KeyError as x: out.append(f'event {n}: missing or unknown {x}')
        return out
def main(a):
    if len(a)<2: print(__doc__); return 2
    c,r=a[0],Registry.load(a[1])
    P=r.problems()
    if P: print(*P,sep='\n'); print('FAIL'); return 1
    if c=='verify': print(len(r.gens()),'generations,',len(r.ev),'events, last hash',r.ev[-1]['hash']); print('trusted:',r.trusted() or 'none'); print('PASS')
    elif c=='show':
        for i,e in r.gens().items(): b=e['body']; x=b['axis_a']; print(f"{i:16} parent {b['parent'] or '-':16} solves {str(x['score'])+'%' if isinstance(x,dict) else NM} | improving: {'measured' if isinstance(b['axis_b'],dict) else NM} | {', '.join(r.current(i))}")
    elif c=='compare':
        x,y=(r.gens()[i]['body'] for i in a[2:4])
        for k in ('axis_a','axis_b','inherited','cost','labels'): print(k,'\n ',json.dumps(x[k],ensure_ascii=False),'\n ',json.dumps(y[k],ensure_ascii=False))
    elif c=='approve': r.approve(a[2],a[3]); r.save(); print('trusted:',r.trusted())
    elif c=='rollback': r.rollback(a[2],a[3],a[4]); r.save(); print('trusted:',r.trusted())
    else: print(__doc__); return 2
    return 0
if __name__=='__main__':
    try: sys.exit(main(sys.argv[1:]))
    except Refused as x: print('REFUSED:',x); sys.exit(3)
