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
        g['parent_hash']=G[g['parent']]['hash'] if g['parent'] else None; g['labels']=labels(g); return s.add('generation',g)
    def trusted(s): t=[e['body']['id'] for e in s.ev if e['kind'] in ('approve','rollback')]; return t[-1] if t else None
    def approve(s,i,person):
        g=s.gens().get(i)
        if not g: raise Refused('unknown generation')
        if not person.strip() or person==g['body']['author']: raise Refused('the author cannot approve its own generation')
        if 'REPRODUCED' not in g['body']['labels']: raise Refused('not REPRODUCED')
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
                    if b['labels']!=labels(b): out.append(f"{b['id']}: labels do not follow from the measurements")
                    if b['id'] in seen: out.append(f"{b['id']}: registered twice")
                    seen[b['id']]=dict(hash=e['hash'],**{k:b[k] for k in ('author','labels')})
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
        for i,e in r.gens().items(): b=e['body']; x=b['axis_a']; print(f"{i:16} parent {b['parent'] or '-':16} solves {x['score'] if isinstance(x,dict) else x}% | improving: {'measured' if isinstance(b['axis_b'],dict) else NM} | {', '.join(b['labels'])}")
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
