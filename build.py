"""Rebuild registry.jsonl and the dashboard data from data/. Every number comes from the published CIE-1 raw files.
usage: build.py [OUTDIR]"""
import json,gzip,random,statistics as st,collections,sys,os
from genreg import Registry,labels
O=sys.argv[1] if len(sys.argv)>1 else '.'; os.makedirs(O+'/docs',exist_ok=True)
C='9c325586505c6f3e0a73f303c389846ba9795660'; U='https://github.com/cainstudio/cain42-cie-1-inheritance-study/'
COND=dict(SAME='The world stays the same',DRIFT='One hidden rule is replaced each generation',SWITCH='All hidden rules are replaced each generation',FLAT='Tasks share nothing')
R=collections.defaultdict(dict)
for l in list(open('data/cie1.tsv'))[1:]:
    d,c,s,g,v,n,ok,bad,w,lw,nv=l.rstrip('\n').split('\t'); n=int(n)
    R[c][int(d),int(s),int(g),v]=dict(score=100*int(ok)/n,wrong=100*int(bad)/n,work=(int(w)+int(lw))/n,learn=int(lw)/n,never=100*int(nv)/n)
def ci(x):
    "x: {(domain,seed): value}. Each domain has equal weight; lineages are resampled inside their domain."
    q=random.Random(42); g=collections.defaultdict(list); [g[d].append(v) for (d,s),v in sorted(x.items())]
    b=sorted(st.mean(st.mean(q.choices(v,k=len(v))) for v in g.values()) for _ in range(4000)); return dict(points=round(st.mean(st.mean(v) for v in g.values()),2),ci=[round(b[100],2),round(b[3899],2)],better_in=sum(v>0 for v in x.values()),of=len(x))
inv=[json.loads(l) for l in gzip.open('data/cie1_inventions.jsonl.gz','rt')]
reg=Registry(O+'/registry.jsonl'); dash={}
P=dict(plan_public_before_run=True,fresh_seeds=True,passed_its_bar=True)
for c,name in COND.items():
    X=R[c]; K=sorted({k[:2] for k in X}); parent=None; dash[c]=dict(name=name,gens=[])
    f=lambda g,v,m:{k:X[k+(g,v)][m] for k in K}; sub=lambda a,b:{k:a[k]-b[k] for k in a}
    for g in range(8):
        e,r=f(g,'EVO2','score'),f(g,'EVOF','score'); step=ci(sub(e,f(g-1,'EVO2','score'))) if g else None; riv=ci(sub(e,r)); riv['work_vs_rival']=round(st.mean(sub(f(g,'EVO2','work'),f(g,'EVOF','work')).values()))
        eq=ci(sub(e,f(g,'EVO2','never')))
        verdict=None if not g else 'better than parent' if step['ci'][0]>0 else 'worse than parent' if step['ci'][1]<0 else 'no clear change'
        W=[i for i in inv if i['world']==c]; pl={}
        if c=='SAME' and g==1: pl['better_than_rival']=dict(P,points=6.99,ci=[5.33,8.66],bar=3,work_vs_rival=-603,test='T2',covers='generation 1')
        if c=='SAME' and g==7:
            t=dict(P,points=12.89,ci=[11.59,14.30],bar=3,work_vs_rival=-865,test='T1',covers='generations 1 to 7 together'); pl=dict(better_than_rival=t,useful_to_later_generations=t)
        a=dict(measure='% of 200 new tasks solved',score=round(ci(e)['points'],1),parent_score=dash[c]['gens'][-1]['score'] if g else None,change_from_parent=step,against_parent=verdict,against_rival=riv,against_never_learning_at_equal_total_work=eq,wrong_answers=round(st.mean(f(g,'EVO2','wrong').values()),1))
        i=f'CIE1-{c}-g{g}'
        entry=dict(id=i,parent=parent,author='CIE-1 engine EVO2',domain_families=3,lineages=len(K),condition=name,
          checkpoint=dict(repository=U,commit=C,engine_sha256='b130e091896b67b991bb623b2953e51ebc526b4e3bcc587f96f47a685eefd9b5'),
          inherited=dict(what='all finds and inventions of its ancestors' if g else 'nothing',inventions_inherited=round(sum(g in x['inherited_by'] for x in W)/len(K),1),new_inventions=round(sum(x['born']==g for x in W)/len(K),1),unit='average per lineage',engine_code_changed=False),
          axis_a=a,axis_b='not measured: CIE-1 never tested whether a later generation is better at producing improvements',
          cost=dict(total_operations_per_task=round(st.mean(f(g,'EVO2','work').values())),of_which_learning=round(st.mean(f(g,'EVO2','learn').values())),model_calls=0),
          rival='EVOF: the same engine inheriting nothing',planned=pl,human_intervention='People wrote the engine and the test. None during a run.',
          evidence=[U+'blob/'+C+'/results/TESTS.txt',U+'tree/'+C+'/results/raw',U+'blob/'+C+'/PLAN.md'],
          limits='Made-up puzzles. Tasks are new in every generation. The comparison with the parent was chosen after the results were known, and its intervals are not corrected for the number of comparisons.')
        entry['parent_hash']=reg.gens()[parent]['hash'] if parent else None; entry['labels']=labels(entry); reg.add('generation',entry)
        parent=i; b=reg.gens()[i]['body']
        dash[c]['gens'].append(dict(id=i,g=g,score=a['score'],rival=round(ci(r)['points'],1),never=round(ci(f(g,'EVO2','never'))['points'],1),step=step,verdict=verdict,vs=riv,inh=b['inherited']['inventions_inherited'],new=b['inherited']['new_inventions'],work=b['cost']['total_operations_per_task'],learn=b['cost']['of_which_learning'],labels=b['labels']))
    s=lambda a,b,k:(X[k+(b,'EVO2')]['score']-X[k+(a,'EVO2')]['score'])/(b-a)
    dash[c]['late_minus_early']=ci({k:s(4,7,k)-s(0,3,k) for k in K}); dash[c]['total']=ci({k:X[k+(7,'EVO2')]['score']-X[k+(0,'EVO2')]['score'] for k in K})
    late=lambda m:{k:st.mean(X[k+(g,'EVO2')][m] for g in range(1,8)) for k in K}; fr=lambda m:{k:st.mean(X[k+(g,'EVOF')][m] for g in range(1,8)) for k in K}
    L,N,F=late('score'),late('never'),fr('score'); dash[c]['economics']=dict(solved=round(ci(L)['points'],1),never=round(ci(N)['points'],1),net=ci(sub(L,N)),inherit=ci(sub(L,F)),learning_share=round(100*st.mean(late('learn').values())/st.mean(late('work').values()),1),work=round(st.mean(late('work').values())))
# later events: one more planned test of CIE-1, then the twelve labels for every generation
reg.measure('CIE1-SAME-g7',dict(beats_never_learning_at_equal_total_work=dict(P,points=18.88,ci=[17.44,20.38],bar=3,work_vs_rival=0,test='T3',covers='generations 1 to 7 together')),[U+'blob/'+C+'/results/TESTS.txt'])
for c in COND:
    for g in range(8): i=f'CIE1-{c}-g{g}'; reg.relabel(i); dash[c]['gens'][g]['labels']=[l for l in reg.current(i) if l not in ('PROPOSED','IMPLEMENTED')]
# IMPROVER-1: generations of an improver. Added after the CIE-1 entries; nothing above changes.
I=json.load(open('data/improver1.json')); V='https://github.com/cainstudio/cain42-improver-1-self-improvement-test/'; IC=I['commit']; parent=None
EV=[V+'blob/'+IC+'/results/TESTS.txt',V+'blob/'+IC+'/results/TESTS_INDEPENDENT.txt',V+'blob/'+IC+'/PLAN.md',V+'tree/'+IC+'/results/raw']
def plan(k,covers):
    a,b=I['first'][k],I['second'][k]; return dict(test=k,points=a['points'],ci=a['ci'],bar=a['pass_mark'],corrected_p=a['p'],second_scoring=dict(points=b['points'],ci=b['ci'],corrected_p=b['p']),passed_its_bar=a['outcome']==b['outcome']=='SUPPORTED',plan_public_before_run=True,fresh_seeds=True,work_vs_rival=0,work_note='equal for the upgrade being tested; the eight rounds that made the improver are extra',scored_by='a second session of the same AI model, with its own program',covers=covers)
for g in range(9):
    k='I0' if not g else f'A{g}'; s=I['scores'][k]; i=f'IMP1-g{g}'; pl={}
    if g==8:
        c='generations 1 to 8 together'; pl=dict(better_than_rival=plan('S1',c),new_kinds_in_the_same_family_of_worlds=plan('S2',c),editor_beats_original_from_same_start=plan('S1',c),improving_itself_was_the_reason=plan('P2',c),improver_better_at_improving_improvers=plan('P1',c),later_generations_still_add=plan('S5',c),beats_original_given_all_the_compute=plan('S6',c))
    reg.register(id=i,parent=parent,author='IMPROVER-1 self-editing improver',condition='An improver edits itself, then improves solvers for small made-up worlds',lineages=24,checkpoint=dict(repository=V,commit=IC,files='results/raw: the improver of every lineage and generation'),
      inherited=dict(what='the improver as its parent left it' if g else 'nothing: the original improver, a simple hill climber with a known flaw'),axis_a='not measured: an improver solves nothing itself; the solvers it makes are scored under axis B',
      axis_b=dict(measure='points of the solvers it makes, from the same start with the same compute',practised_kinds=s['practised'],sealed_kinds=s['sealed'],note='average of the first scoring; single steps between generations were not tested'),
      cost=dict(cpu_seconds_per_upgrade=13,model_calls=0),rival='I0, the original; and F8, the original making the same eight rounds of edits',planned=pl,human_intervention='AI agents wrote the engine and the test. None during a run.',evidence=EV,
      limits='Made-up worlds. Both scorings are by sessions of the same AI model. Nobody outside the project has checked it.'); parent=i
reg.relabel('IMP1-g8')
import graph; open(O+'/docs/lineage.svg','w').write(graph.svg(dash))
E=json.load(open('experiments.json')); dash={'conditions':dash,'improver':dict(tests=[(k,I['first'][k],I['second'][k]) for k in ('S1','S2','P1','P2','S4','S5','S6')],scores=I['scores']),'experiments':[dict(id=e['id'],q=e['question'],state=e['state'],repo=e['repository'],h=[(h['id'].split('-',1)[-1],h['says'],h['outcome'],h.get('points'),h.get('predicted')) for h in e['hypotheses']]) for e in E]}
reg.save(); json.dump(dash,open(O+'/docs/data.json','w'),indent=1)
h=open('dashboard.template.html').read().replace('/*DATA*/null',json.dumps(dash,separators=(',',':'))) if os.path.exists('dashboard.template.html') else ''
open(O+'/docs/index.html','w').write(h)
for c,d in dash['conditions'].items():
    print(c,'economics',d['economics'])
