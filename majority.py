"""Exact line inversions and independent planar dual crossing controls."""
from itertools import product
from fractions import Fraction as F
from math import factorial

if not __debug__:raise RuntimeError("enable assertions")
def tie(signs):
    a=s=1
    for b in signs:
        a*=b
        s+=a
    return int(abs(s)==1)
def transform(z,k,w):
    a=list(z)
    for bit in range(k-1):
        for i in range(len(a)):
            if i>>bit&1:a[i]=w*a[i]+(1-w)*a[i^(1<<bit)]
    return a
def expectation(z,idx,p):
    # independent forward enumeration conditional on a fixed input
    sub=idx
    n=idx.bit_count()
    y=0
    while True:
        t=sub.bit_count()
        y+=z[sub]*(p**t)*((1-p)**(n-t))
        if not sub:return y
        sub=(sub-1)&idx

count=wrong=0
for k,r in product((3,5,7,9),(2,3,5,55)):
    vals=[tie([1 if i>>j&1 else -1 for j in range(k-1)]) for i in range(1<<(k-1))]
    p=F(r-1,r)
    z=transform(vals,k,1/p)
    assert max(map(abs,z))<=F(r+1,r-1)**(k-1)
    assert all(expectation(z,i,p)==val for i,val in enumerate(vals))
    assert transform(z,k,F(r,r+1))!=vals
    assert all(tie([a*b for a,b in zip(x,x[1:])])==int(abs(sum(x))==1)
               for x in product((-1,1),repeat=k))
    count+=len(z)
    wrong+=1
print("exact inverse checks",count,"wrong mark parameters detected",wrong)

def check(W,H):
    # Horizontal primal crossing versus closed dual vertical crossing.
    # Rectangular array W x H vertices.
    up,down=(0,-1),(0,H-1)
    def face(i,j):
        if j<0:return up
        if j>=H-1:return down
        return (i,j)
    edges=[((i,j),(i+1,j),face(i,j-1),face(i,j))
           for i in range(W-1) for j in range(H)]
    edges += [((i,j),(i,j+1),face(i-1,j),face(i,j))
              for i in range(W) for j in range(H-1)]
    def reach(start,E):
        seen=set(start)
        while True:
            n=len(seen)
            for a,b in E:
                if a in seen or b in seen:seen.update((a,b))
            if n==len(seen):return seen
    failures=0
    for mask in range(1<<len(edges)):
        red=[];blue=[]
        for l,(a,b,c,d) in enumerate(edges):
            if mask>>l&1:red.append((a,b))
            elif a[1]==b[1] or 0<a[0]<W-1:blue.append((c,d))
        left=reach([(0,j) for j in range(H)],red)
        ok=any(x==W-1 for x,y in left)
        assert ok!=(down in reach([up],blue))
        failures+=int(not ok)
    print("planar cross",W,H,"tested",1<<len(edges),"without horizontal crossing",failures)
check(3,3)
check(4,3)
e0=sum(F(1,factorial(i)) for i in range(9))
a=F(59,200)
assert 6*e0/(e0**4+1)<a
assert 2*a**4*(4-3*a)/(1-a)**2<F(1,10)
assert 4/(e0**4-1)<F(1,12)
b=F(3,10)
assert 2*b**4*(4-3*b)/(1-b)**2>F(1,10)
print("line constants passed; coarse 3/10 fails the proposed 1/10 test")
