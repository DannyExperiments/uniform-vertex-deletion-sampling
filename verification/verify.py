"""Small-instance exact diagnostics. Standard Python 3; not the proof."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb

def graph(n, bits, orient):
    p=[[0]*n for _ in range(n)]
    for i,(a,b) in enumerate(combinations(range(n),2)):
        p[a][b]=(bits>>i)&1
        p[b][a]=p[a][b]^orient
    return p

def obstruction(g,r,c):
    if c=='tournament':
        return next(((a,b,c) for a,b,c in combinations(r,3)
                     if g[a][b]==g[b][c]==g[c][a]),())
    if c=='cluster':
        return next(((a,b,c) for a,b,c in combinations(r,3)
                     if g[a][b]+g[a][c]+g[b][c]==2),())
    for k in (4,5):
        for v in combinations(r,k):
            ds=sorted(sum(g[x][y] for y in v) for x in v)
            if ds==[2]*k or (k==4 and ds==[1]*4):
                return v
    return ()

def count(g,k,c):
    allv=set(range(len(g)))
    def walk(A,B):
        if len(A)>k: return 0
        o=obstruction(g,sorted(allv-A),c)
        if not o:
            n=len(allv-A-B); j=k-len(A)
            return comb(n,j) if 0<=j<=n else 0
        ans=0
        for v in o:
            if v in B: continue
            ans+=walk(A|{v}, B)
            B=B|{v}
        return ans
    return walk(set(),set())

def memberships(g,r,c):
    if c=='tournament':
        return int(any(all(g[a][b] for a,b in combinations(p,2))
                       for p in permutations(r)))
    if c=='cluster':
        remaining=set(r)
        while remaining:
            a=min(remaining)
            s={a}|{x for x in remaining if g[a][x]}
            if not all(g[x][y] for x,y in combinations(s,2)): return 0
            if any(g[x][y] for x in s for y in remaining-s): return 0
            remaining-=s
        return 1
    return sum(all(g[a][b] for a,b in combinations(C,2))
               and not any(g[a][b] for a,b in combinations(set(r)-set(C),2))
               for j in range(len(r)+1) for C in combinations(r,j))

def check(c):
    ncheck=0
    for n in range(1,6):
        for bits in range(1<<comb(n,2)):
            g=graph(n,bits,c=='tournament')
            allv=set(range(n))
            for k in range(n+1):
                offsets=[memberships(g,tuple(sorted(allv-set(S))),c)
                         for S in combinations(range(n),k)]
                m=count(g,k,c)
                assert m==sum(bool(x) for x in offsets)
                if m:
                    # One unit of unnormalized proposal mass per true S.
                    assert sum(F(1,m) for x in offsets if x)==1
                ncheck+=1
    print(f'{c}: {ncheck} exact comparisons against independent membership oracles')
if __name__=='__main__':
    for c in ('cluster','split','tournament'): check(c)
