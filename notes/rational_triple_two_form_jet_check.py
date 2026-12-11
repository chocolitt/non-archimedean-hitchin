"""Exact finite-jet obstruction for Tyurina rational triple points.

Pure Python 3; rational arithmetic only. See
rational_triple_finite_jet_exclusions.md for the mathematical
criterion, finite truncation ranges, and the separate B_even,n=0 proof.

The six constant coordinates are xy,xz,xw,yz,yw,zw. A reported
SYMP False says every permitted constant value has zero Pfaffian.
This is a necessary jet test, so no claim of extension of a surviving
jet is made.

Corrected 2026-09-04: quotient representatives must eliminate EVERY
basis pivot. Stopping at the first nonpivot gave false first-order
exclusions for B_{0,4} and D_0. Both are retained below as regression
controls; B_{0,2k} uses the weighted proof and D_0 uses second jets.
"""
from fractions import Fraction as F
from itertools import combinations
from functools import reduce
from math import gcd
NV=4
zero=(0,)*NV

def poly(items): return {m:F(c) for m,c in items if c}
def add(a,b,scale=F(1)):
 r=a.copy()
 for m,c in b.items():
  r[m]=r.get(m,0)+scale*c
  if not r[m]: del r[m]
 return r

def mul(a,b):
 r={}
 for m,c in a.items():
  for n,d in b.items():
   q=tuple(x+y for x,y in zip(m,n));r[q]=r.get(q,0)+c*d
 return {m:c for m,c in r.items() if c}

def mon(m,c=F(1)):return {tuple(m):F(c)} if c else {}
def shift(a,m,c=F(1)):return {tuple(x+y for x,y in zip(m,n)):c*d for n,d in a.items()}
def var(i):return mon([int(j==i) for j in range(NV)])
def powr(a,n):
 r=mon(zero)
 for k in range(n):r=mul(r,a)
 return r

def deriv(a,i):
 r={}
 for m,c in a.items():
  if m[i]:
   n=list(m);n[i]-=1;r[tuple(n)]=c*m[i]
 return r

def monomials(w,d,i=0):
 if i==4:
  if d==0:yield ()
  return
 for n in range(d//w[i]+1):
  for rest in monomials(w,d-w[i]*n,i+1):yield(n,)+rest

def nullspace(cols):
 keys=sorted(set().union(*(c.keys() for c in cols)),key=str);M=[[c.get(k,F(0)) for c in cols] for k in keys];piv=[];row=0
 for j in range(len(cols)):
  p=next((k for k in range(row,len(M)) if M[k][j]),None)
  if p is None:continue
  M[row],M[p]=M[p],M[row];q=M[row][j];M[row]=[x/q for x in M[row]]
  for k in range(len(M)):
   if k!=row and M[k][j]:q=M[k][j];M[k]=[x-q*y for x,y in zip(M[k],M[row])]
  piv.append(j);row+=1
  if row==len(M):break
 for j in range(len(cols)):
  if j in piv:continue
  v=[F(0)]*len(cols);v[j]=1
  for k,p in enumerate(piv):v[p]=-M[k][j]
  yield v

x,y,z,w=map(var,range(4));M=mul;P=powr;A=add
def trunc(a,N):return {m:c for m,c in a.items() if sum(m)<=N}
def quotient_remainder(col, basis):
 """Linear projection modulo an echelon basis, including later pivots."""
 col=col.copy()
 for key in sorted(basis):
  c=col.get(key,F(0))
  if not c:continue
  for k,a in basis[key].items():
   col[k]=col.get(k,F(0))-c*a
   if not col[k]:del col[k]
 return col

def jet(name,I,D=2,quiet=False):
 N=D+2;pairs=list(combinations(range(4),2));df=[[deriv(f,i) for i in range(4)] for f in I[:2]];imgs=[]
 for i,j in pairs:
  k,l=[a for a in range(4) if a not in(i,j)];order=[i,j,k,l];sgn=(-1)**sum(order[a]>order[b] for a in range(4) for b in range(a+1,4));a=add(mul(df[0][k],df[1][l]),mul(df[0][l],df[1][k]),-1);imgs.append({m:sgn*c for m,c in trunc(a,N).items()})
 basis={}
 def red(col,insert=False):
  if not insert:return quotient_remainder(col,basis)
  col=col.copy()
  while col:
   key=min(col)
   if key not in basis:
    if insert:
     c=col[key];basis[key]={k:a/c for k,a in col.items()}
    break
   b=basis[key];c=col[key]
   for k,a in b.items():
    col[k]=col.get(k,0)-c*a
    if not col[k]:del col[k]
  return col
 # I multiples into wedge target
 for f in I:
  order=min(map(sum,f))
  if order>N:continue
  for deg in range(N-order+1):
   for m in monomials((1,1,1,1),deg):red({(0,0,n):c for n,c in trunc(shift(f,m),N).items()},True)
 # nonconstant coefficients + closedness
 for a,(i,j) in enumerate(pairs):
  for deg in range(1,D+1):
   for m in monomials((1,1,1,1),deg):
    col={(0,0,n):c for n,c in trunc(shift(imgs[a],m),N).items()}
    for k in range(4):
     if k in(i,j) or not m[k]:continue
     triple=tuple(sorted((k,i,j)));order=(k,i,j);sgn=(-1)**sum(order[a]>order[b] for a in range(3) for b in range(a+1,3));n=list(m);n[k]-=1;col[(1,tuple(combinations(range(4),3)).index(triple),tuple(n))]=F(sgn*m[k])
    red(col,True)
 cols=[red({(0,0,n):c for n,c in a.items()}) for a in imgs];constants=list(nullspace(cols))
 def bil(a,b):return a[0]*b[5]+b[0]*a[5]-a[1]*b[4]-b[1]*a[4]+a[2]*b[3]+b[2]*a[3]
 symp=any(bil(a,b) for a in constants for b in constants)
 if not quiet:print(name,'D',D,'constants',[[str(c) for c in v] for v in constants],'SYMP',symp,flush=True)
 return symp,constants

if __name__ == '__main__':
    # The old reducer falsely made these two classes independent.
    nuisance={1:{1:F(1)}}
    assert quotient_remainder({0:F(1),1:F(1)},nuisance)=={0:F(1)}
    assert quotient_remainder({0:F(1)},nuisance)=={0:F(1)}
    checks=[]
    def check(name,I,D):
        symp,constants=jet(name,I,D)
        assert not symp, (name,constants)
        checks.append(name)
    # Common matrix C: at D=1 only m=3 versus m>=4 and n=1 versus
    # n>=2 occur. The n=0 family uses the separate weighted proof.
    for m in (3,4):
        for n in (1,2):
            f=A(P(y,2),P(w,m-1))
            check(('C',m,n),[A(M(x,z),M(P(y,n+1),f),-1),A(M(f,w),P(z,2),-1),A(M(x,w),M(P(y,n+1),z),-1)],1)
    # Common matrix B odd: k=2 versus k>=3, n=1 versus n>=2.
    for k in (2,3):
        for n in (1,2):
            f=A(P(y,k),M(y,w))
            check(('B_odd',n,k),[A(M(x,z),M(P(y,n+1),f),-1),A(M(f,w),P(z,2),-1),A(M(x,w),M(P(y,n+1),z),-1)],1)
    # All F_n are excluded with D=2; n>=3 has a fixed truncation.
    for n in (0,1,2,3):
        f=A(P(y,3),P(w,3))
        check(('F',n),[A(M(x,z),M(P(y,n+1),f),-1),A(M(f,w),P(z,2),-1),A(M(x,w),M(P(y,n+1),z),-1)],2)
    # For D=1 the image of I modulo m^4 only distinguishes n=1 from
    # n>=2, and k=2 from k>=3. Thus these four cases cover all n>=1.
    for n in (1,2):
        for k in (2,3):
            f=A(z,P(y,k))
            check(('B_even',n,k),[A(M(x,f),M(P(y,n+2),w),-1),A(M(y,P(w,2)),M(z,f),-1),A(M(x,w),M(P(y,n+1),z),-1)],1)
    # All n=0,k>=2 cases use the uniform weighted proof. The first
    # case is a regression control: the old reducer falsely excluded it.
    k=2;f=A(z,P(y,k))
    symp,_=jet(('B_even',0,k),[A(M(x,f),M(P(y,2),w),-1),A(M(y,P(w,2)),M(z,f),-1),A(M(x,w),M(y,z),-1)],1)
    assert symp
    k=3;f=A(z,P(y,k))
    print('B_even,n=0,k>=3 preliminary jet (further weight argument needed):')
    jet(('B_even',0,k),[A(M(x,f),M(P(y,2),w),-1),A(M(y,P(w,2)),M(z,f),-1),A(M(x,w),M(y,z),-1)],1)
    # At D=2, I modulo m^5 is constant for n>=3.
    for n in (0,1,2,3):
        f=A(P(y,2),z)
        ideal=[A(M(x,f),M(P(y,n+1),P(w,2)),-1),A(P(w,3),M(z,f),-1),A(M(x,w),M(P(y,n+1),z),-1)]
        if n==0:
            symp,_=jet(('D',0,'first-order regression'),ideal,1)
            assert symp
        check(('D',n),ideal,2)
    f=A(y,P(w,2))
    check('E_6,0',[A(M(P(x,2),z),M(f,y),-1),A(M(y,w),P(z,2),-1),A(M(P(x,2),w),M(f,z),-1)],1)
    f=A(P(x,2),P(w,3))
    check('E_0,7',[A(M(f,z),P(y,2),-1),A(M(y,w),P(z,2),-1),A(M(f,w),M(y,z),-1)],1)
    f=A(y,P(x,2))
    check('E_7,0',[A(M(P(w,2),z),M(f,y),-1),A(M(y,w),P(z,2),-1),A(P(w,3),M(f,z),-1)],1)
    # At D=1 the three H ideals modulo m^4 are constant for k>=3.
    for k in (2,3):
        f=A(M(x,w),P(x,k))
        check(('H_3k-1',k),[A(M(f,z),P(y,2),-1),A(M(y,w),P(z,2),-1),A(M(f,w),M(y,z),-1)],1)
        f=A(y,P(x,k))
        check(('H_3k',k),[A(M(M(x,w),z),M(f,y),-1),A(M(y,w),P(z,2),-1),A(M(x,P(w,2)),M(f,z),-1)],1)
        f=A(z,P(x,k))
        check(('H_3k+1',k),[A(M(M(x,w),f),P(y,2),-1),A(M(y,w),M(f,z),-1),A(M(x,P(w,2)),M(y,z),-1)],1)
    # Positive control: the cubic must retain its standard symplectic form.
    Ic=[A(M(x,z),P(y,2),-1),A(M(y,w),P(z,2),-1),A(M(x,w),M(y,z),-1)]
    symp,_=jet('twisted cubic positive control',Ic,1)
    assert symp
    print('Verified',len(checks),'finite obstruction patterns, two first-order regression controls, and the cubic positive control.')
