# An Airy block and an external wall with positive action

September 1, 2026.

This note gives an actual local lattice-sheaf construction for a
single incoming wall interacting with a simple branch block.
The essential hypothesis is a strictly positive action at the
central branch point. It makes the total wall operator a sheaf
automorphism throughout a small ball, so a gauge interface may
be moved across the branch. Sections 1--4 allow freely chosen
interfaces. Section 5 constructs an actual finite response on
the angle-alignment loci for this Airy model.

## 1. The positive-margin extension lemma

Let \(U\) be a sufficiently small ball in a complex surface,
with coordinates \((z,w)\), and take the Airy generating family

\[
 S(z,w;u)=g(z,w)+zu-u^3/3.
 \tag{1}
\]

Its branch curve is \(z=0\). The two critical heights are

\[
 h_\pm(z,w)=
 \operatorname{Re}\bigl(g(z,w)\pm 2z^{3/2}/3\bigr),
 \tag{2}
\]

viewed as an unordered pair. Their common value at the central
point is denoted \(h_*\).
The fixed-end relative cohomology is a constant space
\(V=k^2\), with \(k=\mathbf F_2\), and gives the periodic
Airy lattice \(L_A\subset V_K\), where
\(B=k[[t]]\) and \(K=k((t))\).

Add an external graph with a chosen real primitive \(h_0\),
and write its lattice as

\[
 L_0(s)=t^{\lfloor s-h_0\rfloor+1}Be_0,\qquad
 L=L_A\oplus L_0.
 \tag{3}
\]

The graph is assumed to have spectral covector distinct
from the Airy covector at the central branch point.

**Lemma.** Fix \(n\in\mathbf Z\) and suppose

\[
 \delta=n+h_*-h_0(0)>0.
 \tag{4}
\]

After shrinking \(U\), every \(v\in V\) gives an automorphism
of the entire periodic lattice sheaf

\[
 U(v)=I+t^n v e_0^*:L\xrightarrow{\sim}L.
 \tag{5}
\]

It induces the identity on every normalized microstalk.
An actual operator (5) specified on a nonempty open part
of this fixed model has a unique constant \(K\)-linear
extension, and (4) ensures that this extension preserves
the lattice everywhere on the smaller ball.

**Proof.** Shrink so that

\[
 n+\min(h_+,h_-)-h_0\ge\delta/2>0.
 \tag{6}
\]

The two heights in (2) are continuous as an unordered
pair, so (4) permits this uniform estimate, including
along the branch curve.

For every nonzero constant vector \(v\in V\), its Airy
additive norm satisfies

\[
 \min(h_+,h_-)\le\nu_A(v)\le\max(h_+,h_-).
 \tag{7}
\]

This follows directly from the lattice filtration:
below both heights its value is \(V_B\), above both
it is \(tV_B\), and between the heights its value is
\(\ell_B+tV_B\) for the appropriate cohomology line
\(\ell\subset V\). Thus the image of a source vector
\(a e_0\) under the off-diagonal part of (5) has norm
at least

\[
 v_t(a)+n+\min(h_+,h_-)
   \ge \nu_0(ae_0)+\delta/2.
 \tag{8}
\]

It follows that the off-diagonal map preserves every
strict lattice and acts as zero on the active
phase-graded quotients. Since \(e_0^*|_V=0\), its
square is zero, and (5) is invertible. The constant
ambient map restricts to a sheaf map because it
preserves the lattice at every stalk. It commutes
with \(t\), hence with the periodic identification.
The zero action on active quotients gives zero action
on microstalks, so (5) induces identity there.
Finally, a constant map is determined on any nonempty
open set, and localization is injective on lattice
morphisms. \(\square\)

For a fixed orientation, these operators form a
square-zero abelian group:

\[
 (v e_0^*)(v' e_0^*)=0,\qquad
 U(v)U(v')=U(v+v').
 \tag{9}
\]

Condition (4) is precisely the positive real-action
condition for an external-to-block root at the central
point, with the phase-lift calibration used in
[the endpoint lemma](positive_angle_endpoint_nilpotence.md).
No choice of angle is needed to prove the extension.

## 2. Finite factorization in the Airy sector bases

Use the established fixed-end cohomology bases

\[
 \begin{aligned}
 B_0&=(e_1,e_2),&
 B_1&=(e_1,e_1+e_2),\\
 B_2&=(e_2,e_1+e_2),&
 B_3&=(e_2,e_1).
 \end{aligned}
 \tag{10}
\]

They track the two critical-point labels through the
three Airy sectors; \(B_3=B_0P\), where \(P\) exchanges
the labels. These are the bases computed in
[the thimble note](local_thimble_descent_checks.md).

Write \(D_j=\operatorname{diag}(B_j,1)\), with \(e_0\)
last. In the \(j\)-th frame the total operator is

\[
 U_j=D_j^{-1}U(v)D_j
    =I+t^n(B_j^{-1}v)e_0^*.
 \tag{11}
\]

For \(v=ae_1+be_2\), the two coefficients are

| Frame | \(B_j^{-1}v\) |
|---|---|
| \(B_0\) | \((a,b)\) |
| \(B_1\) | \((a+b,b)\) |
| \(B_2\) | \((a+b,a)\) |
| \(B_3\) | \((b,a)\) |

Each \(U_j\) is the product of at most two commuting
elementary shears from \(e_0\) into the two labelled
Airy basis vectors. Every such factor preserves the
lattice throughout its sector by the same uniform
bound (6).

Put \(C_{j+1,j}=D_{j+1}^{-1}D_j\).
The comparison square commutes exactly:

\[
 U_{j+1}C_{j+1,j}=C_{j+1,j}U_j.
 \tag{12}
\]

This follows by substituting (11), with no completion
or infinite product. At the end of a circuit the
label permutation \(P\) identifies \(U_3\) with \(U_0\).
The total operator in the fixed space \(V_K\oplus Ke_0\)
has remained (5) throughout, so this passage introduces
no additional spatial monodromy at the branch.

The table describes decomposition of an already
specified total operator. A microlocal sheet label
alone does not select its lift to a vector in \(V\);
an actual incoming comparison, or a chosen thimble
basis for it, is part of the input.

## 3. Cutting and regluing gives an actual sheaf

Choose a smooth cooriented separating hypersurface
\(H\subset U\), and thickened side opens \(U_-,U_+\)
covering \(U\). Their overlap is a collar of \(H\).
One may take \(H=\{\operatorname{Re}w=0\}\cap U\),
which meets the branch curve in a real curve.

On each side take a copy of \(L\), and glue the plus
copy to the minus copy by \(U(v)\) on the full overlap,
including the circle factor. In concrete terms,
sections of the resulting sheaf \(L_H\) are pairs
of sections satisfying

\[
 s_-=U(v)s_+\quad\text{on }(U_-\cap U_+)\times S^1.
 \tag{13}
\]

This is ordinary sheaf descent. There is an explicit
isomorphism \(\Phi_H:L_H\to L\), given by identity
on the minus copy and by \(U(v)\) on the plus copy.
Equation (13) makes those formulas agree. Consequently
\(L_H\) has finite free \(B\)-stalks and exactly the
same singular support and normalized microstalks as
the Airy-plus-graph model.

The construction retains different chosen frames on
the two sides of the interface. Thus it realizes the
incoming transition as an actual sheaf while showing
that the interface itself produces no extra singular
support, even where it crosses the branch curve.
Combining (12) and (13) gives exact compatibility
with all the Airy sector frames.

There is also a finite splitting move for the interfaces.
If \(v=v_1+v_2\), then \(U(v)=U(v_1)U(v_2)\).
Assign the constant gauges \(I,U(v_1),U(v)\) to three
regions in a small transverse disk. Their interface
transitions are \(U(v_1),U(v_2),U(v)\), with product
identity around the common seam. This constructs a
sheaf where one interface splits into two, with no
new singular support at the seam. All three operators
are automorphisms throughout the ball by §1.
Thus the finite decompositions in the table can also
be realized by actual local interface moves when
their supports are free to be chosen.

If two choices of interface agree with the prescribed
side framings near the boundary, then
\(\Phi_{H_1}^{-1}\Phi_{H_0}\) is an isomorphism relative
to those boundary framings. In particular the interface
may be deformed within the region where (6) holds,
without changing the resulting framed sheaf near the
boundary.

There is a limited extension statement for more general
boundary data. Let \(G=\{U(v):v\in V\}\), a constant
abelian group of automorphisms on \(U\). If the spatial
boundary comparisons already form a \(G\)-valued cocycle
on the full boundary \(S^3\), then they extend into the
ball. Indeed \(H^1(S^3,G)=0\); on a finite good cover
the additive cocycle can be solved by finite vertex
gauges. Those gauges identify the boundary model with
\(L\), and one glues to \(L\) in the interior using that
identification. This statement keeps the given scalar
circle monodromy fixed. It does not apply automatically
to comparisons known only on \(S^3\) minus the branch
link, whose meridian can carry nontrivial monodromy.

## 4. Reverse direction and the remaining geometric task

For a block-to-external operator, use a constant
covector \(\ell\in V^*\) and

\[
 U^\vee(\ell)=I+t^n e_0\ell.
 \tag{14}
\]

The sufficient central inequality is now
\(n+h_0(0)-h_*>0\). Shrinking gives the uniform bound
\(n+h_0-\max(h_+,h_-)>0\).
The same proof applies. Its sector covector is
\(\ell B_j\), and its elementary factors commute
within this fixed orientation. If
\(\ell=(a,b)\), these rows are respectively

\[
 (a,b),\quad(a,a+b),\quad(b,a+b),\quad(b,a).
 \tag{15}
\]

Forward and reverse operators are not asserted to
commute with each other.

This proves a finite coherent local passage for a
specified total incoming operator and a chosen gauge
interface. It can be used whenever an incoming
interface is replaced by a smooth separating extension
inside the uniform-positive-margin chart, with its
prescribed boundary framing retained.

It does not show that arbitrary incoming and outgoing
boundary data fit one constant operator. The factorization
table alone does not locate angle-aligned hypersurfaces;
§5 supplies these for the Airy response using an additional
projector. Identification with counts of lifted trees
and finiteness of global continuations are separate
questions. If only lattice-preserving transition
interfaces are required, §3 already supplies this local move.

The strict margin cannot be dropped. For example,
take \(g=0\), an external primitive
\(h_0=\operatorname{Re}w\), \(n=0\), and \(v=e_1\).
The external covector \(dw\) is distinct from the
central Airy covector, but the central margin is zero.
At \(z>0,w=0\), the Airy norm of \(e_1\) is the
negative lower critical height, whereas the norm of
\(e_0\) is zero. Thus \(e_1e_0^*\) fails to preserve
the strict lattices arbitrarily close to the branch.
Zero-action collisions require another argument.

## 5. A finite Airy response on the actual angle-alignment loci

### Action calibration

Let \(b_0\) be a holomorphic primitive of the external
graph, with \(\operatorname{Re}b_0=h_0\). Fix the complex
constant \(\gamma\) in the incoming relative action,
with \(\operatorname{Re}\gamma=n\in\mathbf Z\), and put

\[
 b=b_0-\gamma,\qquad
 A_\pm=c_\pm-b,\qquad
 c_\pm=g\pm 2z^{3/2}/3.
 \tag{16}
\]

Thus \(\operatorname{Re}A_\pm=n+h_\pm-h_0\), exactly
the gain of the root operators already constructed.
The constant \(\gamma\), including its imaginary part,
belongs in the action functions used to define the
walls. It cannot be added only to the matrix weight
while leaving the alignment equation unchanged.

Suppose at the central branch point
\(A_+(0)=A_-(0)=e^{i\theta}m\), with \(m>0\) and
\(\cos\theta>0\). Shrink so both their original real
parts and their rotated real parts are bounded below
by positive constants. Define the external walls by

\[
 \mathcal H_\pm=
 \{\operatorname{Im}(e^{-i\theta}A_\pm)=0\}.
 \tag{17}
\]

On these loci the actions point along the positive
ray \(e^{i\theta}\mathbf R_{>0}\).

### The specified parallel-ray basis

Away from internal alignments, take the straight paths
\(c_i-re^{i\theta}\) from the two critical values to
a fixed sufficiently negative line
\(\operatorname{Re}\zeta=-R\).
Because \(\cos\theta>0\), their original real parts
strictly decrease. After shrinking the critical-value
cluster, all these paths fit in the chosen Milnor
value disk and end in the same original negative
comparison region. They therefore define relative
homology thimbles for the original pair, and their
dual basis lies in the fixed space \(V\) used above.

For Airy this has an elementary construction: over a
path avoiding the other critical value, the component
of its inverse image through the chosen critical
point is an arc joining two of the three negative
ends. Its relative boundary is the corresponding
pair \(p_i+p_j\). This determines its homology class,
without an orientation choice over \(k\).

The general facts behind this description are that a
specified distinguished path system gives a basis
of relative thimble classes, and that an elementary
path crossing changes only the two involved cycles.
See [Seidel, §8, pp. 3316--3317](https://msp.org/agt/2014/14-6/agt-v14-n6-p06-s.pdf#page=12)
for the relative basis, and
[Ebeling, §3, pp. 13--15](https://arxiv.org/pdf/1905.12435#page=13)
for the two-entry change and braid relations.
Here these facts are used for the specified parallel
paths, not to declare arbitrary thimble bases canonical.

For clarity the following explicit Airy calculation
locates those bases. Set \(\theta=0\) first and track
the critical-point labels \(-,+\). For
\(0<\arg z<2\pi/3\), the vanishing cycles are
\((\delta_{12},\delta_{01})\), so the dual basis is
\(B_0=(e_1,e_2)\).
Indeed, near the positive real axis the left critical
value joins ends \(1,2\); the path from the right
critical value passes above the left critical value
and joins ends \(0,1\).

At \(\arg z=2\pi/3\), the right critical point is
the minus-labelled point. Its vanishing cycle changes
from \(\delta_{12}\) to
\(\delta_{12}+\delta_{01}=\delta_{02}\); the other
cycle is fixed. At \(\arg z=4\pi/3\), the plus cycle
changes from \(\delta_{01}\) to \(\delta_{12}\).
Consequently the dual cohomology bases are

\[
 \begin{array}{c|c}
 0<\arg z<2\pi/3&B_0=(e_1,e_2)\\
 2\pi/3<\arg z<4\pi/3&B_1=(e_1,e_1+e_2)\\
 4\pi/3<\arg z<2\pi&B_2=(e_2,e_1+e_2).
 \end{array}
 \tag{18}
\]

After the full circuit the tracked basis is \(B_3=B_0P\),
with the critical labels exchanged.
For \(-\pi/2<\theta<\pi/2\), the substitutions
\(z=e^{2i\theta/3}z'\), \(u=e^{i\theta/3}u'\)
reduce the calculation to this one. Rotated negative
ends stay in their original negative components.
Thus the interval endpoints in (18) are shifted by
\(2\theta/3\).
These are the **internal angle-alignment sectors**.
They differ from the original equal-real-height
sectors; their basis matrices happen to follow the
same numerical sequence.

### The projector and its jumps

Let

\[
 \epsilon_i(x)=
 \begin{cases}
 1,&\operatorname{Im}(e^{-i\theta}c_i)
       <\operatorname{Im}(e^{-i\theta}b),\\
 0,&\operatorname{Im}(e^{-i\theta}c_i)
       >\operatorname{Im}(e^{-i\theta}b).
 \end{cases}
\]

In an internal Stokes chamber define the endomorphism

\[
 P_b(x)=B_j
          \begin{pmatrix}\epsilon_-&0\\0&\epsilon_+\end{pmatrix}
         B_j^{-1}\in\operatorname{End}_k(V).
 \tag{19}
\]

This is a well-defined locally constant endomorphism
on \(U\setminus(\mathcal H_+\cup\mathcal H_-)\).
To prove this, first observe that the thimble classes
are locally constant until two parallel paths align.
At an internal alignment the two critical values
have the same rotated imaginary part. Unless the
point is also on an external wall, they are both
selected or both unselected. The diagonal matrix
in (19) is then either \(I\) or zero and is unchanged
by the two-entry thimble mutation. Thus the values
on the two sides agree.

At a branch point off the external walls, both
critical values likewise lie strictly on the same
side of the threshold. Hence \(P_b\) is \(I\) or
zero on a neighborhood and extends across the
branch curve there. Label permutation after a
circuit also leaves (19) unchanged.

At a smooth point of one external wall, away from
the internal alignment and the other external wall,
the basis is unchanged and exactly one
\(\epsilon_i\) changes. Therefore

\[
 \Delta P_b=B_j E_{ii}B_j^{-1},
 \qquad
 (\Delta P_b)v
   =(B_j^{-1}v)_i\,B_j e_i.
 \tag{20}
\]

The jump applied to \(v\) is a single thimble root
vector, or zero.

### The resulting sheaf and finiteness

For every chamber of the external wall complement
put

\[
 G_{\mathcal C}=I+t^n P_b|_{\mathcal C}\,v e_0^*.
 \tag{21}
\]

Each chamber value is a constant automorphism on
the **whole** ball by §1. Across neighboring
chambers the transition is

\[
 G_{\mathcal C'}G_{\mathcal C}^{-1}
   =I+t^n(P_{\mathcal C'}-P_{\mathcal C})v e_0^*.
 \tag{22}
\]

Thus transitions are supported only on the actual
external angle-alignment loci (17), and a generic
wall transition is the single elementary shear
in (20). Products around all local loops telescope,
including at simultaneous internal/external
alignments and at the branch curve.
The constant gauges (21) provide explicit descent
to the background lattice \(L\), as in §3. They
therefore define an actual sheaf with no additional
singular support at any wall or joint.

In a region where the threshold lies below both
critical values, \(G_{\mathcal C}=I\). Where it
lies above both, \(G_{\mathcal C}=U(v)\).
The total response between these extremal regions
is exactly the specified incoming operator.

This is a finite local presentation. In Airy the
walls are images under the finite map \(z=u^2\)
of the real-analytic sets

\[
 \operatorname{Im}\!\left(
 e^{-i\theta}(g(u^2,w)+2u^3/3-b(u^2,w))
 \right)=0.
\]

On a relatively compact sufficiently small ball
these images, the branch curve, and the internal
alignment loci admit a finite subanalytic
stratification. Hence there are finitely many
chambers and incidence conditions. The projector
also has only finitely many possible values in
\(\operatorname{End}_{\mathbf F_2}(\mathbf F_2^2)\).
This argument proves local finiteness for these
explicit analytic supports, not for all walls in
an independently generated global scattering diagram.

The projector argument for a larger fixed Milnor
family has the same algebraic form whenever its
specified parallel-ray bases change only within
the internally aligning cluster: that entire
cluster is selected or unselected away from an
external wall. The construction proved explicitly
here is the Airy case. Compatibility of such
projectors between different generating-family
charts, and a global rule supplying all incoming
vectors and their calibrated actions, are not
established by this local calculation.
