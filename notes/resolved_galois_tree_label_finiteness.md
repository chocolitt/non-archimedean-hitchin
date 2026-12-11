# Small trees and finite labels for the resolved-cover metric

September 2, 2026.

The metric in
[the resolved-cover flow note](resolved_galois_positive_action_flow.md)
is different from the base metric used in
[the earlier bounded-energy estimate](bounded_energy_scattering_lemma.md).
The estimate therefore needs a new verification. It does remain true
for finite trees built using the resolved-cover fields. Extra zeros of
the pulled-back root forms cause no problem in this argument: the
allowed leaves are still actual coinciding spectral endpoints.

This note proves localization and finite genuine complex labels for
given finite trees. It neither counts the trees in one label nor
defines their Milnor-cohomological response.

## 1. The precise trees under consideration

Retain \(Z,p,s_i,\omega_i,\alpha_{ij}\) and the analytic Hermitian metric
from the flow note. Fix \(\theta\); the localization theorem does not
need the critical-value genericity condition. Use the positive fields
\[
 V_{ij}=\operatorname{Re}(e^{-i\theta}\alpha_{ij})^\sharp,\qquad
 a_{ij}=\|V_{ij}\|.
 \tag{1}
\]
Their mass and length satisfy
\[
 dA=a_{ij}^2\,d\tau,\qquad d\ell=a_{ij}\,d\tau,\qquad
 \alpha_{ij}(V_{ij})=e^{i\theta}a_{ij}^2.
 \tag{2}
\]

A finite rooted tree is a continuous tree in \(Z\), whose open edges
are positively oriented trajectories of (1). At a binary vertex the
labels join as \(ij,jk\to ik\), at the same point of \(Z\). A leaf
labelled \(ij\) lies in
\[
 E_{ij}=\{z:s_i(z)=s_j(z)\}.
 \tag{3}
\]
It has zero connector action. Trajectory endpoints at a critical
point are allowed as limits of open edges; no positive-time
trajectory is asserted to start at a zero of a smooth vector field.

The total mass is the sum of the edge masses. At a root, concatenate
the two sheet lifts of all edges and the coincidences at leaves.
Induction on the tree gives a genuine connector in \(Y\) from its
source root lift to its target root lift. Its integral is
\(e^{i\theta}\) times the total mass.

A one-input bush replaces one leaf by a distinguished incoming leg.
Its added mass excludes any tree or connector subsequently attached
there. Removing the incoming connector from its output connector
leaves at most two path segments, one at each incoming endpoint.

## 2. A local inequality for all ordered pairs

Fix \(z_0\in Z\). For each distinct point in the finite set
\(\{s_i(z_0)\}\), choose a small geodesically convex ball in \(Y\);
choose the balls for different central points disjoint. Shrink a
contractible neighborhood \(U\) of \(z_0\) until each \(s_i(U)\)
lies in its corresponding ball. Shrink also so that
\[
 U\cap E_{ij}\ne\varnothing
 \quad\Longrightarrow\quad s_i(z_0)=s_j(z_0).
 \tag{4}
\]
This is possible because the finitely many \(E_{ij}\) are closed.

Let \(F_i\) be the holomorphic primitive of \(\omega_i\) on \(U\),
normalized by \(F_i(z_0)=0\). Set
\[
 h_{ij}=F_i-F_j,\qquad
 w_{ij}=\operatorname{Re}(e^{-i\theta}h_{ij}).
 \tag{5}
\]
There are \(c>0\) and \(0<\beta<1\), after another shrinking, such
that simultaneously for every pair
\[
 a_{ij}=\|\nabla w_{ij}\|\ge c|w_{ij}|^\beta.
 \tag{6}
\]
If \(\alpha_{ij}(z_0)=0\), this is the real analytic gradient
inequality with \(w_{ij}(z_0)=0\). If it is nonzero, shrink until
the gradient has a positive lower bound, and use \(|w_{ij}|\le1\).
Take the largest of the finitely many exponents.

In particular, (6) applies even if \(s_i(z_0)\ne s_j(z_0)\) but
\(\alpha_{ij}(z_0)=0\). No lower bound on the unramified base
covector difference is being substituted for (6).

The local action identities are
\[
 h_{ij}+h_{jk}=h_{ik},\qquad
 h_{ij}|_{E_{ij}\cap U}=0.
 \tag{7}
\]
For the second identity, a coincidence point has
\(\alpha_{ij}=0\), by the tautological cotangent formula. Hence
(6) first gives \(w_{ij}=0\) there. Equivalently, and for the
full complex identity, the indices of this pair belong to the
same source ball by (4), and
\[
 h_{ij}=H(s_i)-H(s_j)
 \tag{8}
\]
for a holomorphic primitive \(H\) of \(\lambda\) on that ball.
The normalizations at \(z_0\) are equal, so (8) follows without
an additive constant.

Compactness of \(Z\) gives a finite cover by these neighborhoods,
with one \(c>0\) and one \(\beta<1\). Use inner charts with compact
closure in the displayed outer charts. All source balls can be
chosen smaller than a common convexity radius, so their nonempty
intersections are contractible.

## 3. A tree in one chart

Suppose a zero-input tree lies in one \(U\). Equations (2) and (7)
give, at every subtree root,
\[
 e^{-i\theta}h_{ij}=A_{\mathrm{subtree}}\ge0.
 \tag{9}
\]
The value starts at zero at a leaf, increases by the edge mass,
and adds at a join.

Along a fixed leaf-to-root path, let \(A\) be the mass of the
entire incoming subtree. It increases along edges and jumps
upward at joins. By (6),
\[
 \begin{aligned}
 \operatorname{length}(\text{leaf-to-root path})
 &\le c^{-1}\sum_{\text{edges}}
       \int_{A(e^-)}^{A(e^+)}s^{-\beta}\,ds\\
 &\le \frac{A_{\mathrm{tree}}^{1-\beta}}{c(1-\beta)}.
 \end{aligned}
 \tag{10}
\]
The intervals on the first line are disjoint and ordered; the
positive jumps omit intervals. Thus
\[
 \operatorname{diam}_Z(\mathrm{tree})
       \le C A_{\mathrm{tree}}^{1-\beta},
 \tag{11}
\]
independently of the number of vertices.

## 4. Uniform localization, including one input

**Proposition.** There are \(\varepsilon>0\), \(C>0\), and
\(\nu=1-\beta>0\) such that:

1. every zero-input finite tree of mass \(A<\varepsilon\) lies in
   one of the fixed charts and has diameter at most \(CA^\nu\);
2. every one-input bush of added mass \(B<\varepsilon\) lies in
   one of those charts and has diameter at most \(CB^\nu\).

The second estimate is independent of the action and winding
carried by its distinguished input.

Choose a Lebesgue radius \(\delta\) such that every ball of radius
\(4\delta\) lies in an outer chart. For a zero-input tree, take
the first rooted subtree whose diameter reaches \(\delta\).
It has diameter at most \(2\delta\): at an edge this follows by
continuity, and at a join both children have diameter below
\(\delta\) and contain the joining point. It is therefore in
one chart. Equation (11) contradicts its diameter if the total
mass is sufficiently small. The full tree then lies in one
chart and satisfies the same estimate.

For a one-input bush, each side tree is already small by this
first conclusion. Suppose its trunk first reaches distance
\(\delta\) from its input. The trunk prefix and all side trees
attached to it lie in the \(2\delta\)-ball around the input and
hence in one chart.

On that trunk, \(w_{ij}\) increases by edge mass. At an
attachment it increases by the mass of the side tree, by (7)
and (9). If its initial value is \(w_0\), then (6) gives
\[
 \begin{aligned}
 \operatorname{length}(\text{trunk prefix})
 &\le c^{-1}\int_{w_0}^{w_0+B}|s|^{-\beta}\,ds\\
 &\le \frac{2^\beta}{c(1-\beta)}B^{1-\beta}.
 \end{aligned}
 \tag{12}
\]
The last bound is uniform in \(w_0\), since among intervals of
length \(B\) the integral is largest when centered at zero.
This contradicts the first exit for small \(B\). The side-tree
bound and (12) prove the assertion. Unlike the base-metric
argument, this proof needs no separate case for two distinct
central source balls: the local inequality (6) covers that
case as well. \(\square\)

## 5. Compression and complex labels

The combinatorial cutting argument of
[the bounded-energy note, §6](bounded_energy_scattering_lemma.md)
uses only additive positive mass. It therefore applies here:
a mass-\(M\) finite tree has a decomposition into
\[
 O(1+M/\varepsilon)
 \tag{13}
\]
zero-input trees, one-input bushes of mass below \(\varepsilon\),
and binary joining points. To recall the count, freeze an active
remainder when its mass reaches \(\varepsilon/2\); retain at
most one already-cut input in each remainder. A join of two
already-cut inputs is kept separately. Threshold pieces are
bounded by \(2M/\varepsilon\), and separate joins are bounded
by the number of threshold pieces. Light remainders occur only
at those joins or at the final root.

Each small piece is in one fixed \(U\). Its branch leaves only
identify indices whose central images in \(Y\) agree, by (4).
The concatenated source path of a zero-input piece is connected,
and all its sheet segments lie in the disjoint source balls.
It therefore lies in one source ball. For a one-input bush,
removing its incoming connector leaves at most two connected
segments, each in one source ball.

Consequently the full root connector can be represented using
at most \(C_0+C_1M\) segments in a fixed finite good cover of
\(Y\). In each source ball replace a segment by a reference
path with the same endpoints. This does not change its
relative homotopy class. The finite alphabet of ball changes,
with the bounded word length, gives finitely many possible
transition constants in the local primitive frames.

**Corollary.** At fixed mass bound, and in fixed root endpoint
charts, only finitely many genuine complex action labels arise
from the finite trees of §1. The statement retains any specified
finite collection of initial integer circle labels.

In fact the good-cover argument retains relative homotopy
classes of these particular soliton connectors. For use in
characteristic two with trivial microlocal lines, the complex
label conclusion suffices. It does not assert label finiteness
for arbitrary weighted paths that move freely along extra
critical components of \(\alpha_{ij}\): such paths need not
be connectors of the stipulated branch-leaf trees.

## 6. What this controls

The finite complex labels give finitely many holomorphic action
functions on relatively compact root charts in \(Z\). At a mass
bound, their positive alignment loci are relatively compact
semianalytic sets. Their proper images under \(p\) are
subanalytic candidate carriers on \(X\), after using compact
inner charts. This includes the exceptional set of the
resolution; finiteness of \(p\) is not required for a proper
image of these compact chart pieces.

This controls global winding of the given finite histories.
It does not imply that the subset selected by all histories
is subanalytic, that a coefficient can be defined by counting
those histories, or that arbitrary local multiple-input
cohomological packets obey the required subdivision law.
Those are additional statements about actual Milnor
coefficients, not consequences of (13).

