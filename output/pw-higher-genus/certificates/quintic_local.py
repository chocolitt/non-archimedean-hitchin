from fractions import Fraction as F
p=5;d=p-1
class E:
 def __init__(self,x=0):
  if isinstance(x,E):self.c=x.c
  elif isinstance(x,(tuple,list)):self.c=tuple(F(a) for a in x)
  else:self.c=(F(x),)+(F(0),)*(d-1)
 def __add__(self,y):
  y=E(y);return E(tuple(a+b for a,b in zip(self.c,y.c)))
 __radd__=__add__
 def __neg__(self):return E(tuple(-a for a in self.c))
 def __sub__(self,y):return self+-E(y)
 def __rsub__(self,y):return E(y)+-self
 def __mul__(self,y):
  y=E(y);v=[F(0)]*(2*d-1)
  for i,a in enumerate(self.c):
   for j,b in enumerate(y.c):v[i+j]+=a*b
  for i in range(len(v)-1,d-1,-1):
   for j in range(d):v[i-d+j]-=v[i]
  return E(tuple(v[:d]))
 __rmul__=__mul__
 def __pow__(self,n):
  if n<0:return self.inv()**(-n)
  z=E(1);a=self
  while n:
   if n%2:z=z*a
   n//=2;a=a*a
  return z
 def inv(self):
  cols=[(self*(z**j)).c for j in range(d)]
  a=[[cols[j][i] for j in range(d)]+[F(i==0)] for i in range(d)]
  for j in range(d):
   k=next(k for k in range(j,d) if a[k][j]);a[j],a[k]=a[k],a[j]
   t=a[j][j];a[j]=[v/t for v in a[j]]
   for i in range(d):
    if i!=j:
     t=a[i][j];a[i]=[u-t*v for u,v in zip(a[i],a[j])]
  return E(tuple(a[i][-1] for i in range(d)))
 def __truediv__(self,y):return self*E(y).inv()
 def __eq__(self,y):return self.c==E(y).c
 def __repr__(self):return str(self.c)
z=E((0,1,0,0));O=E(0);I=E(1)
def plus(x,y):return [a+b for a,b in zip(x,y)]
def neg(x):return [-a for a in x]
def scale(a,x):return [a*b for b in x]
def A(x):return [x[-1]]+x[:-1]
def B(x):return [z**((-i)%p)*a for i,a in enumerate(x)]
def Dinv(x):return [z**((i*(i-1)//2)%p)*a for i,a in enumerate(x)]
qs=[z**((-i*(i+1)//2)%p) for i in range(p)];G=sum(qs,O)
def Q(x):
 out=[O]*p
 for q in qs:out=plus(out,scale(q/G,x));x=A(x)
 return out
def Qinv(x):
 for _ in range(4):x=Q(x)
 return x
f=[O,O,I,O,-I]
x=Qinv(f);y=Qinv(B(f));assert y[0]==O
w=[O]+[y[i]/(z**((-i)%p)-1) for i in range(1,p)]
x=plus(x,neg(plus(A(w),neg(w))))
t=x[2]
assert x[4]==-t and x[3]==O and x[0]==-x[1]
print('Tnu quotient scalar=',t)
print('Talpha quotient scalar=',Dinv(f)[2])
print('scalar roots:',[(k,t==z**k) for k in range(5)])
print('canonical f=',f)
