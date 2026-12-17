"""Reduce the public CIE-1 raw files to one row per lineage, generation and version.
usage: extract.py CIE1_CLONE > data/cie1.tsv     (clone at commit 9c325586505c6f3e0a73f303c389846ba9795660)
Work = search units + learning units. never_equal = what the never-learning engine solves with exactly that total work."""
import sys,gzip,glob,os
L=36000; root=sys.argv[1]
def equal(rows,total):
    if sum(u for _,u in rows)<=total: return sum(o==1 for o,_ in rows)
    lo,hi=0,max(u for _,u in rows)
    while lo<hi:
        m=(lo+hi+1)//2
        if sum(min(u,m) for _,u in rows)<=total: lo=m
        else: hi=m-1
    return sum(o==1 and u<=lo for o,u in rows)
print('domain','condition','seed','generation','version','tasks','solved','wrong','search_work','learning_work','never_equal',sep='\t')
for f in sorted(glob.glob(os.path.join(root,'results/raw/*.tsv.gz'))):
    A={}
    for l in gzip.open(f,'rt'):
        x=l.rstrip('\n').split('\t'); rows=[tuple(map(int,t.split(':')[:2])) for t in x[7].split()]
        if x[0]=='R' and x[4] in ('NEVER','EVOF','EVO2'): A[x[4],int(x[5])]=(x[1:4],rows,int(x[6]))
    for (v,g),(k,r,c) in sorted(A.items()):
        if v=='NEVER': continue
        print(*k,g,v,len(r),sum(o==1 for o,_ in r),sum(o==-1 for o,_ in r),sum(u for _,u in r),c,equal(A['NEVER',g][1],sum(u for _,u in r)+c),sep='\t')
