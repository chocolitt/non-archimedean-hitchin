"""Exact Q(zeta_3) certificate for the complete one-handle reduction.
No third-party dependencies. Expected ranks: 5 before, 6 after the
alpha-conjugated cube constraint. These are ranks on six local cochain
coordinates; tensoring with other handles preserves the conclusion.
"""
from fractions import Fraction
class E:
    def __init__(self, a=0, b=0): self.a,self.b=Fraction(a),Fraction(b)
    def __add__(s,t):
        if not isinstance(t,E): t=E(t)
        return E(s.a+t.a,s.b+t.b)
    __radd__=__add__
    def __neg__(s): return E(-s.a,-s.b)
    def __sub__(s,t): return s+(-t if isinstance(t,E) else E(-t))
    def __mul__(s,t):
        if not isinstance(t,E):t=E(t)
        return E(s.a*t.a-s.b*t.b,s.a*t.b+s.b*t.a-s.b*t.b)
    __rmul__=__mul__
    def __truediv__(s,t):
        if not isinstance(t,E):t=E(t)
        norm=t.a*t.a-t.a*t.b+t.b*t.b
        return s*E((t.a-t.b)/norm,-t.b/norm)
    def __eq__(s,t):
        if not isinstance(t,E):t=E(t)
        return s.a==t.a and s.b==t.b
    def __repr__(s): return f'({s.a})+({s.b})*zeta'
z=E(0,1)
I=[[E(int(i==j)) for j in range(3)] for i in range(3)]
A=[[E(int(i==(j+1)%3)) for j in range(3)] for i in range(3)]
B=[[([E(1),z*z,z][i] if i==j else E()) for j in range(3)] for i in range(3)]
Dinv=[[([E(1),E(1),z][i] if i==j else E()) for j in range(3)] for i in range(3)]
def mul(a,b):return [[sum((x*y for x,y in zip(row,col)),E()) for col in zip(*b)] for row in a]
def add(a,b):return [[x+y for x,y in zip(ra,rb)] for ra,rb in zip(a,b)]
def scale(t,a):return [[t*x for x in row] for row in a]
def rank(a):
    a=[row[:] for row in a];k=0
    for j in range(len(a[0])):
        pivot=next((i for i in range(k,len(a)) if a[i][j]!=0),None)
        if pivot is None:continue
        a[k],a[pivot]=a[pivot],a[k]
        q=a[k][j];a[k]=[x/q for x in a[k]]
        for i in range(len(a)):
            if i!=k:
                q=a[i][j];a[i]=[x-q*y for x,y in zip(a[i],a[k])]
        k+=1
        if k==len(a):break
    return k
Z=[[E() for _ in range(3)] for _ in range(3)]
C=[x+y for x,y in zip(add(I,scale(-z,B)),add(A,scale(-z,I)))]
SA=add(add(I,A),mul(A,A));SB=add(add(I,B),mul(B,B))
constraints=C+[x+y for x,y in zip(SA,Z)]+[x+y for x,y in zip(Z,SB)]
# alpha: x'=D^-1(x+Ay). Apply SA to this.
conjugated=[x+y for x,y in zip(mul(SA,Dinv),mul(mul(SA,Dinv),A))]
assert rank(constraints)==5
assert rank(constraints+conjugated)==6
residual=[[E(1)],[z],[z*z],[E()],[E()],[z-E(1)]]
assert all(x==0 for row in mul(constraints,residual) for x in row)
image=mul(conjugated,residual)
assert image==[[E(1)+2*z]]*3
print('Exact ranks: before conjugated constraint = 5; after = 6.')
print('Conjugated constraint on residual parameter:', image)
print('All exact assertions passed.')
