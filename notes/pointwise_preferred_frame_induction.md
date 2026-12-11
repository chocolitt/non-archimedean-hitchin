# Preserving one pointwise preferred cocycle under correction

September 2, 2026.

The spatial anchor cocycle in
[the current-reference calculation](current_sector_neutralizations_and_packet_defect.md)
comes from comparing independently anchored local reference objects.
A stronger induction datum avoids making those independent choices:
retain one pointwise preferred cocycle on the common graph-wall
complement, with its genuine labels, throughout the induction.

This note proves the algebraic preservation of that datum. It also
explains the treatment of same-endpoint period terms. Two additional
inputs are needed for iteration: a global aligned packet primitive,
and a realization of its chamber gauges that preserves the physical
wall condition to every retained future order. The additive projector
formula alone does not supply the latter; Section 6 gives an explicit
counterexample.

## 1. One common reference, before forgetting complex periods

Let
\[
 \Gamma=\operatorname{Per}_{\lambda}(H_1(Y;\mathbf Z))+\mathbf Z,
 \qquad \Gamma_0=\ker(\operatorname{Re}:\Gamma\longrightarrow\mathbf Z),
 \qquad B_\Gamma=k[\Gamma_0][[t]].
 \tag{1}
\]
The distinguished element \(1\in\Gamma\) gives
\(\Gamma=\Gamma_0\oplus\mathbf Z\). Write
\(T^\gamma=t^{\operatorname{Re}\gamma}
[\gamma-\operatorname{Re}\gamma]\) in the localization of
\(B_\Gamma\). Specialization \([\gamma_0]\mapsto1\) recovers
the original coefficients. The argument below uses finite genuine
coefficient expressions at each retained order, rather than an
uncontrolled infinite sum of labels.

On the unramified locus the graph reference is intrinsically the
direct sum of the sheet lines with their primitive transports.
For a loop \(\ell\) in \(Y\) and a turn \(m\) in the time
circle, its conventional ambient holonomy is
\[
                         T^{\operatorname{Per}_{\lambda}(\ell)-m}.
 \tag{2}
\]
Equivalently, the deck identification in a flat primitive/time
cover is multiplication by its inverse. In that flat frame the
sheet lattice is
\(t^{\lfloor s-\operatorname{Re}h\rfloor+1}B_\Gamma\).
In particular the increasing-circle holonomy is \(t^{-1}\).

On a common chamber let \(B_i(x)\) be the actual preferred map
from this reference to the local Milnor lattice \(F_i\). The
source action line is trivial on each source ball, so the initial
maps are defined by the same finite cohomology operations with
these coefficients. Primitive recuts are kept in (2).
Suppressing reference trivializations, put
\[
                       h_{ij}(x)=B_i(x)B_j(x)^{-1}.
 \tag{3}
\]
With different trivializations, the reference transport is inserted
between the two factors. Then
\[
                         h_{ij}h_{jk}=h_{ik}
 \tag{4}
\]
holds with genuine labels. It is a pointwise chamber cocycle;
it need not extend as a single comparison across its walls.
Ordinary matrices without their reference transports would not
establish the labelled equality (4).

## 2. The current datum

Fix a central band \(0<a<b\le2a\). Suppose the actual lifted
comparisons \(g_{ij}\) are flat modulo \(I_a\), and on the
common graph-wall complement \(U\) satisfy
\[
                         g_{ij}h_{ij}^{-1}-1\in I_a.
 \tag{5}
\]
Here the actual genuine expressions and the neighborhoods on which
their gain bounds hold are retained. The comparisons \(h_{ij}\)
are (3), with the current per-chart frames \(B_i\).

Let \(\mathcal C=I_a/I_b\), with its current coefficient
transport. Assume the actual angular quotient sequence has
descended with those transports:
\[
 0\longrightarrow\mathcal C\xrightarrow{\iota}
 \mathcal E_+\oplus\mathcal E_-
 \xrightarrow{\partial}\mathcal A\longrightarrow0.
 \tag{6}
\]
This is the labelled sequence, or a supplied finite current
coefficient subsystem with its actual refinement maps. It is not
obtained by assigning an imaginary action to an ordinary matrix
after specialization.

Write
\[
 u_{ij}=[g_{ij}h_{ij}^{-1}-1],\qquad
 c_{ijk}=[g_{ij}g_{jk}g_{ik}^{-1}-1].
 \tag{7}
\]
The coefficients are in the target frame. For a zero-cochain
\(\ell\), our convention is
\(\delta\ell_{ij}=\ell_i-\operatorname{Ad}_{h_{ij}}\ell_j\).
Centrality and (4) give
\[
                         \delta u=c\quad\text{on }U.
 \tag{8}
\]
The action of \(g\) or \(h\) on this band is the same, since
their difference has gain \(a\) and \(b\le2a\).

The physical wall condition is needed in addition to (5): in
matched current frames each wall change is a finite word of the
genuine roots aligned on that wall. Internal ramification remains
in the whole Milnor blocks. With a positive inter-block gap
\(\delta\) and \(b-a<\delta\), the exact panel calculation in
[the closed-side extension note](bandwise_closed_side_extension_for_complete_wall_data.md)
shows that a current homogeneous component of \(u\) has no
inhomogeneous jump away from its own angular alignment.
Here \(\delta\) also bounds the gains of every retained prior
positive change between the current frame and its original cap
frame, including prior side gauges. These gains cannot be omitted
just because the corresponding map is not a physical wall factor.
For such a change \(K=1+R\), with \(R\in I_e\),
\(\operatorname{Ad}_K(M)-M\in I_{a+e}\) for \(M\in I_a\).
Thus a sufficiently narrow band still has the original cap
transport even when the current \(B_i\) is no longer the
intrinsic Milnor thimble frame.

Apply that note's extension construction to the actual complete
collar data of (7). It extends the prescribed strict-side values
to actual cochains \(\beta_\pm\) in \(\mathcal E_\pm\).
Their uniqueness on complete strict-side test cones makes them
agree on refinements and overlaps. Equation (8), tested on those
cones, then gives
\[
             \delta\beta=\iota(c),\qquad
             v=\partial\beta\in Z^1(\mathcal A).
 \tag{9}
\]
Unlike independently anchored local reference cochains, these
cochains extend one prescribed pointwise \(h\). There is no
additional spatial anchor choice to compare. This deduction uses
the actual closed-side existence theorem and its collar hypotheses;
uniqueness alone would not supply the extensions.

## 3. Same-endpoint periods are retained

The separated-endpoint extension theorem does not apply to a
central pair with the same point of \(Y\). Its active genuine
action there is a period \(\gamma\in\Gamma\), with positive
integral real part. The chosen angle gives
\(\eta\gamma\ne0\). On a sufficiently small complete source
block, every constituent difference in this homogeneous period
copy has that same strict sign. Accordingly (6) on this copy is
just
\[
 0\longrightarrow\mathcal C\xrightarrow{\sim}\mathcal E_+
 \longrightarrow0
 \quad\text{or}\quad
 0\longrightarrow\mathcal C\xrightarrow{\sim}\mathcal E_-
 \longrightarrow0,
 \qquad\mathcal A=0.
 \tag{10}
\]
This includes the actual diagonal threshold stalks: no replacement
of \(I_a\) by the separated-endpoint fixed-slice formula is made.

The initial preferred maps extend across internal branch changes
by the whole source-centered finite comparison. An admissible
current projector gauge also has no jump at a purely internal
change: all merging source or target values are selected together,
unless an external alignment is present, in which case its complete
external packet is retained. Thus the prescribed current \(h\),
and hence the relevant component of \(u\), is an actual germ in
this no-alignment neighborhood. Define the nonzero side of
\(\beta\) by that germ. No diagonal period coefficient is
discarded. In particular (9) still has to hold for it.

## 4. A packet primitive preserves the common reference

Suppose the actual degree-zero sheaf packet cocycle in (9) has been solved,
after a finite refinement, as
\[
                             \delta\alpha=v.
 \tag{11}
\]
Here \(\alpha\) is a Cech zero-cochain of actual packet
sections in the SAME labelled, or supplied faithful, coefficient
system as (9). Solving only after ordinary augmentation would not
preserve the asserted genuine reference data. Choose local lifts
\(\lambda\in C^0(\mathcal E_+\oplus\mathcal E_-)\) with
\(\partial\lambda=\alpha\). By (6) there is a unique current
one-cochain \(b\) such that
\[
                         \iota(b)=\beta-\delta\lambda.
 \tag{12}
\]
Equations (9) and (12) imply \(\delta b=c\).

Away from alignment the map \(\iota\) is an isomorphism.
Write \(\lambda|_U=\iota(\ell)\). Then (12) is the
stronger identity
\[
                              b=u-\delta\ell\quad\text{on }U.
 \tag{13}
\]
For the local lifts of packet coefficients supplied by
[the wall-realization construction](current_packet_primitive_wall_realization.md),
\(\ell_i=P_i^+M_i\) in the current band. Choose actual chamber
gauges \(G_i\equiv1+\ell_i\pmod{I_b}\). For the calculation
below this congruence is sufficient. Reusing the physical wall
extension theorem at later orders additionally requires whole-block
extensions and exact aligned wall jumps to the target precision.
These properties do not follow from setting
\(G_i=1+\widetilde\ell_i\); see Section 6.
Choose actual lifts \(\widetilde b_{ij}\in I_a\), and put
\[
 g'_{ij}=(1-\widetilde b_{ij})g_{ij},\qquad
 B'_i=G_iB_i,\qquad h'_{ij}=B'_i(B'_j)^{-1}.
 \tag{14}
\]
All equalities in the following calculation are modulo \(I_b\):
\[
 \begin{split}
 g'_{ij}
  &=(1-b_{ij})(1+u_{ij})h_{ij}
    =(1+\delta\ell_{ij})h_{ij},\\
 h'_{ij}
  &=(1+\ell_i)h_{ij}(1+\ell_j)^{-1}
    =(1+\delta\ell_{ij})h_{ij}.
 \end{split}
 \tag{15}
\]
Consequently
\[
             g'_{ij}(h'_{ij})^{-1}-1\in I_b,
 \qquad g'_{ij}g'_{jk}(g'_{ik})^{-1}-1\in I_b.
 \tag{16}
\]
The new preferred cocycle \(h'\) is strictly flat as an actual
pointwise labelled cocycle, not merely modulo \(I_b\): its
matrices telescope exactly in (14). This statement about spatial
triples does not prove the physical wall condition for the updated
frames. The full higher-order terms of the gauges must be checked
separately, or replaced by a realization satisfying that condition.

Different packet representatives contribute the actual side gauges
and higher-gain relation maps of the wall-realization theorem.
Include these in the refined per-chart frames and retained collar
data. They do not require replacing \(h'\) by independently
anchored references. Every map used is full-period and induces
the identity on the normalized microline.

## 5. The remaining global input

The algebraic correction can therefore retain (5), rather than only
curvature flatness. This addresses the lower-order torsor problem
illustrated by the Enriques example: an arbitrary flat lower-order
regauge is not allowed to replace the prescribed pointwise reference.
It does not, by itself, preserve every geometric hypothesis used to
construct the next side cochain.

The result does not prove (11). A finite packet band that descends
over the compact base without an artificial boundary has vanishing
cohomology by the identity-to-zero continuation argument. For the
actual finite defect, constructing the necessary finite continuation
closure, with complete ramified comparisons and all boundary maps,
is still the global step required to invoke that argument. Nor does
(14) by itself supply any missing collar hypotheses for (9).

## 6. Additive current-frame projection is not an exact wall realization

Work over \(\mathbf F_2[[t]]\), and let
\[
 P=1+tE_{12},\qquad M=t^2E_{21},\qquad
 N=P^{-1}MP=t^2E_{21}+t^3I+t^4E_{12}.
 \tag{17}
\]
Consider a regular wall on which the first summand has zero angular
action and changes sign, while the remaining two summands have
strictly positive angular action. Put \(K=t^3I+t^4E_{12}\).
The additive positive projectors produce chamber gauges
\(1+K\) and \(1+N\). But
\[
 \det(1+N)=1,\qquad \det(1+K)=(1+t^3)^2.
 \tag{18}
\]
Their wall ratio therefore has determinant \((1+t^3)^{\pm2}\),
which is not one. It cannot be a product of off-diagonal aligned
root transformations in any frame. This example occurs for the
two graph phases \(S_1=0\),
\(S_2=\frac12-\frac52i+x\), and \(\theta=-\pi/4\).
The old gauge has gain \(1/2\), the new root has gain \(5/2\),
and its wall passes through \(x=0\). Thus the thin-band algebra
can hold while the wall condition fails at a higher order.

A repair at each fixed target precision is multiplicative angular
factorization: factor
\(1+N=U_+U_-\), with positive angular terms first, and use
\(U_+\) in the current graph frame. At a wall a three-bin
factorization can make its change an element of the zero-angle
root group. The complete finite-precision construction, including
whole-block collar extension, is proved in
[the nonlinear factorization note](nonlinear_current_angular_factorization.md).
It supplies the extra wall-realization input to (14)--(16) when
its multiplicative factors are retained to the working precision.
It is not a consequence of the additive calculation (15), and it
does not by itself give the uniform future support bound needed
to reach every target precision.
