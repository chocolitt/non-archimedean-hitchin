# A first-order quantization obstruction for the twisted-cubic half-canonical module

## Scope

This note proves a local obstruction that is stronger than the numerical
calculation `d_0(M_2)=1/3`: the reflexive half-canonical module `M_2` on
the twisted-cubic cone is not the classical specialization of an
integrable first-order module over the untwisted Rees algebra of
differential operators on the smooth base.

It does not assert that no ambient constructible or Laurent WKB object
can have the corresponding generic microlocal data. Such an object
would still need a compatible lattice with this particular reflexive
specialization. Nor does it construct or exclude an actual global
arithmetic representation with the spectral germ in question.

## 1. An elementary obstruction at a scalar Higgs value

Let `(E,theta)` be a holomorphic Higgs bundle near a point `a` of a smooth
complex surface, and write in local coordinates and a frame

\[
\theta=P(x,y)\,dx+Q(x,y)\,dy,\qquad [P,Q]=0.
\]

Suppose both `P(a)` and `Q(a)` are scalar matrices. If there is a
first-order integrable lambda-connection with parameter
`epsilon`, where `epsilon^2=0`, reducing to this Higgs bundle, then

\[
\boxed{(\partial_xQ-\partial_yP)(a)=0.}
\tag{1}
\]

Indeed, a vector-bundle deformation is locally free and can be framed
so that its reduction is the chosen frame of `E`. Every such connection
then has the form

\[
\nabla_x=P+\epsilon(\partial_x+A),\qquad
\nabla_y=Q+\epsilon(\partial_y+B)
\]

for holomorphic matrix functions `A,B`. Its curvature is

\[
[\nabla_x,\nabla_y]
=\epsilon\bigl(\partial_xQ-\partial_yP+[P,B]+[A,Q]\bigr).
\tag{2}
\]

At `a` the last two terms vanish because `P(a),Q(a)` are scalar,
which proves (1). The condition is independent of the chosen
holomorphic frame: the extra terms differentiating a change of frame
are commutators with the scalar Higgs value and vanish at `a`.

The same argument applies to a flat first-order Rees module whose
classical spectral sheaf has locally free pushforward: its operator
action is exactly such an integrable lambda-connection. This is an
integrability obstruction, separate from the Chern-class argument in
[the first-order criterion](first_order_holomorphic_quantization_criterion.md).

## 2. The finite spectral projection and its half-canonical module

Let

\[
R=\mathbf C[u,v]^{\mu_3},\qquad
Y=\operatorname{Spec}R\subset\mathbf C^4,
\]

with the scalar action of `mu_3` and coordinates

\[
(z_0,z_1,z_2,z_3)=(u^3,u^2v,uv^2,v^3).
\]

Use the cotangent coordinates

\[
x=z_0+z_3=u^3+v^3,\qquad y=z_1+2z_2=u^2v+2uv^2,
\qquad p=z_3=v^3,\qquad q=-3z_2=-3uv^2.
\]

Then `dx wedge dp + dy wedge dq` equals
`dz_0 wedge dz_3 - 3 dz_1 wedge dz_2`, and `Y` is Lagrangian.
The projection to `(x,y)` is finite of degree three.

Put

\[
M_2=\bigoplus_{n\geq0}\mathbf C[u,v]_{3n+2}.
\]

This is the rank-one reflexive module satisfying
`M_2^[2] = omega_Y`; the smooth base has trivial canonical bundle.
Over `S=mathbf C[x,y]`, its pushforward is free on

\[
e_0=u^2,\qquad e_1=uv,\qquad e_2=v^2.
\tag{3}
\]

One can verify generation without appealing to a freeness theorem.
The multiplication matrices below show that the `S`-span of these three
elements is stable under `p,q`, hence under all four cubic generators
of `R`. Since the three elements generate `M_2` over `R`, they generate
it over `S`. The generic degree of `Y` over the base is three and `M_2`
has rank one over `R`, so this surjection from `S^3` has zero kernel.

## 3. Multiplication matrices and the nonzero curvature obstruction

Use column vectors in the basis (3). Multiplication by `p` and `q`
is given by

\[
P=\frac17
\begin{pmatrix}
-2y&y&-4y\\
2x+4y&-x-2y&4x+y\\
-y&4y&7x-2y
\end{pmatrix},
\qquad
Q=\frac17
\begin{pmatrix}
-12y&6y&-3y\\
12x+3y&-6x-12y&3x+6y\\
-6y&3y&-12y
\end{pmatrix}.
\tag{4}
\]

Each column is checked simply by substituting
`x=u^3+v^3`, `y=u^2v+2uv^2`, and expanding. Since these are multiplication
operators, `[P,Q]=0`; this also follows directly from (4).

At the origin, `P(0)=Q(0)=0`, but

\[
\boxed{
\partial_xQ-\partial_yP
=\frac17
\begin{pmatrix}
2&-1&4\\
8&-4&2\\
1&-4&2
\end{pmatrix}\neq0.}
\tag{5}
\]

By (1), the Higgs bundle `pi_*M_2` admits no integrable first-order
lambda-connection near the origin. Equivalently:

**Proposition.** There is no module, flat over
`C[epsilon]/(epsilon^2)` and finite over the base, over the untwisted
first-order Rees algebra whose classical spectral module is `M_2`.

In particular there is no all-orders holomorphic Rees quantization
with this reflexive classical specialization. The same matrix
obstruction works over any coefficient field in which `7` is
invertible; no sufficiently-large-characteristic argument removes it
at the level of this explicit integrable first-order lifting problem.

## 4. What this establishes about the local index question

The existing resolution calculation gives

\[
d_0(M_0)=d_0(M_1)=0,\qquad d_0(M_2)=\tfrac13.
\]

The new proposition excludes exactly the nonzero-defect type from the
strong hypothesis of a compatible reflexive Rees specialization.
Consequently, for this particular normal surface singularity, any
rank-one reflexive spectral module admitting such a quantization has
`d_0=0`, since the three `M_j` exhaust the local divisor class group.

This is a direct calculation, not an application of a relative
trace-density theorem. It supplies neither a general proof of
pointwise defect vanishing for arbitrary normal Lagrangian surface
singularities nor a way of constructing the required lattice from an
ambient sheaf or from arithmetic microlocal data.

The distinction matters because ordinary index identities live in
homology of the whole support. For the alternative microdifferential
description, regular holonomic modules have canonical lattices, but
their multiplicity-one symbols are only asserted to be torsion-free
rank one, not reflexive: see
[Neto--Silva, Theorems 2.3 and 2.7](https://msp.org/pjm/2002/207-2/pjm-v207-n2-p11-p.pdf).
Replacing such a symbol by its reflexive hull and retaining its
quantization requires justification. Formula (5) gives a concrete
necessary check on that proposed replacement.

## Verification

The entries in (4) were obtained by exact rational elimination in
degree five, using the six monomials `u^(5-i)v^i` and the six products
`x e_0,x e_1,x e_2,y e_0,y e_1,y e_2`. The resulting change-of-basis
matrix has determinant `-7`. All multiplication identities, the
matrix commutator, and (5) can be verified by rational arithmetic.
