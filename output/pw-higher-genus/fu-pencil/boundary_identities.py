#!/usr/bin/env python3
"""Exact Hesse, boundary-isogeny, and genus-four quotient identities.
Python standard library only; all arithmetic is in Q(zeta_3).
"""
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from pathlib import Path
import json

@dataclass(frozen=True)
class E:
    a: Fraction = Fraction(0)
    b: Fraction = Fraction(0)
    def __post_init__(self):
        object.__setattr__(self,'a',Fraction(self.a))
        object.__setattr__(self,'b',Fraction(self.b))
    def __add__(self,other):
        other=other if isinstance(other,E) else E(other)
        return E(self.a+other.a,self.b+other.b)
    __radd__=__add__
    def __neg__(self):return E(-self.a,-self.b)
    def __sub__(self,other):return self+-other
    def __mul__(self,other):
        if not isinstance(other,(int,Fraction,E)):return NotImplemented
        other=other if isinstance(other,E) else E(other)
        return E(self.a*other.a-self.b*other.b,
                 self.a*other.b+self.b*other.a-self.b*other.b)
    __rmul__=__mul__
    def inverse(self):
        norm=self.a*self.a-self.a*self.b+self.b*self.b
        return E((self.a-self.b)/norm,-self.b/norm)
    def __pow__(self,n):
        if n<0:return self.inverse()**(-n)
        result=E(1)
        for _ in range(n):result=result*self
        return result
    def conjugate(self):return E(self.a-self.b,-self.b)
    def norm(self):return (self*self.conjugate()).a
ZERO=E();ONE=E(1);zeta=E(0,1);delta=zeta-zeta**2
assert zeta**3==ONE and delta**2==E(-3)

# Sparse polynomial ring Q(zeta)[t,Y,Z,r,lambda,w].
N=6
class Poly:
    def __init__(self,terms=None):
        if isinstance(terms,Poly):self.terms=terms.terms.copy();return
        if not isinstance(terms,dict):terms={(0,)*N:(terms if isinstance(terms,E) else E(terms or 0))}
        self.terms={m:c for m,c in terms.items() if c!=ZERO}
    def __add__(self,other):
        other=Poly(other);result=self.terms.copy()
        for m,c in other.terms.items():result[m]=result.get(m,ZERO)+c
        return Poly(result)
    __radd__=__add__
    def __neg__(self):return Poly({m:-c for m,c in self.terms.items()})
    def __sub__(self,other):return self+-Poly(other)
    def __rsub__(self,other):return Poly(other)+-self
    def __mul__(self,other):
        other=Poly(other);result={}
        for m,c in self.terms.items():
            for n,d in other.terms.items():
                exponent=tuple(a+b for a,b in zip(m,n))
                result[exponent]=result.get(exponent,ZERO)+c*d
        return Poly(result)
    __rmul__=__mul__
    def __pow__(self,n):
        result=Poly(1)
        for _ in range(n):result=result*self
        return result
    def __eq__(self,other):return self.terms==Poly(other).terms
    def scale_variables(self,scalars):
        result={}
        for m,c in self.terms.items():
            for j,k in enumerate(m):c=c*scalars[j]**k
            result[m]=c
        return Poly(result)
def variable(i):
    exponent=[0]*N;exponent[i]=1
    return Poly({tuple(exponent):ONE})
t,Y,Z,r,lam,w=[variable(i) for i in range(N)]

# Degree-three map E0 -> E0 and its quotient pencil.
# F(t)=numerator/denominator; F(t)-1=other_numerator/denominator.
numerator=delta*(t+zeta**2)**3
other_numerator=delta*(t+zeta)**3
denominator=9*t*(t-1)
assert numerator-denominator==other_numerator
H=t**2-t+1
assert (t+zeta)*(t+zeta**2)==H
assert numerator*other_numerator==-3*H**3
# w'=-H/(3w^2); cross-multiplied identity w'^3=F(F-1), modulo w^3=t(t-1).
left=-H**3*denominator**2-27*w**6*numerator*other_numerator
right=81*H**3*(w**3-t*(t-1))*(w**3+t*(t-1))
assert left==right
# Numerator does not vanish at poles t=0 or t=1, so the rational map has degree 3.
assert delta*(zeta**2)**3!=ZERO
assert delta*(ONE+zeta**2)**3!=ZERO

# Quotient of T': 1+Y^3+Z^3+lambda*YZ=0, r^3=YZ.
# The B-invariant coordinates are r and s=Y^3-Z^3.
F=1+Y**3+Z**3+lam*Y*Z
G=r**3-Y*Z
s=Y**3-Z**3
hyp=s**2-(1+lam*r**3)**2+4*r**9
factor=Y**3+Z**3-1-lam*r**3
assert hyp==F*factor+G*(lam*factor+4*(r**6+r**3*Y*Z+(Y*Z)**2))
B_scalars=[ONE,zeta,zeta**2,ONE,ONE,ONE]
assert F.scale_variables(B_scalars)==F
assert G.scale_variables(B_scalars)==G
assert s.scale_variables(B_scalars)==s
assert r.scale_variables(B_scalars)==r
# Remaining central automorphism r -> zeta*r fixes the quotient equation.
assert hyp.scale_variables([ONE,ONE,ONE,zeta,ONE,ONE])==hyp

# Hesse basepoints and their projective Heisenberg orbit.
u=(ONE,-zeta,ZERO)
def normalize(point):
    scalar=next(a for a in point if a!=ZERO).inverse()
    return tuple(scalar*a for a in point)
def A(point):return point[2],point[0],point[1]
def B(point):return point[0],zeta**2*point[1],zeta*point[2]
orbit=set()
for a in range(3):
    for b in range(3):
        point=u
        for _ in range(b):point=B(point)
        for _ in range(a):point=A(point)
        point=normalize(point);orbit.add(point)
        assert sum((x**3 for x in point),ZERO)==ZERO
        assert point[0]*point[1]*point[2]==ZERO
assert len(orbit)==9

# Central-component period ideal.
f={1:zeta-ONE,2:zeta**2-ONE}
f[-1]=-(zeta**-1)*f[1];f[-2]=-(zeta**-1)*f[2]
def period(word):
    phase=0;value=ZERO
    for letter in word:
        value=value+zeta**(phase%3)*f[letter]
        phase+=1 if letter>0 else -1
    return phase%3,value
assert period([1,1,1])==(0,ZERO)
assert period([2,2,2])==(0,ZERO)
assert period([-2,-1])==(1,ZERO)
assert period([1,-2])==(0,delta)
assert period([1,1,-2,-1])==(0,zeta*delta)
ideal_det=delta.a*(zeta*delta).b-delta.b*(zeta*delta).a
assert ideal_det==3 and delta.norm()==3
# Normalized plumbing parameters v_+~r, v_-~-zeta*r have cubes +r^3,-r^3.
assert ONE**3==ONE and (-zeta)**3==E(-1)
weights=[a*b*c for a,b,c in product(u,repeat=3)]
nonzero=[a for a in weights if a!=ZERO]
assert len(nonzero)==8 and all(a.norm()==1 for a in nonzero)
assert sum((3*a.norm() for a in weights),Fraction(0))==24

result={
    'boundary_rational_map_degree':3,
    'F_minus_one_identity':True,
    'elliptic_lift_cube_identity':True,
    'genus4_elimination_identity':True,
    'B_invariance':True,
    'central_C3_invariance':True,
    'Hesse_orbit_size':len(orbit),
    'central_period_ideal_index':int(ideal_det),
    'nonzero_central_component_weights':len(nonzero),
    'total_boundary_map_degree':24,
    'plumbing_principal_part_coefficients':['1','-zeta','0'],
}
Path(__file__).with_name('boundary_identities_result.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
print('All exact boundary identities passed.')
