"""Independent full-cochain norm-constraint certificate; Python stdlib only.

The surface is bordered genus 2: F(a1,b1,a2,b2), so there is NO surface
relation. Supported q values are 3 (sanity), 5, 7, and 11. Arithmetic
is exact in a prime field with a specified primitive q-th root.
Every row is z(c^q)=0 for a mapping-class image c of a1,b1,a2,b2,Theta.
A rank 3*q*q certificate leaves exactly the q*q-dimensional coboundaries.
"""
from itertools import product
from time import monotonic
import sys
q=int(sys.argv[1]) if len(sys.argv)>1 else 5
p,zeta={5:(11,3),3:(7,2),7:(29,16),11:(23,2)}[q]
max_steps=int(sys.argv[2]) if len(sys.argv)>2 and sys.argv[2].isdigit() else 19
assert pow(zeta,q,p)==1 and zeta%p!=1
d=q*q;n=4*d
coords=list(product(range(q),repeat=2));ix={x:j for j,x in enumerate(coords)}
identity=(list(range(d)),[1]*d)
R=[]
for k in range(2):
    perm=[]
    for x in coords:
        y=list(x);y[k]=(y[k]+1)%q;perm.append(ix[tuple(y)])
    R.append((perm,[1]*d))
    R.append((list(range(d)),[pow(zeta,(-x[k])%q,p) for x in coords]))
R0=R[:]
Z=[[[int(j==h*d+i) for j in range(n)] for i in range(d)] for h in range(4)]
def compose(a,b):return ([a[0][j] for j in b[0]],[a[1][j]*b[1][i]%p for i,j in enumerate(b[0])])
def invert(a):
    perm=[0]*d;phase=[0]*d
    for i,j in enumerate(a[0]):perm[j]=i;phase[j]=pow(a[1][i],-1,p)
    return perm,phase
def act(a,m):
    out=[None]*d
    for i,j in enumerate(a[0]):out[j]=[a[1][i]*v%p for v in m[i]]
    return out
def plus(a,b):return [[(x+y)%p for x,y in zip(ra,rb)] for ra,rb in zip(a,b)]
def inverse_word(w):return [-x for x in reversed(w)]
def evaluate(word,R,Z):
    rr=identity;zz=[[0]*n for _ in range(d)]
    for k in word:
        r=R[abs(k)-1];v=Z[abs(k)-1]
        if k<0:r=invert(r);v=[[-x%p for x in row] for row in act(r,v)]
        zz=plus(zz,act(rr,v));rr=compose(rr,r)
    return rr,zz
Theta=[3,-4,-3,2]
autos=[('alpha1',{1:[1,2]}),('nu1',{2:[2,1]}),('alpha2',{3:[3,4]}),('nu2',{4:[4,3]}),('tau',{1:[1]+Theta,2:inverse_word(Theta)+[2]+Theta,3:inverse_word(Theta)+[3]})]
curves=[('a1',[1]),('b1',[2]),('a2',[3]),('b2',[4]),('Theta',Theta)]
def step(R,Z,a):
    r=R[:];v=Z[:]
    for k,word in autos[a][1].items():r[k-1],v[k-1]=evaluate(word,R,Z)
    return r,v
basis={};rows_seen=0;pivot_sources=[]
def add_row(row,source):
    global rows_seen
    rows_seen+=1
    # Every asserted necessary constraint MUST vanish on all coboundaries.
    for j in range(d):
        value=sum(ph[j]*row[h*d+pm[j]]-row[h*d+j] for h,(pm,ph) in enumerate(R0))
        assert value%p==0,(source,j,'does not annihilate coboundaries')
    row=row[:]
    for col in range(n):
        a=row[col]
        if not a:continue
        if col in basis:
            b=basis[col];row=[(v-a*w)%p for v,w in zip(row,b)]
        else:
            iv=pow(a,-1,p);basis[col]=[v*iv%p for v in row]
            pivot_sources.append(source);return

def constrain(R,Z,prefix):
    for name,word in curves:
        r,v=evaluate(word,R,Z);total=v;term=v;rr=r
        for _ in range(1,q):term=act(r,term);total=plus(total,term);rr=compose(rr,r)
        assert rr==identity
        for j,row in enumerate(total):add_row(row,(prefix,name,j))

start=monotonic();constrain(R,Z,0)
print('q',q,'field',p,'zeta',zeta,'cochain variables',n,'NO SURFACE RELATION',flush=True)
print('prefix 0 rank',len(basis),'kernel',n-len(basis),'beyond coboundaries',n-len(basis)-d,flush=True)
fixed_sequence=[1,2,2,3,4,0,1,3,0,4,4,4,0,3,3,0,3,1,4]
sequence=[]
for count,a in enumerate(fixed_sequence[:max_steps],1):
    sequence.append(autos[a][0]);R,Z=step(R,Z,a)
    constrain(R,Z,count)
    print('prefix',count,sequence[-1],'rank',len(basis),'kernel',n-len(basis),'beyond coboundaries',n-len(basis)-d,flush=True)
    assert len(basis)<=n-d
    if len(basis)==n-d:break
print('sequence:',','.join(sequence),flush=True)
if '--pivots' in sys.argv: print('pivot sources:',pivot_sources,flush=True)
print('rows',rows_seen,'elapsed',round(monotonic()-start,2),flush=True)
if q!=3:
    if q==5: assert len(basis)==75, 'Expected rank75 not attained'
    if len(basis)==n-d:print('CERTIFIED: kernel consists exactly of',d,'coboundaries.',flush=True)
    else:print('INCOMPLETE: non-coboundary kernel dimension',n-d-len(basis),flush=True)
else:
    assert len(basis)<27, 'Sanity check failed: would contradict genus3 example'
    print('SANITY PASSED: cubic case retains nontrivial cohomology.',flush=True)
