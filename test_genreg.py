import unittest,copy,json,tempfile,os
from genreg import Registry,Refused,labels,labels2
T=lambda lo=1,w=0,**k:dict(points=2,ci=[lo,3],work_vs_rival=w,plan_public_before_run=True,fresh_seeds=True,passed_its_bar=True,**k)
def G(i='a',parent=None,**k): return dict(dict(id=i,parent=parent,author='engine',checkpoint='x',inherited={},axis_a=dict(score=1),axis_b='not measured',cost={},rival='r',evidence=['e'],limits='l'),**k)
class Tests(unittest.TestCase):
    def setUp(s): s.r=Registry('/dev/null'); s.r.register(**G(planned=dict(better_than_rival=T()))); s.r.register(**G('b','a'))
    def refuse(s,f,*a,**k): self=s; self.assertRaises(Refused,f,*a,**k)
    def test_clean(s): s.assertEqual(s.r.problems(),[])
    def test_label_cannot_be_typed(s): s.refuse(s.r.register,**G('c','a',labels=['RSI-QUALIFIED']))
    def test_unknown_parent(s): s.refuse(s.r.register,**G('c','zz'))
    def test_duplicate(s): s.refuse(s.r.register,**G('b','a'))
    def test_needs_evidence(s): s.refuse(s.r.register,**G('c','a',evidence=[]))
    def test_axis_b_blank_refused(s): s.refuse(s.r.register,**G('c','a',axis_b=''))
    def test_new_number_is_not_better(s): s.assertEqual(set(s.r.gens()['b']['body']['labels']),{'PROPOSED','EXPERIMENTAL'})
    def test_solving_alone_is_not_rsi(s): s.assertNotIn('RSI-QUALIFIED',labels(G(planned=dict(better_than_rival=T(),useful_to_later_generations=T()))))
    def test_self_scored_rsi_refused(s):
        p=lambda who:labels(G(axis_b=dict(score=1),planned=dict(editor_beats_original_from_same_start=T(scored_by=who))))
        s.assertNotIn('RSI-QUALIFIED',p('engine')); s.assertIn('RSI-QUALIFIED',p('someone else'))
    def test_more_work_does_not_count(s): s.assertNotIn('REPRODUCED',labels(G(planned=dict(better_than_rival=T(w=5)))))
    def test_interval_over_zero(s): s.assertNotIn('REPRODUCED',labels(G(planned=dict(better_than_rival=T(lo=-1)))))
    def test_compounding_needs_both_axes(s): s.assertNotIn('COMPOUNDING-QUALIFIED',labels(G(planned=dict(useful_to_later_generations=T(),successive_generations_better_on_both_axes=9))))
    def test_self_approval(s): s.refuse(s.r.approve,'a','engine')
    def test_unqualified_approval(s): s.refuse(s.r.approve,'b','person')
    def test_approve_and_rollback(s):
        s.r.register(**G('c','a',planned=dict(better_than_rival=T()))); s.r.approve('a','person'); s.r.approve('c','person'); s.assertEqual(s.r.trusted(),'c')
        s.refuse(s.r.rollback,'b','person','x'); s.r.rollback('a','person','worse on new tasks'); s.assertEqual(s.r.trusted(),'a'); s.assertEqual(s.r.problems(),[]); s.assertIn('c',s.r.gens())
    def test_tampering(s):
        for f in (lambda e:e[0]['body']['axis_a'].update(score=99),lambda e:e[1]['body']['labels'].update({'RSI-IMPROVEMENT-QUALIFIED':'x'}),lambda e:e.pop(0),lambda e:e.reverse(),lambda e:e[1]['body'].update(parent_hash='0')):
            r=Registry('x'); r.ev=copy.deepcopy(s.r.ev); f(r.ev); s.assertTrue(r.problems())
    def test_twelve_labels(s):
        f=lambda k,**x:labels2(G(axis_b=dict(score=1),checkpoint=dict(commit='abc'),planned={k:T(**x)}))
        s.assertIn('COMPUTE-EFFICIENCY-QUALIFIED',f('beats_never_learning_at_equal_total_work')); s.assertIn('IMPLEMENTED',f('better_than_rival'))
        s.assertNotIn('META-IMPROVEMENT-QUALIFIED',f('editor_beats_original_from_same_start',scored_by='someone else'))
        s.assertNotIn('META-IMPROVEMENT-QUALIFIED',f('improver_better_at_improving_improvers',scored_by='engine'))
        s.assertNotIn('RSI-IMPROVEMENT-QUALIFIED',f('better_than_rival'))
    def test_measure_adds_and_never_replaces(s):
        h=s.r.ev[1]['hash']; s.r.measure('b',dict(better_than_rival=T()),['e']); s.assertNotIn('REPRODUCED',s.r.current('b')); s.r.relabel('b'); s.assertIn('REPRODUCED',s.r.current('b'))
        s.assertEqual(h,s.r.ev[1]['hash']); s.assertEqual(s.r.problems(),[]); s.refuse(s.r.measure,'b',dict(better_than_rival=T()),['e']); s.refuse(s.r.measure,'b',dict(x=1),[])
    def test_typed_relabel_is_caught(s): s.r.add('relabel',dict(id='b',rules=2,labels={'RSI-IMPROVEMENT-QUALIFIED':'trust me'})); s.assertTrue(s.r.problems())
    def test_beating_the_original_is_not_enough(s):
        import genreg
        b=Registry.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'registry.jsonl')).gens()['IMP1-g8']['body']; L=genreg.labels2(b)
        for x in ('RSI-IMPROVEMENT-QUALIFIED','META-IMPROVEMENT-QUALIFIED','TRANSFER-QUALIFIED','REPRODUCED'): s.assertNotIn(x,L)
        s.assertIn('RESCORED',L); p=dict(b['planned']); p['improving_itself_was_the_reason']=dict(p['new_kinds_in_the_same_family_of_worlds']); s.assertIn('RSI-IMPROVEMENT-QUALIFIED',genreg.labels2(dict(b,planned=p)))
    def test_save_and_load(s):
        f=tempfile.mktemp(); s.r.path=f; s.r.save(); s.assertEqual(Registry.load(f).problems(),[]); os.unlink(f)
if __name__=='__main__': unittest.main()
