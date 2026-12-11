# Angular thickening at a finite action cutoff

September 2, 2026.

The estimates for positive flow trees are stable under a small change
of their complex action directions. This permits a finite angular
thickening of the chosen ray when only the finitely many geometric
path classes at a fixed cutoff are involved. It does not permit an
open sector avoiding the entire complex period group, nor does it
construct the sheaf-theoretic continuation through a branch point.

## 1. A uniform class of cone-admissible velocities

Fix an angle \(\theta\) with \(|\theta|<\pi/2\), and choose
\(\delta_0>0\) such that \(|\theta|+\delta_0<\pi/2\). Write
\[
 C_{\theta,\delta_0}
 =\{z:\operatorname{Re}(e^{-i\theta}z)\ge0,
       |\operatorname{Im}(e^{-i\theta}z)|
       \le\tan\delta_0\operatorname{Re}(e^{-i\theta}z)\}.
 \tag{1}
\]
On an unramified ordered pair let
\(\ell=d(S_i-S_j)\) and
\(a=\|\operatorname{Re}\ell\|\), with the Hermitian convention
of the bounded-energy note. Use the same orientation as that note.
Call a velocity \(V\) admissible for (1) if
\[
 -\ell(V)\in C_{\theta,\delta_0},\qquad
 \operatorname{Re}(-e^{-i\theta}\ell(V))\ge c a^2,
 \qquad \|V\|\le C a                                  \tag{2}
\]
for fixed positive constants \(c,C\). In particular,
\(|\ell(V)|\le C a^2\). A rotated negative gradient with
angle in \([\theta-\delta_0,\theta+\delta_0]\) satisfies
(2) with \(c=\cos\delta_0\), \(C=1\).

Define the mass density and mass by
\[
 dA=\operatorname{Re}(-e^{-i\theta}\ell(V))\,d\tau,
 \qquad A=\sum_e\int_e dA.                              \tag{3}
\]
The original real energy is comparable to this mass:
\[
 \rho_- A\le E\le\rho_+ A,\qquad
 \rho_\pm=\cos\theta\pm|\sin\theta|\tan\delta_0,
 \quad \rho_->0.                                       \tag{4}
\]
Indeed (1) bounds the rotated imaginary part of every increment
by \(\tan\delta_0\) times its rotated real part. The cone is
convex, so the same inequalities hold after adding edge increments
or joining branches.

The velocities can vary along an edge and from edge to edge. All
constants below are uniform for the entire class (2), rather than
for one previously fixed field. In particular, \(c,C\) are fixed
before forming any finite list of histories. To include both the
rotated gradients and the normalized constant fields of §4, one can
fix
\[
 0<c\le\min\{\cos\delta_0,1/4\},\qquad C\ge2
\]
at this point. A later shrinking of a coordinate neighborhood or
of the angular cone does not change this admissibility class.

## 2. The localization estimates survive unchanged in form

On a source chart use the fixed function
\[
 w_{ij}=\operatorname{Re}(e^{-i\theta}(H_i-H_j)).
\]
The previously proved inequality
\(a_{ij}\ge c_1|w_{ij}|^\beta\), \(\beta<1\), still applies:
its angle is the fixed central angle \(\theta\), not the varying
direction of the velocity.

If a branch-leaf tree is contained in this chart, its source lift
lies in one contractible source ball. At the root of every subtree,
the exact real identity is
\[
 -w_{ij}=A_{\rm subtree}.                               \tag{5}
\]
It follows by integrating (3) from a branch leaf and adding at
vertices. Complex alignment with a single ray is not needed for
this real identity. The full complex increment lies in (1).

By (2)--(3), on an edge
\[
 \|V\|d\tau\le {C\over c}\,{dA\over a}.
\]
The ordered-subtree-mass argument of the bounded-energy proof
therefore gives
\[
 \operatorname{diam}(\pi\mathcal T)
   \le C_2 A_{\mathcal T}^{1-\beta}.                    \tag{6}
\]
At a join the subtree mass increases by a positive amount, so the
intervals of integration remain disjoint and ordered. The estimate
does not depend on the number of vertices.

For a one-input bush, the same fixed function \(w\) decreases by
the added mass on the trunk and at attached side trees. Thus its
trunk length in a same-source chart is bounded by
\[
 {C\over c c_1}
 \int_{w_0-B}^{w_0}|s|^{-\beta}ds
 \le C_3 B^{1-\beta}.                                  \tag{7}
\]
The estimate is uniform in the incoming value \(w_0\). For
different source balls use the uniform nonzero covector bound,
giving a bound proportional to \(B\). These are precisely the
two estimates used to prevent a small bush from leaving one chart.

Consequently the first-exit localization argument and the finite
compression argument in
[the bounded-energy note](bounded_energy_scattering_lemma.md)
apply to (2). The bounded-multiple-input extension in
[the pseudogradient note](pseudogradient_refinement_geometry.md)
also uses only these same real inequalities. Its constants acquire
the fixed factor \(C/c\).

In particular, at each mass bound there are finitely many relative
homotopy classes for branch-leaf trees over a fixed finite collection
of root charts. For bushes, prescribe finitely many incoming classes
and bound the number of inputs; then the same assertion holds for
the resulting classes. The finite list can be chosen uniformly for
all velocities satisfying (2) for the initially fixed \(\delta_0\).
These assertions bound classes, not individual trajectories or trees.

## 3. A sector avoiding the relevant finite set of periods

Assume
\[
 \Gamma=\operatorname{Per}_\lambda(H_1(Y;\mathbb Z))+\mathbb Z,
 \qquad \Gamma\cap e^{i\theta}\mathbb R=\{0\}.
 \tag{8}
\]
Fix an original-real cutoff \(E\le M\) and a class of histories
covered by the finiteness statement above. By (4), first form its
finite list at mass bound \(M/\rho_-\), where \(\rho_-\) is computed
using the already fixed larger angle \(\delta_0\).
If a closing operation combines several histories, bound their
number and their total real energy; it is this total bound that
is used here.

Endpoint identifications use fixed source charts and a fixed finite
family of relative classes of closing paths, with a bounded number
of such paths in a closing operation. Include the resulting finitely
many closed classes. Arbitrary additional winding in a closing path
is not allowed by this prescription. Let
\(\mathcal P_M\subset\Gamma\) be their finite set of periods. Choose
\[
 0<\delta_M<\delta_0
 \quad\text{so that}\quad
 (\mathcal P_M\setminus\{0\})\cap
 C_{\theta,\delta_M}=\varnothing.                        \tag{9}
\]
Such a choice exists because of (8) and finiteness. If orientations
of the closing operation vary, include both signs in
\(\mathcal P_M\) before choosing \(\delta_M\).

There is no circular choice here. First obtain the finite list
using the larger uniform cone \(\delta_0\); then shrink the cone
while keeping that list. A proposed closed positive history in
the narrower cone would have a nonzero total period in that cone,
contradicting (9). This last assertion uses positivity of the
complete closed history: all of its nonzero action increments are
in the cone. Auxiliary endpoint reference paths used merely to
write its period do not alter that intrinsic total action.

This argument applies only to the explicitly bounded history class.
It does not allow (9) with the full group \(\Gamma\): a compact
holomorphic spectral variety can have a rank-two period lattice,
whose nonzero directions meet every open angular sector. Nor does
it assign a bounded geometric history to an arbitrary formal matrix
coefficient. Those are separate inputs to a global correction scheme.

## 4. Why a cone helps at an intercluster branch comparison

Suppose two distinct critical clusters have central cotangent
vectors \(\xi_a\ne\xi_b\). The comparison from \(b\) to \(a\)
has action \(Z=\gamma+H_a-H_b\). Put
\(\ell_0=\xi_a-\xi_b\), and now use the increasing-action
orientation: choose a real base velocity \(Q\) with
\(\ell_0(Q)=e^{i\theta}b\), \(b>0\). For example use the
positive rotated gradient of this nonzero linear covector,
extended as a constant coordinate vector field near the center.
For any fixed small \(\delta>0\), continuity of the spectral
covectors gives a common neighborhood on which
\[
 (\xi_{a,\alpha}-\xi_{b,\beta})(Q)
     \in \operatorname{int}C_{\theta,\delta}
 \tag{10}
\]
with a uniform strictly positive rotated real part, for every
pair of endpoints in the two clusters. The velocity \(Q\) is
a single smooth base velocity. Applied to the ordered difference
\(H_b-H_a\), it satisfies (2) with uniform constants after
shrinking, since all the covector norms are bounded away from
zero. More explicitly, take \(Q\) to be the positive rotated
gradient of the frozen covector at the center, and set
\(a_0=\|\operatorname{Re}\ell_0\|\). At the center
\[
 \|Q\|=a_0,\qquad \ell_0(Q)=e^{i\theta}a_0^2.
\]
On a sufficiently small initial neighborhood, one has
\[
 \operatorname{Re}(e^{-i\theta}\ell(Q))\ge a_0^2/2,\qquad
 a^2\le2a_0^2,\qquad \|Q\|\le2a
\]
for all nearby cross-cluster covectors \(\ell\). Thus the opposite
ordered difference satisfies (2) with \(c=1/4,C=2\).
Further shrinking to impose (10) with \(\delta=\delta_M\) retains
these same constants. This verifies that choosing the constant
field after the finite period list does not silently enlarge the
original admissible class. The field does not need to lift as a
smooth vector field on the ramified endpoint cover.

The strict height gap already identifies the supplied local
comparison space with the constant full space
\(\operatorname{Hom}(V_b,V_a)\). Thus (10) is a possible geometric
input for continuing that space through a branch neighborhood.
The required real-gain preservation is proved using the actual
relative-cohomology models in
[the constant-field transport note](intercluster_constant_field_gain_transport.md).
In its notation, constant transport sends a gain-\(d\) map at time
zero to a gain-\(d+(\alpha-\beta)r\) map at time \(r\), for uniform
\(\alpha>\beta\). This includes ramification and all internal
changes of thimble basis. Compatibility of transports from
different neighborhoods and preservation of the full complex
action labels are still separate requirements.

The point of (9)--(10) is that exact preservation of the central
ray is not necessary for the finite geometric estimates or the
exclusion of the relevant closed histories. This opens a way to
use smooth common velocities near ramification without replacing
the original real-action completion by a rotated Novikov ring.
It is not yet a construction of the required global flowout or
a proof that its relative obstruction class vanishes.
