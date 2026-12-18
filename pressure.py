"""Independent spin and bond counts for the pressure-derivative step."""
from fractions import Fraction as F
from itertools import product
from math import comb
if not __debug__:raise RuntimeError("enable assertions")
W,H=4,3
n=W*H
pin=[i for i in range(n) if i%W in (0,W-1) or i//W in (0,H-1)]
E=[(i,i+j) for i in range(n) for j in (1,W) if (j==1 and i%W<W-1) or (j==W and i//W<H-1)]
m=len(E)
assert m==17
def counts(wired):
    spin=[0]*(m+1)
    pair=[0]*(m+1)
    for x in product((-1,1),repeat=n):
        if wired and any(x[i]!=1 for i in pin):continue
        k=sum(x[i]==x[j] for i,j in E)
        spin[k]+=1
        pair[k]+=x[5]*x[6]
    fk=[0]*(m+1)
    same=[0]*(m+1)
    for mask in range(1<<m):
        blocks=list(range(n))
        if wired:
            for i in pin:blocks[i]=0
        for k,(i,j) in enumerate(E):
            if mask>>k&1 and blocks[i]!=blocks[j]:
                a,b=blocks[i],blocks[j]
                blocks=[a if x==b else x for x in blocks]
        wt=1<<(len(set(blocks))-int(wired))
        k=mask.bit_count()
        fk[k]+=wt
        if blocks[5]==blocks[6]:same[k]+=wt
    for coeff,other in [(spin,fk),(pair,same)]:
        for k in range(m+1):
            assert sum(comb(j,k)*coeff[j] for j in range(k,m+1))==other[k]
    return spin,pair,fk

def calc(c,r):
    spin,pair,fk=c
    Z=sum(a*r**j for j,a in enumerate(spin))
    corr=F(sum(a*r**j for j,a in enumerate(pair)),Z)
    grad=F(sum((2*j-m)*a*r**j for j,a in enumerate(spin)),Z)
    opened=F(sum(j*a*(r-1)**j for j,a in enumerate(fk)),Z)
    return corr,grad,opened
q0,q1=counts(False),counts(True)
for r in (2,3,5,55):
    a,b,c=[x-y for x,y in zip(calc(q1,r),calc(q0,r))]
    assert a>0 and b>0 and c>0
    assert 2*c==F(r-1,r)*b
    assert c!=F(r-1,r)*b
print("all 72 coefficients for spin and bond sums agree; four derivative comparisons and factor-two controls passed")
