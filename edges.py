"""Two rows in a 2 by 3 ladder. Exact spin/mark law; interval relative entropy."""
from fractions import Fraction as F
from itertools import product
from flint import arb,ctx

if not __debug__:raise RuntimeError("enable assertions")
ctx.prec=180
def ball(z):
    return arb(z.numerator)/z.denominator
def kl(a,b):
    return sum(ball(p)*(ball(p)/ball(q)).log() for p,q in zip(a,b) if p)
def tv(a,b):
    return sum(abs(x-y) for x,y in zip(a,b))/2
def normalize(v):
    return [F(x,sum(v)) for x in v]
spins=list(product((-1,1),repeat=6))
edges=[(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)]
def check(r):
    # r=exp(2 beta); up to two exterior pins per corner on this finite graph.
    fields=[2,0,-2,1,0,-1]
    def law(sign):
        return normalize([r**(sum(s[i]==s[j] for i,j in edges)+
                        sum(max(0,sign*m*s[i]) for i,m in enumerate(fields))) for s in spins])
    P=[(a+2*b)/3 for a,b in zip(law(1),law(-1))]
    Q=law(0)
    def obs(s,j):
        i,k=edges[j]
        return F(r-1,r) if s[i]==s[k] else 0
    def marks(mu):
        out=[F(0)]*16
        for s,w in zip(spins,mu):
            for b in range(16):
                z=w
                for j in range(4):
                    p=obs(s,j)
                    z*=p if b>>j&1 else 1-p
                out[b]+=z
        assert sum(out)==1
        return out
    def marg(m):return [sum(m[4*u:4*u+4]) for u in range(4)]
    def second(m,a):
        return normalize(m[a*4:a*4+4])

    def estimate(m):
        def h(u,j):return F(r+1,r-1) if u>>j&1 else -1
        return sum(prob*h(u,0)*h(u,1) for u,prob in enumerate(m))
    A,B=marks(P),marks(Q)
    # Bits 2 and 3 are exposed first (the lower row).
    s1,s0=marg(A),marg(B)
    costs=kl(s1,s0)
    total=tv(s1,s0)
    free=F(r-1,r+1)**2
    for past in range(4):
        p,q=second(A,past),second(B,past)
        costs+=ball(s1[past])*kl(p,q)
        total+=s1[past]*tv(p,q)
        assert estimate(q)>=free
    assert abs(costs-kl(A,B))<arb('1e-48')
    assert costs<kl(P,Q)<6*arb(r).log()
    assert ball(total)**2<costs
    for law0,m in [(P,A),(Q,B)]:
        assert estimate(m)==sum(z*s[0]*s[2] for z,s in zip(law0,spins))
    assert estimate(A)<0<free<=estimate(B)
    wrong=sum(z for b,z in enumerate(A) if b&3==3)
    assert wrong!=estimate(A) # open connectivity alone cannot encode signed correlations
    print("r",r,"signed",estimate(A),"free ladder",estimate(B),"free path",free)
    print("KL marks",costs.str(10),"spins",kl(P,Q).str(10))
for r in [2,3,5,11]:check(r)
