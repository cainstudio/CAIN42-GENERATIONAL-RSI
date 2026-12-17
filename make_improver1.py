"""Write data/improver1.json from the published IMPROVER-1 files. usage: make_improver1.py IMPROVER1_CLONE"""
import json,re,sys,os
D=sys.argv[1]; n=r'([+\-]?\d+\.\d+)'
def tests(f):
    o={}
    for l in open(f'{D}/results/{f}'):
        m=re.match(r'(C1|[PS]\d) +(NOT SUPPORTED|SUPPORTED) +'+n+r' \['+n+', '+n+r'\] pass mark ([\d.]+) \| corrected p ([\d.]+)',l)
        if m and m[1] not in o: o[m[1]]=dict(points=float(m[3]),ci=[float(m[4]),float(m[5])],pass_mark=float(m[6]),p=float(m[7]),outcome=m[2])
    assert len(o)==9,(f,len(o)); return o
A,B=tests('TESTS.txt'),tests('TESTS_INDEPENDENT.txt'); A['P1']['points']=0.9992 # printed as +1.00 in the table; the exact value is in the study's README
assert '+0.9992 points' in open(D+'/README.md').read()
g={}
for l in open(D+'/results/TESTS.txt'):
    m=re.match(r'  (I0|A\d|F\d|HAND|LONG) .* '+n+' +'+n+'$',l.rstrip())
    if m: g[m[1]]=dict(practised=float(m[2]),sealed=float(m[3]))
assert {'I0','A8','F8'}<=set(g)
json.dump(dict(commit='5edeed7dc8802a0d29bd60e9eb6979c4b904d08e',first=A,second=B,scores=g),open('data/improver1.json','w'),indent=1); print(A,B,g,sep='\n')
