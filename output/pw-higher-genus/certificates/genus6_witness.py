from fractions import Fraction as F
from itertools import product
# Q(zeta), zeta^2+zeta+1=0
class E:
 def __init__(self,a=0,b=0): self.a,self.b=F(a),F(b)
 def __add__(self,x):
  if not isinstance(x,E): x=E(x)
  return E(self.a+x.a,self.b+x.b)
 __radd__=__add__
 def __neg__(self): return E(-self.a,-self.b)
 def __sub__(self,x): return self+-x
 def __mul__(self,x):
  if not isinstance(x,E): x=E(x)
  return E(self.a*x.a-self.b*x.b,self.a*x.b+self.b*x.a-self.b*x.b)
 __rmul__=__mul__
 def inv(self):
  n=self.a*self.a-self.a*self.b+self.b*self.b
  return E((self.a-self.b)/n,-self.b/n)
 def __truediv__(self,x): return self*x.inv()
 def __pow__(self,n):
  if n<0:return self.inv()**(-n)
  y=E(1)
  for _ in range(n):y=y*self
  return y
 def __eq__(self,x): return isinstance(x,E) and (self.a,self.b)==(x.a,x.b)
 def __repr__(self):return f'({self.a})+({self.b})z'
zeta=E(0,1); one=E(1); zero=E()
xs=list(product(range(3),repeat=6)); ix={x:i for i,x in enumerate(xs)}
Z=[zero]*729
def plus(u,v):return [a+b for a,b in zip(u,v)]
def minus(u,v):return [a-b for a,b in zip(u,v)]
def scale(a,v):return [a*x for x in v]
def bas(j):r=Z.copy();r[j]=one;return r
def A(k,v,n=1):
 r=Z.copy()
 for i,x in enumerate(xs):
  y=list(x);y[k]=(y[k]+n)%3;r[ix[tuple(y)]]=v[i]
 return r
def B(k,v,n=1):return [(zeta**((-n*x[k])%3))*v[i] for i,x in enumerate(xs)]
def gen(g,v):
 k=(abs(g)-1)//2;n=1 if g>0 else -1
 return (A if abs(g)%2 else B)(k,v,n)
def rho(w,v):
 for g in reversed(w):v=gen(g,v)
 return v
def inv(w):return [-g for g in reversed(w)]
u=[one,-zeta,zero]
v=[u[x[0]]*u[x[1]]*u[x[2]]*u[x[3]]*u[x[4]]*u[x[5]] for x in xs]
cs=[v,scale(-(zeta**2),v)]+[Z.copy() for _ in range(4)]
zg={g:minus(gen(g,cs[(g-1)//2]),cs[(g-1)//2]) for g in range(1,13)}
for g in range(1,13): zg[-g]=scale(-one,gen(-g,zg[g]))
def coc(w):
 r=Z.copy()
 for g in reversed(w):r=plus(zg[g],gen(g,r))
 return r
def D(k,v):return [(zeta**((-x[k]*(x[k]-1)//2)%3))*v[i] for i,x in enumerate(xs)]
def Q(k,v):return scale((one-zeta).inv(),plus(plus(v,scale(zeta**2,A(k,v))),A(k,v,2)))
def M(k,v):return [(zeta**(((x[k]-x[k+1])*(x[k]-x[k+1]+1))%3))*v[i] for i,x in enumerate(xs)]


def C(i):return [2*i-1,2*i,-(2*i-1),-2*i]
gamma=C(1)+C(3)+C(4)
D=C(3)+C(4)
h0=[1,3,-1,-3]
def trace(x):return 2*x.a-x.b
assert coc(gamma)==scale(zeta-one,v)
print('rho(gamma) fixes v:',rho(gamma,v)==v)
print('ell z(gamma):',coc(gamma)[0], 'beta(gamma):',trace(coc(gamma)[0]))
for n in range(4):
 gn=gamma*n
 L=gn+D+inv(gn)+inv(D)
 ta=gn+[1]+inv(gn)
 tb=L+[3]+inv(L)
 th=ta+tb+inv(ta)+inv(tb)
 period=trace(coc(th)[0])
 print('n=',n,'beta(T^n h0)=',period,'expected',-1+3*n)
 assert period == -1+3*n
