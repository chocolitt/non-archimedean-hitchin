#!/usr/bin/env python3
"""Independent twisted cup calculation; Python standard library only."""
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
xs=list(product(range(3),repeat=3)); ix={x:i for i,x in enumerate(xs)}
Z=[zero]*27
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
v=[u[x[0]]*u[x[1]]*u[x[2]] for x in xs]
cs=[v,scale(-(zeta**2),v),Z.copy()]
zg={g:minus(gen(g,cs[(g-1)//2]),cs[(g-1)//2]) for g in range(1,7)}
for g in range(1,7): zg[-g]=scale(-one,gen(-g,zg[g]))
def coc(w):
 r=Z.copy();pre=[]
 for g in w:r=plus(r,rho(pre,zg[g]));pre.append(g)
 return r
def D(k,v):return [(zeta**((-x[k]*(x[k]-1)//2)%3))*v[i] for i,x in enumerate(xs)]
def Q(k,v):return scale((one-zeta).inv(),plus(plus(v,scale(zeta**2,A(k,v))),A(k,v,2)))
def M(k,v):return [(zeta**(((x[k]-x[k+1])*(x[k]-x[k+1]+1))%3))*v[i] for i,x in enumerate(xs)]

def conj(a):return E(a.a-a.b,-a.b)
def inner(a,b):return sum((x*conj(y) for x,y in zip(a,b)),zero)
rel=sum(([g,g+1,-g,-g-1] for g in [1,3,5]),[])
pre=[];cup=zero
for g in rel:
 cup=cup+inner(coc(pre),rho(pre,zg[g]));pre.append(g)
for g in range(1,7):cup=cup-inner(zg[g],gen(g,zg[-g]))
print('twisted hermitian cup over base=',cup)
print('coordinate cup on degree-81 cover X=',3*cup)
print('cup / (zeta^2-zeta)=',3*cup/(zeta**2-zeta))

assert coc(rel)==Z
assert cup == 8*(zeta-zeta**2)
assert 3*cup/(zeta**2-zeta) == E(-24)
# The Shapiro embedding has rows zeta^c times the 27 coordinate functionals.
# Each coordinate occurs exactly three times, with unit norm, so J*J=3I.
counts=[0]*27
for c in range(3):
 for r in xs:
  j=ix[tuple((-a)%3 for a in r)]
  assert (zeta**c)*conj(zeta**c)==one
  counts[j]+=1
assert counts==[3]*27
from pathlib import Path
import json
result={'base_twisted_cup':[int(cup.a),int(cup.b)],
        'shapiro_pairing_multiplier':3,
        'cover_complex_cup':[int(3*cup.a),int(3*cup.b)],
        'saturated_real_cup':-24,'optimal_elliptic_degree':24}
Path(__file__).with_name('twisted_cup_degree_result.json').write_text(json.dumps(result,indent=2)+'\n')
print('All exact twisted cup assertions passed.')
