# Intrinsic value-cut projectors and stable generating-family comparisons

September 1, 2026.

The projector used in the Airy response has an intrinsic relative-
cohomology description. It applies to any admissible finite Milnor
family, commutes with actual holomorphic coordinate changes and
quadratic stabilizations, and has exact refinement identities for
regular cuts. This is local information in a common complex-value
normalization. It does not supply a global choice of relative actions
or a finite global scattering construction.

Write \(k=\mathbf F_2\), \(B=k[[t]]\). The real lattice filtration is
always defined using the original \(\operatorname{Re}S\).

## 1. The admissible pair and the regular separator

Let \(S_x\) be a holomorphic Milnor family with \(m\) phase variables
and finitely many critical points, counted with multiplicity. Choose
a compact Milnor tube

\[
 p_x:M_x\longrightarrow D,\qquad p_x=S_x,
\]

over a small convex value domain \(D\subset\mathbf C\). The tube is
proper, and over regions containing no critical value it is a locally
trivial fibration, including its phase-boundary strata. All critical
values lie strictly inside \(D\). These boundary conditions are part
of the admissible Milnor-model choice; critical-value finiteness alone
would not justify a claim about an arbitrary compact phase domain.

For a real level \(s\), put

\[
 A_x(s)=p_x^{-1}(D\cap\{\operatorname{Re}\zeta\le s\}).
\]

Choose \(s_-\) below all critical heights, and set

\[
 V_x=H^m(M_x,A_x(s_-);k),\qquad
 W_x(s)=H^m(M_x,A_x(s);k)\subset V_x.
 \tag{1}
\]

We use the existing ordinary Milnor model, in which these maps are
inclusions and the relative cohomology is concentrated in degree \(m\).
The argument below also gives the corresponding derived statements.

Fix \(\cos\theta>0\), choosing the representative
\(-\pi/2<\theta<\pi/2\). Put
\(\eta(\zeta)=\operatorname{Im}(e^{-i\theta}\zeta)\).
Let \(\tau\) be a value not equal to \(\eta(c_i(x))\) for any critical
value. Choose \(\epsilon>0\) so the strip

\[
 T=D\cap\{|\eta-\tau|<\epsilon\}
\]

has no critical values. Take \(D\) so that its far-left cap
\(D\cap\{\operatorname{Re}\zeta<s_-\}\) meets every horizontal
\(\theta\)-slice used here. This is possible after shrinking the
critical-value cluster: a thin rectangle in rotated coordinates can
have its whole left edge strictly to the left of the original real
level \(s_-\).

For every \(s\ge s_-\), both
\(T\) and \(T\cap\{\operatorname{Re}\zeta\le s\}\) are nonempty convex
sets. Their inclusion is a homotopy equivalence. Trivialize the proper
fibration over the contractible strip \(T\). It follows that

\[
 R\Gamma\bigl(p_x^{-1}T,\,
             A_x(s)\cap p_x^{-1}T;k\bigr)=0
 \quad(s\ge s_-).
 \tag{2}
\]

The use of the full strip and its intersection with the far-left cap
is essential. A bare half-plane containing no critical values need
not give this relative vanishing without its boundary comparison.

## 2. A canonical splitting at every original real level

Cover \(D\) by the two relatively open sets

\[
 D^- =D\cap\{\eta<\tau+\epsilon\},\qquad
 D^+ =D\cap\{\eta>\tau-\epsilon\}.
\]

Write \(M_x^\pm=p_x^{-1}D^\pm\) and
\(A_x^\pm(s)=A_x(s)\cap M_x^\pm\). Relative Mayer--Vietoris gives
the restriction map

\[
 \rho_s:R\Gamma(M_x,A_x(s);k)
 \longrightarrow
 R\Gamma(M_x^-,A_x^-(s);k)
 \oplus
 R\Gamma(M_x^+,A_x^+(s);k).
 \tag{3}
\]

Its cone is the relative cohomology of the overlap strip, so (2)
says that \(\rho_s\) is an isomorphism. Define on \(V_x\)

\[
 \boxed{\quad
 P_\tau=\rho_{s_-}^{-1}
          \begin{pmatrix}1&0\\0&0\end{pmatrix}
        \rho_{s_-}.
 \quad}
 \tag{4}
\]

This uses no choice of basis and no choice of a splitting of an exact
sequence. The restriction map is already an isomorphism.

The maps (3) commute with all original real sublevel maps. Therefore
\(P_\tau W_x(s)\subset W_x(s)\), and (4) is the projector for an actual
direct-sum decomposition of the finite filtered \(k\)-sheaf. In
particular, the construction does not rotate its real filtration.

Changing the strip width, or moving the separator without crossing a
critical value, gives the same splitting under restriction
identifications. This follows by applying (2) to the intervening
regular strips and using naturality of (3).

As \(x\) varies while the cut avoids the critical values, all the
pair boundaries remain regular. The usual proper isotopy of these
pairs makes (3) a locally constant splitting of the local system
\(V\). Degeneration of critical points inside one of the two regions
does not affect that conclusion.

## 3. Relation with the thimble formula

At a Morse parameter with distinct rotated imaginary parts, use the
straight descending rays
\(c_i-re^{i\theta}\) from the critical values to the far-left cap.
Their real parts decrease because \(\cos\theta>0\).
The associated relative homology thimbles \(D_i^\theta\) form a
basis of \(H_m(M_x,A_x(s_-);k)\).

Each thimble stays in the region containing its critical value,
since its rotated imaginary part is constant. Thus the dual
cohomology basis \(v_i^\theta\) diagonalizes (4):

\[
 P_\tau(v_i^\theta)=
 \begin{cases}
 v_i^\theta,&\eta(c_i)<\tau,\\
 0,&\eta(c_i)>\tau.
 \end{cases}
 \tag{5}
\]

This identifies (4) with the Airy projector previously written
using a thimble matrix. The existence of the projector at a
degenerate parameter follows directly from (3), without defining
individual thimbles there.

For background on relative thimble bases, see
[Seidel, §8, pp. 3316--3317](https://msp.org/agt/2014/14-6/agt-v14-n6-p06-s.pdf#page=12).
The argument (2)--(4), rather than an assertion that arbitrary
thimble bases are canonical, defines the projector.

## 4. Covariance under actual stable germ comparisons

A phase-coordinate isomorphism commuting with \(S_x\) preserves
all pairs in (3), so it commutes with \(P_\tau\). The same is true
of admissible common-domain restriction comparisons that preserve
the complex value map.

For a quadratic stabilization

\[
 S_x^{\mathrm{st}}(z,v)
     =S_x(z)+q(v),\qquad q(v)=\sum_{\ell=1}^d v_\ell^2,
\]

let

\[
 T:V\longrightarrow V^{\mathrm{st}}
\]

be the original-real-sublevel Thom comparison. Its degree shift is
from \(H^m\) to \(H^{m+d}\), as in
[the explicit comparison note, §1](generating_family_legendre_comparisons.md).
Then

\[
 T P_\tau=P_\tau^{\mathrm{st}}T.
 \tag{6}
\]

The real contraction used to construct \(T\) does not preserve
\(\operatorname{Im}S\), so (6) requires an additional argument.
Here is a relative-cycle proof.

First work at a Morse parameter away from internal alignments.
For \(\lambda\) between \(0\) and \(\theta\), let

\[
 N_\lambda=e^{i(\pi+\lambda)/2}\mathbf R^d.
\]

On this plane \(q(v)=-e^{i\lambda}|v|^2\). The negative planes
\(N_\lambda\) stay in the negative cone of the ORIGINAL
\(\operatorname{Re}q\), since \(\cos\lambda>0\).
Truncate \(D_i^\theta\) at the level \(s_-\), and form the relative
cycle

\[
 \Sigma_\lambda(D_i^\theta)=
 \left\{(z,v):
    z\in D_i^\theta,\ v\in N_\lambda,\
    \cos\lambda\,|v|^2
       \le\operatorname{Re}S_x(z)-s_-
 \right\}.
 \tag{7}
\]

The boundary given by equality lies in
\(\{\operatorname{Re}(S_x+q)=s_-\}\); the fiber collapses at the
boundary of \(D_i^\theta\). Thus (7) is an \((m+d)\)-dimensional
relative thimble disk. Choose the quadratic domain large enough
for this compact family of disks; this is compatible with a local
normal form after shrinking the critical-value window.

At \(\lambda=0\), (7) is precisely the negative-disk suspension
dual to the real Thom map. At \(\lambda=\theta\), both terms of
\(S_x+q\) descend on the same ray: if
\(S_x(z)=c_i-e^{i\theta}r\), then

\[
 S_x(z)+q(v)=c_i-e^{i\theta}(r+|v|^2).
\]

Equivalently, with a product metric the descending manifold is the
product of the old descending manifold and \(N_\theta\). Hence
\(\Sigma_\theta(D_i^\theta)\) is the thimble of the stabilized
critical point \((z_i,0)\) for that same value ray.
The family (7) is a homotopy of relative cycles. Therefore the real
Thom comparison carries the dual old thimble basis to the dual
stabilized basis with the same critical labels. Formula (5) proves
(6).

All maps are locally constant off the external cut. In the spectral
setting the étale, hence Morse, locus is dense; equality there
extends to every parameter at which the cut avoids the critical
values. Alternatively the same argument can be applied after a
small morsification inside each value region. The admissible tube
and collar comparisons are retained throughout.

The geometric suspension along the same vanishing paths is also
described in
[Seidel, *Suspending Lefschetz fibrations*, §6, pp. 10--11](https://arxiv.org/pdf/0907.2063#page=10).
Only that topological description is relevant here; no
characteristic restriction from its later Fukaya-category results
is being used.

Coordinate changes, quadratic Thom maps, and their inverses now
give (6) for any actual stable generating-family comparison.
For a common source cluster, these are the distinguished finite
\(k\)-comparisons of the zero-stalk argument. Thus their canonical
bottom map intertwines the value-cut projectors. This assertion is
about actual stable comparisons; it does not infer such
comparisons from an arbitrary matrix matching the real filtration.

A common complex additive constant is handled by translating both
the critical values and the cut. If its real part is an integer,
the periodic lattice comparison also has the corresponding power
of \(t\). The full complex constants in the relative actions must
be matched before comparing the projectors.

## 5. Exact refinement and local packet splitting

Choose finitely many ordered regular cuts
\(\tau_1<\cdots<\tau_q\). They divide the critical values into
horizontal groups. Repeated use of (3) identifies, for every real
level \(s\), the whole pair cohomology with the direct sum of the
pair cohomologies of the intervening regions.

This identification is simply simultaneous restriction to those
regions. Consequently it is independent of the order in which the
cuts were introduced. Coarsening joins the corresponding summands;
refinement splits them. On ordinary cohomology these identities
are literal equalities of maps. For the projectors,

\[
 P_{\tau_i}P_{\tau_j}
     =P_{\min(\tau_i,\tau_j)},\qquad
 P_{\tau_j}-P_{\tau_i}
\]

is the projector onto the group between the two cuts when \(i<j\).
The same identities hold on all \(W(s)\).

These statements persist when source points inside one region
merge, provided its boundary cuts remain regular. When a region
isolates a source cluster, its relative-cohomology model can be
compared with that cluster's Milnor chart using the actual
value-preserving excision/collar or stable comparison. The
compatibility just proved is retained under those maps.

Thus excision supplies exact local packet comparisons whenever the
packets are isolated by common regular cuts and the Milnor-domain
comparisons have been made. It does not prescribe a simultaneous
cut separating arbitrary overlapping source groupings. A critical
value crossing a cut is a wall, and the associated wall change
must be retained.

## 6. Local responses with several external columns

Let \(L_A\subset V_K\) be the periodic lattice of this finite
cluster, whose critical heights \(h_i\) approach a common value
at the center. Add finitely many external rank-one graph models
with frames \(e_a\) and real heights \(h_a^0\). Fix vectors
\(v_a\in V\), integers \(n_a\), and calibrated holomorphic
external action primitives

\[
 b_a=b_a^0-\gamma_a,\qquad
 \operatorname{Re}b_a^0=h_a^0,\quad
 \operatorname{Re}\gamma_a=n_a.
\]

Assume a uniform strictly positive original real-action margin

\[
 n_a+\min_i h_i-h_a^0>\delta>0
\]

throughout the small chart. Choose the angle so that on the
external alignment loci the calibrated actions point along its
positive ray. For example, a positive central action with
\(\cos\theta>0\) permits this after shrinking.
Put \(\tau_a=\operatorname{Im}(e^{-i\theta}b_a)\) and use (4) to
define \(P_a=P_{\tau_a}\) off the corresponding external walls.

Every constant vector of \(V\) has lattice norm at least
\(\min_i h_i\). Consequently each
\(I+t^{n_a}w e_a^*\), \(w\in V\), is a lattice automorphism on the
whole chart, inducing identity on microstalks. On each chamber set

\[
 G=I+\sum_a t^{n_a}P_a v_a e_a^*.
 \tag{8}
\]

All products of two off-diagonal summands vanish because every
\(e_a^*\) annihilates \(V\). The wall transition from one chamber to
another is therefore

\[
 G'G^{-1}
   =I+\sum_a t^{n_a}(P_a'-P_a)v_a e_a^*.
 \tag{9}
\]

At a generic wall for one Morse critical value this is one
thimble root shear, or the identity. At multiple collisions all
products still telescope because they are transitions between
the explicit gauges (8). These are actual lattice-sheaf
comparisons, and their descended sheaf is the background local
model expressed in the chamber framings.

The walls are proper finite images of the real-analytic critical
value equations
\(\operatorname{Im}(e^{-i\theta}(c_i-b_a))=0\).
On a sufficiently small relatively compact chart they admit a
finite subanalytic stratification. Thus this response has finitely
many local pieces. Equations (6) and (9) make it covariant under
the stable common-cluster comparisons, with the incoming vectors
and calibrated actions transported as well.

This treats several inputs into one block in the same orientation.
It does not assert that inputs in opposite directions, or
interactions among several target blocks, form a square-zero
group. Those are different gluing problems. The calculation also
does not establish a global choice of all input data, convergence
of infinitely many global walls, or compatibility of arbitrary
cluster systems without common regular-cut or stable-comparison
data.
