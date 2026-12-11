#!/usr/bin/env python3
"""Integral cup-product certificate on all 81 cells of Fu's cover.
Python standard library only. All arithmetic is exact in Z[zeta_3].
"""
from itertools import product
from pathlib import Path
import json

# a+b*zeta, with zeta^2=-1-zeta.
def add(x,y): return x[0]+y[0],x[1]+y[1]
def neg(x): return -x[0],-x[1]
def sub(x,y): return add(x,neg(y))
def mul(x,y): return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]-x[1]*y[1]
ZERO=(0,0);ONE=(1,0);ZETA=(0,1);ZETA2=(-1,-1)
ROOTS=[ONE,ZETA,ZETA2]
coords=list(product(range(3),repeat=3));index={x:i for i,x in enumerate(coords)}
u=[ONE,neg(ZETA),ZERO]
v=[mul(mul(u[x[0]],u[x[1]]),u[x[2]]) for x in coords]
potentials=[v,[mul(neg(ZETA2),x) for x in v],[ZERO]*27]
def generator_action(k,letter,vector):
 if letter=='a':
  result=[ZERO]*27
  for j,x in enumerate(coords):
   y=list(x);y[k]=(y[k]+1)%3;result[index[tuple(y)]]=vector[j]
  return result
 return [mul(ROOTS[(-x[k])%3],vector[j]) for j,x in enumerate(coords)]
zgen={}
for k in range(3):
 for offset,letter in [(1,'a'),(2,'b')]:
  zgen[2*k+offset]=[sub(a,b) for a,b in zip(generator_action(k,letter,potentials[k]),potentials[k])]

# Vertices are LEFT cosets K*g, represented by g=zeta^c A_1^r1 A_2^r2 A_3^r3.
# A lifted path acts on the right. B_i changes c by r_i.
vertices=list(product(range(3),repeat=4))
def step(vertex,letter):
 c,*r=vertex;k=(abs(letter)-1)//2;sign=1 if letter>0 else -1
 if abs(letter)%2:r[k]=(r[k]+sign)%3
 else:c=(c+sign*r[k])%3
 return (c,*r)
def positive_edge(vertex,letter):
 c,*r=vertex
 return mul(ROOTS[c],zgen[letter][index[tuple((-x)%3 for x in r)]])
def edge(vertex,letter):
 if letter>0:return positive_edge(vertex,letter)
 return neg(positive_edge(step(vertex,letter),-letter))
def inverse(word):return [-letter for letter in reversed(word)]
def integrate(word,start=(0,0,0,0)):
 value=ZERO;vertex=start
 for letter in word:
  value=add(value,edge(vertex,letter));vertex=step(vertex,letter)
 return vertex,value

relator=sum(([2*k+1,2*k+2,-2*k-1,-2*k-2] for k in range(3)),[])
twice_st=0;twice_beta=0
for start in vertices:
 vertex=start;partial=ZERO
 for letter in relator:
  increment=edge(vertex,letter)
  # Integral of s wedge t on a polygon, triangulated from its first vertex.
  twice_st += partial[0]*increment[1]-partial[1]*increment[0]
  beta_partial=2*partial[0]-partial[1]
  beta_prime_partial=-partial[0]-partial[1]
  beta_increment=2*increment[0]-increment[1]
  beta_prime_increment=-increment[0]-increment[1]
  twice_beta += beta_partial*beta_prime_increment-beta_prime_partial*beta_increment
  partial=add(partial,increment);vertex=step(vertex,letter)
 assert vertex==start and partial==ZERO, 'Cell does not close or cochain is not closed'
assert twice_st%2==0 and twice_beta%2==0
cup_st=twice_st//2;cup_beta=twice_beta//2
h0=[1,3,-1,-3];central=[1,2,-1,-2]
endpoint,period0=integrate(h0)
endpoint1,period1=integrate(central+h0+inverse(central))
assert endpoint==endpoint1==(0,0,0,0)
assert period0==ZETA and period1==ZETA2
lattice_det=period0[0]*period1[1]-period0[1]*period1[0]
assert abs(lattice_det)==1
assert cup_st==-24 and cup_beta==72
assert cup_beta==-3*cup_st
result={
 'vertices':81,'positive_edges':486,'faces':81,'genus':163,
 'period_h0':period0,'period_c_h0_c_inverse':period1,
 'period_lattice_determinant':lattice_det,
 'cup_s_t':cup_st,'cup_beta_beta_prime':cup_beta,
 'index_of_trace_basis_in_saturated_basis':3,
 'optimal_elliptic_map_degree':abs(cup_st),
 'pencil_degree_on_central_quotient':abs(cup_st),
 'degree_of_each_third_fiber_divisor':abs(cup_st)//3,
}
print(json.dumps(result,indent=2))
Path(__file__).with_name('cellular_degree_result.json').write_text(json.dumps(result,indent=2)+'\n')
