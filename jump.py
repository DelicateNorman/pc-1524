"""Tiny exact generators and real-ball semigroups for two replicas and one."""
from flint import arb,arb_mat,fmpq as Q,fmpq_mat,ctx
from itertools import product
if not __debug__:raise RuntimeError("enable assertions")
ctx.prec=160
X=list(product([-1,1],repeat=3))
n=len(X)
def sq(v):return v*v  # explicit interval multiplication also at zero

def check(sign,t,r=5):
    bonds=[(0,1,1),(1,2,1),(0,2,sign)]
    weights=[r**sum(s[i]*s[j]==b for i,j,b in bonds) for s in X]
    pi=[Q(u,sum(weights)) for u in weights]
    def updates(s,i):
        a,b=[X.index(s[:i]+(m,)+s[i+1:]) for m in (-1,1)]
        return a,b,Q(weights[b],weights[a]+weights[b])

    L=fmpq_mat(n,n)
    C=fmpq_mat(n*n,n*n)
    for i,x in enumerate(X):
        for site in range(3):
            a,b,p=updates(x,site)
            L[i,a]+=1-p
            L[i,b]+=p
            L[i,i]-=1
            for j,y in enumerate(X):
                c,d,q=updates(y,site)
                h=n*i+j
                C[h,n*a+c]+=1-max(p,q)
                C[h,n*b+d]+=min(p,q)
                C[h,n*b+c]+=max(p-q,0)
                C[h,n*a+d]+=max(q-p,0)
                C[h,h]-=1

    assert all(pi[i]*L[i,j]==pi[j]*L[j,i] for i,j in product(range(n),repeat=2))
    assert all(sum(C[h,n*k+j] for j in range(n))==L[h//n,k] and
               sum(C[h,n*j+k] for j in range(n))==L[h%n,k]
               for h,k in product(range(n*n),range(n)))
    P=(arb_mat(L)*t).exp()
    S=(arb_mat(C)*t).exp()
    eps=1-sum(S[h,n*i+i] for h,i in product(range(n*n),range(n)))/(n*n)
    mu=[sum(P[i,j] for i in range(n))/n for j in range(n)]
    w=[(mu[i]/pi[i]).sqrt() for i in range(n)]
    dot=[sum(mu[i]*L[i,j] for i in range(n)) for j in range(n)]
    assert sum(map(abs,dot))<6*eps
    def energy(f,sites=range(3)):
        return sum(pi[i]*L[i,j]*sq(f[i]-f[j]) for i in range(n) for j in range(n)
                   if all(X[i][a]==X[j][a] for a in range(3) if a not in sites))/2
    assert 4*energy(w)<-sum(dot[i]*(mu[i]/pi[i]).log() for i in range(n))
    blocks=[[i for i,x in enumerate(X) if x[2]==s] for s in [-1,1]]
    resampled=list(mu)
    dirichlet=0
    for block in blocks:
        mass=sum(mu[i] for i in block)
        eq=sum(pi[i] for i in block)
        f={i:(mu[i]*eq/(mass*pi[i])).sqrt() for i in block}
        for i in block:resampled[i]=mass*pi[i]/eq
        dirichlet+=mass*sum(pi[i]*L[i,j]*sq(f[i]-f[j])/(2*eq)
                            for i,j in product(block,repeat=2))
    assert abs(dirichlet-energy(w,[0,1]))<arb('1e-36')

    tv=sum(abs(mu[i]-resampled[i]) for i in range(n))/2
    for F in [[sum(x) for x in X],[1 if sum(x)>0 else -1 for x in X]]:
        V=sum(mu[i]*F[i]**2 for i in range(n))
        WF=[w[i]*F[i] for i in range(n)]
        raw=sum(mu[i]*P[i,j]*F[i]*F[j] for i,j in product(range(n),repeat=2))
        sym=sum(pi[i]*P[i,j]*WF[i]*WF[j] for i,j in product(range(n),repeat=2))
        assert abs(raw-sym)<max(F)**2*t*energy(w)
        assert V*(-t*energy(WF)/V).exp()<sym
        assert abs(raw)<2*max(F)**2*(1+9*t)*eps
    print("triangle",sign,"time",t,"p(full disagreement)",eps.str(9),"TV on resampling",tv.str(9))
for sign in [-1,1]:
    for t in [1,3]:check(sign,t)
