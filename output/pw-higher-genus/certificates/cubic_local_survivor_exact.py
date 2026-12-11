"""Exact characteristic-zero survivor for the cubic rank26 norm certificate."""
from cubic_local import E
from itertools import product
q=3;zeta=E(0,1);one=E(1);zero=E()
coords=list(product(range(3),repeat=2));ix={x:i for i,x in enumerate(coords)}
d=9
I=(list(range(d)),[one]*d)
R=[]
for k in range(2):
    perm=[]
    for x in coords:
        y=list(x);y[k]=(y[k]+1)%3;perm.append(ix[tuple(y)])
    R.append((perm,[one]*d))
    R.append((list(range(d)),[[one,zeta,zeta*zeta][(-x[k])%3] for x in coords]))
def compose(a,b):return ([a[0][j] for j in b[0]],[a[1][j]*b[1][i] for i,j in enumerate(b[0])])
def invert(a):
    pp=[0]*d;vv=[None]*d
    for i,j in enumerate(a[0]):pp[j]=i;vv[j]=one/a[1][i]
    return pp,vv
def act(a,v):
    out=[zero]*d
    for i,j in enumerate(a[0]):out[j]=a[1][i]*v[i]
    return out
u=[one,-zeta,zero];s=[u[x]*u[y] for x,y in coords]
Z=[[zero]*d,[zero]*d,[a-b for a,b in zip(act(R[2],s),s)],[a-b for a,b in zip(act(R[3],s),s)]]
def evaluate(word,R,Z):
    r=I;v=[zero]*d
    for k in word:
        rr=R[abs(k)-1];vv=Z[abs(k)-1]
        if k<0:rr=invert(rr);vv=[-a for a in act(rr,vv)]
        v=[a+b for a,b in zip(v,act(r,vv))];r=compose(r,rr)
    return r,v
def invword(w):return [-k for k in reversed(w)]
th=[3,-4,-3,2]
autos=[{1:[1,2]},{2:[2,1]},{3:[3,4]},{4:[4,3]}, {1:[1]+th,2:invword(th)+[2]+th,3:invword(th)+[3]}]
curves=[[1],[2],[3],[4],th]
r,h0=evaluate([1,3,-1,-3],R,Z)
assert r==I and h0[0]==one
for prefix,a in enumerate([None,1,2,2,3,4,0]):
    if a is not None:
        nr=R[:];nz=Z[:]
        for k,word in autos[a].items():nr[k-1],nz[k-1]=evaluate(word,R,Z)
        R,Z=nr,nz
    for word in curves:
        r,v=evaluate(word,R,Z);norm=[a+b+c for a,b,c in zip(v,act(r,v),act(r,act(r,v)))]
        assert all(x==zero for x in norm)
print('35 exact Q(zeta) norm-vector checks passed; nonzero h0 coordinate=1.')
