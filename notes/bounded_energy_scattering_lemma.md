# Small-energy localization and bounded homotopy classes of flow trees

September 1, 2026.

The results below concern finite positive gradient trees with the usual
\(ij,jk\to ik\) joining rule. They give quantitative localization,
including near arbitrary ramification, and a bound on the number of
pieces after local trees have been compressed. They do not count the
individual trees representing one homotopy class or construct their
cohomological scattering operators.

Let \(X\) be a smooth projective complex variety, and let
\(Y\subset T^*X\) be smooth, embedded, and finite over \(X\).
Write \(\lambda_Y\) for its closed holomorphic Liouville form.
Fix a Hermitian metric on \(X\), and fix
\(-\pi/2<\theta<\pi/2\). No genericity of \(\theta\) is needed
for the localization statements.

## 1. Trees, their lifts, and the energy convention

On an unramified sheet chart write \(dS_i=\xi_i\). Put

\[
u_{ij}=\operatorname{Re}(S_i-S_j),\qquad
v_{ij}=\operatorname{Im}(S_i-S_j),\qquad
a_{ij}=\|\nabla u_{ij}\|.
\]

An oriented \(ij\)-edge follows

\[
Z_{ij}=-\nabla\operatorname{Re}
                 (e^{-i\theta}(S_i-S_j)).
\]

Hermitian orthogonality gives

\[
\nabla v_{ij}=J\nabla u_{ij},\quad
\|Z_{ij}\|=a_{ij},\quad
d(S_i-S_j)(Z_{ij})=-e^{i\theta}a_{ij}^2.
\tag{1}
\]

The **mass** of an edge and its original-real energy are

\[
A_e=\int_e a_{ij}^2\,d\tau,
\qquad E_e=-\int_e du_{ij}=\cos\theta\,A_e.
\tag{2}
\]

We sum these quantities over the edges of a tree. Thus a bound on mass
is equivalent to a bound on the original-real energy, with the fixed
factor \(\cos\theta\).

A rooted tree has branch leaves, where its two sheet lifts meet, and
binary internal vertices: incoming pairs \((i,j)\), \((j,k)\) join
to outgoing pair \((i,k)\). Edges are directed toward the root.
Zero-length edges can be included by continuity.

The sheet lifts of such a tree concatenate to a continuous path in
\(Y\) between its two root lifts. This follows by induction: a branch
leaf joins the two lifts, and a binary vertex concatenates the paths
from \(i\) to \(j\) and from \(j\) to \(k\). The image of this
path contains both lifts of every edge. We call it the **soliton path**.

A **one-input bush** is the same kind of tree with one distinguished
incoming boundary edge in place of one branch leaf. Its added mass is
the sum of the masses of its own edges; it excludes whatever tree may
later be attached at that incoming edge. There is a unique trunk from
this input to the root. All side trees attached to the trunk have only
branch leaves. Its sheet lift has at most two connected components,
and each meets one of the two incoming lifts.

## 2. Uniform local gradient inequalities

There is a finite base cover \(\{U_\ell\}\) with the following data.
For each \(U_\ell\), its inverse image lies in a disjoint union of
simply connected source balls \(V_{\ell,a}\subset Y\). Each ball
has a holomorphic primitive \(H_{\ell,a}\) of \(\lambda_Y\).
For two lifts in the same source ball define

\[
h_{12}=H_{\ell,a}(y_1)-H_{\ell,a}(y_2),\qquad
w_{12}=\operatorname{Re}(e^{-i\theta}h_{12}).
\]

After shrinking the base cover there are uniform constants
\(c>0\), \(c_0>0\), and \(0<\beta<1\) such that

\[
a_{12}\ge c|w_{12}|^\beta
\quad\text{for pairs in one source ball},
\tag{3}
\]

and

\[
a_{12}\ge c_0
\quad\text{for pairs in different source balls over the same chart}.
\tag{4}
\]

Here and below the source-ball labels can permute on an unramified
sheet chart; the functions on the actual fiber product are unambiguous.
At a ramified pair, interpret \(a_{12}\) as the norm of the real
cotangent vector \(\operatorname{Re}(\xi_1-\xi_2)\). This extends
its definition from the unramified locus and makes (3)--(5) meaningful
there as well.

**Proof.** At a base point \(x_0\), choose disjoint small source balls
around its finitely many inverse images. Properness allows the base to
be shrunk so that its full inverse image lies in those balls.
Consider a proper resolution of the reduced fiber product
\(P=(Y\times_XY)_{\mathrm{red}}\). On the resolution, the pullback
of \(h_{12}\) is holomorphic, and

\[
dh_{12}=(\xi_1-\xi_2)\,d\pi.
\tag{5}
\]

Over a diagonal point \((y_a,y_a)\), both \(h_{12}\) and its
differential vanish. Apply the real analytic Łojasiewicz gradient
inequality to \(w_{12}\) near the compact exceptional fiber. A finite
cover of that fiber gives one exponent \(\beta<1\). The differential
of the projection from the resolution to \(X\) is bounded on the
relevant compact set, so (5) gives

\[
\|\nabla w_{12}\|\le C a_{12}.
\]

This proves (3) after shrinking the base. Properness of the resolution
ensures that this shrinking captures all pairs in the chosen source
ball, not just a selected lift to the resolution. The analytic gradient
inequality used here is stated, for example, in
[Feehan, Theorem 1](https://arxiv.org/pdf/1708.09775).

For different central source points, their cotangent vectors are
distinct because \(Y\subset T^*X\) is embedded. Shrinking once more
gives (4). Finally take a finite cover of compact \(X\), the largest
of its finitely many Łojasiewicz exponents, and the smallest relevant
constants. In choosing the largest exponent, shrink so that
\(|w_{12}|\le1\) for same-source pairs. \(\square\)

The source balls may be chosen sufficiently small and geodesically
convex for one fixed metric on \(Y\). Their nonempty finite
intersections are then contractible. We retain this good-cover
property when discussing homotopy classes below.

There is an intrinsic version of the local difference function:
\(\operatorname{pr}_1^*\lambda_Y-\operatorname{pr}_2^*\lambda_Y\)
has a holomorphic primitive \(h\), vanishing on the diagonal, on a
sufficiently small neighborhood of \(\Delta_Y\subset Y\times Y\).
Indeed, a tubular neighborhood retracts onto the diagonal, where this
closed form restricts to zero, so all of its periods vanish. Near the
triple diagonal it satisfies \(h_{12}+h_{23}=h_{13}\). This is also
a way to obtain (3) uniformly.

## 3. A tree already in one chart has a diameter estimate

Suppose a tree with only branch leaves lies in \(U_\ell\). Its
soliton path is connected, so its whole lift lies in one source ball.
The primitive there gives, at the root of every subtree,

\[
-e^{-i\theta}h_{ij}=A_{\mathrm{subtree}}\ge0.
\tag{6}
\]

To verify (6), start with zero at a branch leaf. Along an edge it
increases by \(a_{ij}^2d\tau\), by (1). At a join,
\(h_{ij}+h_{jk}=h_{ik}\), so the two incoming masses add.

Along a fixed leaf-to-root path let \(A\) denote the mass of the
whole incoming subtree, not merely the mass of that path. It increases
continuously on edges and jumps upward when the other incoming
subtree is attached. Equation (3) therefore implies

\[
\begin{aligned}
\operatorname{length}(\text{leaf-to-root path})
 &=\sum_e\int_e a_{ij}\,d\tau\\
 &\le c^{-1}\sum_e\int_{A(e^-)}^{A(e^+)}s^{-\beta}\,ds\\
 &\le \frac{A_{\mathrm{tree}}^{1-\beta}}{c(1-\beta)}.
\end{aligned}
\tag{7}
\]

The intervals in the middle line are disjoint and ordered. Positive
jumps skip intervals rather than adding them twice. In particular,
with \(\alpha=1-\beta>0\),

\[
\operatorname{diam}(\pi\mathrm{tree})\le C A_{\mathrm{tree}}^\alpha.
\tag{8}
\]

Neither (7) nor (8) depends on the number of vertices.

## 4. Uniform localization of small trees

**Proposition.** There are \(\varepsilon>0\) and \(C>0\) such that
every finite positive tree of mass \(A<\varepsilon\) lies in one
\(U_\ell\) and satisfies (8).

**Proof.** Choose \(\delta>0\) so that every ball of radius
\(4\delta\) is contained in some \(U_\ell\). Suppose a tree has
diameter at least \(\delta\). Grow its rooted subtrees from the branch
leaves and take a first subtree whose diameter reaches
\(\delta\). If this first happens while an outgoing edge grows,
continuity gives diameter exactly \(\delta\). If it first happens
at a binary join, both children have diameter less than \(\delta\)
and have their roots at the joining point. Their union lies in the
\(\delta\)-ball about that point and has diameter at most
\(2\delta\). Thus in both cases this first subtree lies in a single
base chart.

Apply (8) to it. Its mass is at most the total mass, so
\(\delta\le C A^\alpha\), a contradiction once
\(C\varepsilon^\alpha<\delta\). The full tree therefore has diameter
less than \(\delta\), lies in one chart, and the local estimate (8)
applies again to give the stated quantitative bound. \(\square\)

The choice of a first subtree is legitimate for a finite tree: one
first moves down to a child already having large diameter, if any;
otherwise the first crossing occurs on its outgoing edge or at the
next join. This uses no bound on the original number of vertices.

## 5. Localization with one input and small added mass

**Proposition.** After reducing \(\varepsilon\), every one-input
bush with added mass \(B<\varepsilon\) lies in one base chart and
satisfies

\[
\operatorname{diam}(\pi\mathrm{bush})\le C B^\alpha.
\tag{9}
\]

This bound is independent of the mass, winding, or phase of a tree
that might be attached at its incoming leg.

**Proof.** Every side tree has mass at most \(B\). The preceding
proposition confines it to diameter at most \(C B^\alpha\).
Reduce \(\varepsilon\) so this is smaller than \(\delta\), with
\(\delta\) as in §4.

Let \(x_0\) be the incoming base point. If the trunk first reaches
distance \(\delta\) from \(x_0\), its preceding segment and all side
trees attached to that segment lie in the \(2\delta\)-ball about
\(x_0\), hence in one \(U_\ell\). Its lift has at most two
components meeting the two incoming lifts.

If these incoming lifts belong to the same source ball, the full
prefix lift belongs to that ball. On the trunk set
\(w=\operatorname{Re}(e^{-i\theta}h_{ij})\). It decreases by
\(a_{ij}^2d\tau\) along edges. At an attachment it decreases by
the mass of the attached side tree, by (6). If \(w_0\) is its
starting value, (3) yields

\[
\begin{aligned}
\operatorname{length}(\text{trunk prefix})
&\le c^{-1}\int_{w_0-B}^{w_0}|s|^{-\beta}\,ds\\
&\le \frac{2^\beta}{c(1-\beta)}B^{1-\beta}.
\end{aligned}
\tag{10}
\]

The last bound is uniform in \(w_0\): an interval of fixed length
has the largest integral when centered at zero. It is crucial here
to integrate over an interval, rather than assume that the incoming
mass is zero.

If the incoming lifts lie in different source balls, the two trunk
lifts stay in those respective balls. A side tree cannot move a lift
between them, since its lifted path is connected. Equation (4) then
gives

\[
\operatorname{length}(\text{trunk prefix})\le B/c_0.
\tag{11}
\]

For sufficiently small \(B\), both estimates contradict the first
exit at distance \(\delta\). Thus the whole trunk stays in that
ball, all attached side trees lie in the \(2\delta\)-ball, and the
same chart estimates apply to the entire bush. Combining (10) or
(11) with the side-tree estimate proves (9). \(\square\)

## 6. Compression gives finitely many homotopy classes at bounded mass

**Combinatorial lemma.** Fix \(\varepsilon\) as above. A finite
positive tree of mass \(A\) can be cut into
\(O(1+A/\varepsilon)\) pieces, each of which is either a zero-input
tree or a one-input bush of added mass less than \(\varepsilon\),
together with \(O(1+A/\varepsilon)\) binary joining points.

**Proof.** Work from the leaves toward the root, retaining an active
remainder of mass less than \(\varepsilon/2\) with at most one
already-cut input. When its mass reaches \(\varepsilon/2\), freeze
it as a piece and start a new remainder with its output as an input.
Edges can be cut at the required mass. At a join, two remainders have
combined mass less than \(\varepsilon\). If they have at most one
input between them, merge them and freeze if the threshold is reached.
If both have an input, freeze the two remainders and retain the joining
point separately; its output starts a new one-input remainder.

Each threshold piece has mass at least \(\varepsilon/2\), so there
are at most \(2A/\varepsilon\) of them. A separate binary join
reduces by one the number of independent already-cut inputs. Such
inputs are first created by threshold pieces with no previous input;
thus the number of separate joins is bounded by the number of
threshold pieces. At most two additional light remainders are frozen
per separate join, and one at the final root. These bounds prove the
claim; for example a bound \(8A/\varepsilon+3\) suffices when
pieces and joining points are counted together. \(\square\)

Every small piece lies in a single base chart by §§4--5. A zero-input
piece contributes a path inside one contractible source ball. A
one-input piece contributes at most two path segments, each inside
one such ball: deleting the distinguished input path from a soliton
path leaves a prefix and a suffix. Replacing them by any paths with the same endpoints
inside their source balls changes the soliton path only by homotopy.

There are finitely many source balls, and their intersections are
contractible. Consequently a path with fixed endpoints, expressible
using at most \(N\) such source-ball segments, has only finitely many
possible relative homotopy classes. The compressed tree has
\(N=O(1+A/\varepsilon)\). We obtain:

**Corollary.** For fixed root lifts \(y_i,y_j\) and a fixed mass
bound, only finitely many relative homotopy classes of soliton paths
can be represented by finite positive trees.

The construction is uniform over root charts: after choosing local
endpoint reference paths, only finitely many constant complex-period
terms occur in their charge functions at bounded mass. If the real
Liouville periods are integral, the original-real charge at a root
belongs, with the convention (1), to

\[
\mathbf Z+f_j(x)-f_i(x).
\]

The homotopy-class bound is stronger than this last observation. The
integer constraint alone would not control complex period constants
or the number of paths with the same charge.

## 7. The precise remaining distinction

These results exclude bounded-mass recurrence that carries arbitrarily
complicated global winding. They also show that any unbounded
combinatorics at bounded mass is compressed into finitely many local
zero-/one-input problems. In particular, a possible sequence of
increasingly small attachments does not by itself create infinitely
many global relative homotopy classes.

They do not prove that there are finitely many individual trees in
one class. A construction by counting such trees would still need
compactness, multiplicities, and compatibility at degenerate joints.
A construction replacing all the small pieces by Milnor cohomological
response maps would need to prove that those response maps are
functorial under further subdivision and joining.

For comparison, the Riemann-surface argument in
[Casals–Nho, Propositions 3.17--3.18](https://www.math.ucdavis.edu/~casals/CasalsNhoArXiv.pdf)
uses a local bound on interaction chains near a branch point as well
as an energy toll for traveling between nested neighborhoods. Their
local bound uses a Legendrian link and flow-tree transversality. The
localization and compression arguments above provide a different
bounded-homotopy-class statement in arbitrary complex dimension;
they do not import that transversality or count theorem.

## 8. Finite subanalytic carriers, and the remaining constructibility theorem

There is a useful consequence for the geometry of possible walls.
Fix a mass bound \(A_0\). Work over a relatively compact subchart
of one of the primitive charts \(U_\ell\), and consider pairs of
root lifts in source balls \(V_{\ell,a},V_{\ell,b}\). The compressed
path words in §6 form a finite set. Fixing reference points and
reference paths for each such word gives finitely many constants
\(c_\gamma\in\mathbf C\) such that the negative action of a
soliton path is

\[
 q_\gamma(y_1,y_2)
   =H_{\ell,a}(y_1)-H_{\ell,b}(y_2)+c_\gamma.
 \tag{12}
\]

This is a holomorphic function on the corresponding part of the
finite analytic fiber product \(Y\times_XY\). The constant depends
on the relative path class, not on the endpoints as they vary within
the chosen source balls. To see this directly, join each endpoint to
its fixed reference point inside its source ball. Integration on
these endpoint paths is the difference of primitive values; the
integral on the remaining fixed path supplies \(c_\gamma\).

For an actual positive tree of mass \(A\le A_0\), (1) implies

\[
 \operatorname{Im}(e^{-i\theta}q_\gamma)=0,
 \qquad
 0<-\operatorname{Re}(e^{-i\theta}q_\gamma)=A\le A_0.
 \tag{13}
\]

The sign is because our soliton path is oriented from the first root
lift to the second: its integral is \(-q_\gamma=e^{i\theta}A\).

The sets cut out by (13) are semianalytic on the local fiber product.
Their images under its finite proper map to the base are subanalytic.
Use nested relatively compact analytic base charts, so that these
images are projections of relatively compact semianalytic sets in
fixed analytic coordinate neighborhoods; this is the defining local
description of a subanalytic set, as in
[Bierstone--Milman, §3](https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf).
There are only finitely
many of them at the mass bound \(A_0\). Thus their union admits a
finite subanalytic Whitney stratification on compact base charts,
compatible also with the discriminant.

At an unramified point with distinct root lifts, each locus before
projection is a smooth real hypersurface: its differential is
\(\operatorname{Im}(e^{-i\theta}(\xi_1-\xi_2))\), which is
nonzero because \(Y\) is embedded. We call these finite loci
**candidate wall carriers**. They contain every root of the finite
positive trees under consideration. They need not equal the supports
of the actual wall factors. Diagonal root pairs are omitted from
this hypersurface statement; under the period-avoiding angle condition
they cannot carry a positive tree in the first place.

This proves finite subanalytic *carriers*, rather than finite actual
wall pieces with assigned coefficients. An arbitrary subset of a
carrier need not be subanalytic, and knowledge of the action function
does not specify a coefficient in \(k\) or \(k[[t]]\). Even with
an analytic metric, a gradient-flow reachability condition requires
a separate argument before it can be treated as subanalytic.

To pass from local Milnor responses to a constructible wall system,
the remaining local-to-global statement must provide the following:

1. A response attached to a small zero- or one-input piece, expressed
   as a morphism between the actual Milnor cohomology groups, depends
   constructibly on its endpoint and phase data.
2. These responses compose with the binary joining operations, and
   their composites are unchanged when cuts or primitive charts are
   changed. Comparing two compressions may produce a local piece
   with several exposed inputs, so the statement must include the
   corresponding multiple-input compatibility, not only a formula
   for one input.
3. The resulting morphisms are locally constant on a finite refinement
   of the candidate-carrier stratification and satisfy the codimension
   two continuation identities. This gives wall matrices independent
   of the chosen path through the stratification.

The first two requirements describe a local cohomological resummation
with a subdivision law. The last requirement is its constructibility
and continuation assertion. Compression removes an unbounded global
path-combinatorics problem; it does not prove this resummation theorem.
In particular, finite-dimensional matrix factorization at a fixed
joint does not alone identify the factors obtained from different
Milnor charts or different decompositions of the same geometric data.
