# Pseudogradients, multiple inputs, and common refinements

September 1, 2026.

This note extends the geometric estimates in
[the bounded-energy note](bounded_energy_scattering_lemma.md). It also
identifies a limitation of a proposed transversality requirement for
outgoing walls. The objects considered are finite decorated trees;
no count or cohomological coefficient of trees is defined here.

Let \(X\) be a smooth projective complex surface and
\(Y\subset T^*X\) a smooth embedded finite holomorphic Lagrangian.
Fix a Hermitian metric and an angle \(\cos\theta>0\). On an
unramified ordered pair of sheets put

\[
 \ell_{ij}=d(S_i-S_j),\qquad L_{ij}=e^{-i\theta}\ell_{ij},
 \qquad a_{ij}=\|\operatorname{Re}\ell_{ij}\|.
\]

Norms of complex covectors are normalized so that
\(\|\ell\|=\|\operatorname{Re}\ell\|\). Thus in complex velocity
coordinates for a unitary frame, \(\ell=\sum c_\nu dz_\nu\)
has squared norm \(\sum |c_\nu|^2\).

## 1. The estimates allow controlled kernel perturbations

Call a base velocity \(V_{ij}\) admissible if

\[
 \ell_{ij}(V_{ij})=-e^{i\theta}a_{ij}^2,
 \qquad \|V_{ij}\|\le C_0a_{ij}
 \tag{1}
\]

for one fixed constant \(C_0\). The ordinary negative rotated
gradient has \(C_0=1\). More generally, put

\[
 Z_{ij}=-\nabla\operatorname{Re}L_{ij},\qquad
 V_{ij}=Z_{ij}+W_{ij},\qquad L_{ij}(W_{ij})=0.
 \tag{2}
\]

The kernel is orthogonal to both \(Z_{ij}\) and \(JZ_{ij}\).
Consequently \(\|W_{ij}\|\le\eta a_{ij}\) implies
\(\|V_{ij}\|\le\sqrt{1+\eta^2}\,a_{ij}\).

For an edge following an admissible velocity, define
\(A_e=\int a_{ij}^2d\tau\), as before. Its original-real
energy is still exactly \(A_e\cos\theta\). The charge identities
at branches and joins are unchanged. In the length estimates only
the inequality

\[
 \operatorname{length}(e)
       \le C_0\int_e a_{ij}d\tau
\]

replaces the previous equality. All localization and compression
results therefore remain valid, with their constants multiplied or
reduced by fixed amounts depending on \(C_0\). The velocity may be
changed from one admissible choice to another along an edge; its
action identity and the same estimate remain valid piecewise.

There is also a slightly more flexible version: one may replace
\(a_{ij}^2\) in (1) by \(b_{ij}\) satisfying
\(c_0a_{ij}^2\le b_{ij}\le C_1a_{ij}^2\), and use
\(\int b_{ij}d\tau\) as mass. The length bound then acquires
the fixed factor \(C_0/c_0\).

## 2. Uniform kernel perturbations through ramification

In complex dimension two a convenient construction uses a complex
bivector \(\Psi\). Contract \(L_{ij}\) with \(\Psi\), and regard
the resulting complex velocity as a real base velocity:

\[
 W_{ij}=\iota_{L_{ij}}\Psi.
 \tag{3}
\]

Skew symmetry gives \(L_{ij}(W_{ij})=0\). A uniform bound on
\(\Psi\) gives \(\|W_{ij}\|\le C a_{ij}\). For example, in a
unitary frame, if \(L=c_1dz_1+c_2dz_2\), (3) has the form

\[
 W=q(-c_2,c_1),\qquad \|W\|=|q|a.
 \tag{4}
\]

This formula is linear in the cotangent difference, so it extends
continuously, and smoothly as a function of the ambient spectral
data, when that difference vanishes. In particular it vanishes at a
coincident pair. It has no denominator involving the distance to
ramification. Smooth bounded bivectors on finitely many base charts
can be extended with cutoffs to global smooth bivectors. If the
bivector is the same for all ordered pairs, then
\(V_{ji}=-V_{ij}\), as expected.

These are global assignments of **base velocities** to spectral
pairs. They are not asserted to be smooth vector fields on the
ramified fiber product. Lifting a base velocity through a critical
point of the projection is a separate issue; the estimates apply to
decorated lifted edges wherever they are defined. The Milnor local
model still handles a ramified endpoint or continuation.

There is a global **real analytic** version when the metric is chosen
from a projective embedding \(X\hookrightarrow\mathbf P^N\).
Choose a basis of the Lie algebra of \(PU(N+1)\). Its fundamental
real analytic vector fields span the tangent space of
\(\mathbf P^N\) at every point. Orthogonally project their
restrictions onto \(TX\), using the induced Fubini--Study metric.
The projections are real analytic and span \(TX\). Their
\((1,0)\) parts span the complex tangent bundle, so the wedges of
pairs give finitely many global real analytic complex bivectors
\(\Psi_\alpha\) spanning the bivector line at every point.
Here real analyticity of the orthogonal projection follows locally
by inverting the analytic Gram matrix of a tangent frame.

Compactness gives
\(m=\min_x\max_\alpha\|\Psi_\alpha(x)\|>0\).
Replace each bivector by

\[
 \widehat\Psi_\alpha
   =\frac{\Psi_\alpha}{\sqrt{\|\Psi_\alpha\|^2+m^2}}.
 \tag{4a}
\]

These remain real analytic, have norm at most one, and at every
point at least one has norm at least \(1/\sqrt2\). Their four
phase multiples give a finite global analytic menu in (3), with
\(C_0\le\sqrt2\). No analytic partition of unity is being used.

## 3. Pointwise outgoing transversality, with uniform control

Consider an unramified joint of two phase walls. Write

\[
 L_1=L_{ij},\quad L_2=L_{jk},\quad L_3=L_{ik}=L_1+L_2,
 \qquad b_\nu=\operatorname{Im}L_\nu.
\]

Assume \(b_1,b_2\) are linearly independent as real covectors.
The joint tangent space is
\(T J=\ker b_1\cap\ker b_2\), while the outgoing phase
hypersurface has tangent space \(\ker b_3\). In particular
\(L_3\ne0\). Every admissible outgoing vector belongs to
\(\ker b_3\). It is transverse to the joint within that
hypersurface exactly when \(b_1(V_{ik})\ne0\).

At the point under consideration choose a unitary frame with

\[
 L_3=a\,dz_1,\qquad L_1=c\,dz_1+d\,dz_2,
 \qquad a>0.
\]

All admissible outgoing velocities of the form (2) are
\(V=(-a,w)\), and

\[
 b_1(V)=-a\operatorname{Im}c+\operatorname{Im}(dw).
 \tag{5}
\]

The joint-transversality assumption says
\((\operatorname{Im}c,d)\ne(0,0)\). Thus:

* If \(d\ne0\), a kernel perturbation makes (5) nonzero.
* If \(d=0\), its value is already nonzero and is forced by
  the action constraint. In this case the side of the joint into
  which the outgoing vector points cannot be freely prescribed.

There is a uniform quantitative version. Restrict to the four
perturbations \(w\in\{a,-a,ia,-ia\}\). At least one gives

\[
 \begin{aligned}
 |b_1(V)|
 &\ge a\left(|\operatorname{Im}c|+\frac{|d|}{\sqrt2}\right)\\
 &\ge \frac{a}{\sqrt2}
       \sqrt{(\operatorname{Im}c)^2+|d|^2}.
 \end{aligned}
 \tag{6}
\]

The norm of the restriction of \(b_1\) to \(\ker b_3\) is
the square root in (6), and \(\|V\|=\sqrt2a\). Therefore
the sine of the angle from \(V\) to \(TJ\), measured inside
\(\ker b_3\), is at least \(1/2\).

The four choices can be made in any unitary frame. A change of
frame changes the complex phase of the determinant in (4), and the
estimate that one of its real or imaginary parts has size at least
\(1/\sqrt2\) times its modulus is unchanged. Choose finitely
many unitary frame charts and nested smaller charts covering \(X\).
Extend each of the four unit bivectors with a cutoff that equals one
on its smaller chart. This gives a finite menu of global admissible
velocity families, all with \(C_0\le\sqrt2\), such that at
every transverse joint at least one family satisfies (6).

Using the global analytic menu (4a) instead gives the same assertion
with sine bounded below by \(1/(2\sqrt2)\). Indeed at least one
bivector has norm \(b\ge1/\sqrt2\), and its four phase choices
give a transverse component of size at least
\(a(|\operatorname{Im}c|+b|d|/\sqrt2)\), while the velocity
norm is at most \(\sqrt2a\). Thus the analytic menu has a
uniform positive transversality bound as well.

The estimate is uniform as ramification is approached, as long as
the stated joint is transverse and the outgoing covector difference
is nonzero. At a coincident outgoing pair every velocity satisfying
the norm bound in (1) is zero, so transversality there is impossible.
No assertion about such a singular joint is made.

The finite-menu statement does not select one family continuously
over an entire joint. That selection problem has a real obstruction.

## 4. An everywhere transverse choice can be impossible

Take coordinates \((z,w)\) on \(\mathbf C^2\), set \(\theta=0\),
and take three holomorphic graph primitives

\[
 S_3=0,\qquad
 S_2=2+i(z^2-1)+w^2,\qquad
 S_1=S_2+2+z.
 \tag{7}
\]

Consider the compact path

\[
 z=\cos s,\qquad w=\frac{1+i}{\sqrt2}\sin s,
 \qquad 0\le s\le\pi.
 \tag{8}
\]

Along it the incoming actions are
\(S_1-S_2=2+\cos s>0\) and \(S_2-S_3=2>0\).
The two walls are

\[
 \operatorname{Im}z=0,\qquad
 \operatorname{Im}\bigl(i(z^2-1)+w^2\bigr)=0.
\]

Write \(z=x+iy,w=u+iv\). On their intersection these equations
become \(y=0\), \(x^2+2uv=1\). Their differentials are
independent at every point of (8). The three graph covectors are
pairwise distinct there, so a sufficiently small contractible
neighborhood of the path gives an embedded unramified three-sheet
spectral Lagrangian. There is no ramification issue in this example.

At the endpoints \(p_+=(1,0)\) and \(p_-=(-1,0)\),

\[
 \ell_{13}|_{p_+}=(1+2i)dz,
 \qquad
 \ell_{13}|_{p_-}=(1-2i)dz.
\]

For **any** outgoing velocity satisfying the exact action constraint,

\[
 \begin{aligned}
 \operatorname{Im}dz(V_{13})|_{p_+}
     &=\frac{2}{5}a_{13}(p_+)^2>0,\\
 \operatorname{Im}dz(V_{13})|_{p_-}
     &=-\frac{2}{5}a_{13}(p_-)^2<0.
 \end{aligned}
 \tag{9}
\]

Hence a continuous admissible velocity along this connected joint
must have \(\operatorname{Im}dz(V_{13})=0\) somewhere. At that
point it is tangent to both incoming walls, since it is always
tangent to their outgoing sum wall. No norm bound, change of metric,
or kernel perturbation removes this conclusion. The same argument
works if the right side of the action constraint is any positive
multiple of \(-e^{i\theta}\).

More generally, whenever \(L_1=cL_3\), the transverse component
is forced to be \(-a_3^2\operatorname{Im}c\). Opposite forced
signs on the same joint component obstruct a continuous everywhere
transverse choice. Multiplying (7) by \(e^{i\theta}\) gives the
same example at any prescribed angle. The local domain has no
Liouville periods, so a period-avoiding choice of angle does not
remove the example.

This is an obstruction to that transversality requirement, not to
quantization: the example consists of three ordinary unramified
graphs and has the elementary direct-sum lattice construction.

## 5. What a generic constrained perturbation actually gives

There is a rigorous weaker generic statement on a smooth joint.
Choose finitely many smooth bivectors \(\Psi_\alpha\) whose
values span the complex bivector line as a real vector space at every base point, as in
§3. For real parameters \(p\), set

\[
 V_p=Z_3+\iota_{L_3}\!\left(\sum_\alpha
                          p_\alpha\Psi_\alpha\right),
 \qquad F(x,p)=b_1(V_p).
\]

At a zero of \(F\), the total derivative with respect to \(p\)
is nonzero. Indeed, in the notation of (5), if \(d=0\) then
\(F=-a\operatorname{Im}c\ne0\); and if \(d\ne0\), the
spanning kernel perturbations change the real number (5) arbitrarily.
Thus \(F^{-1}(0)\) is a smooth hypersurface of
\(J\times\mathbf R^N\). Apply Sard's theorem to its projection
to \(\mathbf R^N\). At a regular parameter value, \(F_p\) is
transverse to zero. This holds for almost every parameter in any
chosen small open parameter ball, and simultaneously on a finite or
countable list of such smooth joints.

Since \(J\) has real dimension two, the resulting tangency set is
generically a smooth real curve, rather than empty. On compact
joint pieces with appropriate boundary transversality it has finitely
many components. This Sard argument alone does not control
accumulation at ramified or otherwise singular joint strata.

With the analytic metric and bivectors constructed in §2, there is
an additional finite-stratification conclusion. The expression
\(b_{ij}(V_{ik})\) is real analytic as a function of the three
spectral points over a common base point. The formula extends on
the ambient spectral data even when the finite triple fiber product
is singular. At a fixed mass bound there are only finitely many
incoming charge functions when the incoming walls are decorated by
positive trees of bounded total mass, by the bounded-energy theorem. Impose
their two phase-alignment equations and the equation
\(b_{ij}(V_{ik})=0\) on each local triple fiber product.
These are finitely many semianalytic candidate tangency sets.
Their relatively compact proper images in the base are subanalytic.
Hence the candidate wall carriers and all these tangency loci have
a common finite subanalytic Whitney stratification, including their
limits at ramification. This is a geometric stratification statement;
it does not prove that the actual wall factors are constructible
on it or assign a cohomological continuation across a tangency.

## 6. Small multiple-input trees

Let a tree have \(m\ge1\) distinguished incoming boundary legs,
in addition to its ordinary branch leaves. Its **added mass** excludes
the masses of trees that might be attached at those legs. Assume
all its edges satisfy (1) with one uniform constant.

Remove the vertices at which two input-bearing subtrees merge.
There are at most \(m-1\) such vertices. The remaining pieces are
at most \(2m-1\) one-input bushes; branch-only side trees are
included in those bushes. If their masses are \(A_\nu\), then
\(\sum A_\nu=A\). For \(A\) below the one-input threshold,
the previous localization theorem applies to each bush, independently
of its incoming action. The pieces are connected through the removed
joining points. Consequently

\[
 \begin{aligned}
 \operatorname{diam}(\pi T)
 &\le C\sum_{\nu=1}^{2m-1}A_\nu^{1-\beta}\\
 &\le C(2m-1)^\beta A^{1-\beta}.
 \end{aligned}
 \tag{10}
\]

The last inequality is concavity, or Hölder's inequality. In
particular, for fixed \(m\), reducing the threshold by a fixed
amount puts the whole multiple-input tree in a single primitive
chart. Its lifted boundary paths have at most \(m+1\) connected
pieces after the \(m\) external input paths have been removed.
They can be compressed in the source balls exactly as before.

For a general mass bound, first make this separation into one-input
pieces, then apply the energy cutting procedure to each piece.
Equivalently, run that procedure with \(m\) initial exposed inputs.
The number of resulting local pieces and isolated joins is
\(O(m+A/\varepsilon)\). Thus for fixed \(m,A\) and fixed
endpoint data there are finitely many possible relative homotopy
classes for the compressed boundary paths. This is a statement about
homotopy classes, not the number of actual trees.

## 7. Two compressions have a bounded common refinement

Consider two decompositions of the **same finite decorated tree**
into zero- and one-input bushes and isolated binary joins, with
\(N_1,N_2\) pieces and joins. Refine at the union of their cut
points and isolated joins. A common-refinement piece is the
intersection of one rooted piece from each decomposition, with
point-only intersections treated as joining points.

Intersections of subtrees of a tree are connected when nonempty.
Every incoming boundary of such an intersection comes from an
incoming boundary of one of its two containing pieces. Each of the
two pieces has at most one incoming boundary, so the common piece
has at most **two** exposed inputs. Its mass is no larger than the
mass of either containing piece.

There are \(O(N_1+N_2)\) pieces in the common refinement. One way
to see this without counting pairwise intersections is to cut the
underlying tree at the union of the two finite sets of boundaries.
Each edge cut increases the number of components by one; isolating
a trivalent vertex increases it by at most two. Each original
decomposition has \(O(N_i)\) such cuts. The internal uncut vertices
do not affect the bound.

For \(q\) decompositions, the same reasoning gives at most
\(q\) inputs per common piece and
\(O(\sum_{i=1}^qN_i)\) pieces. When comparing two or three
bounded-energy compressions, all necessary multiple-input arities
are therefore bounded by two or three, respectively. Moreover a
common piece already lies in each primitive chart of its containing
pieces. No extra localization assumption is needed for that fact.

## 8. The scope of finite local packets

At fixed mass and fixed number of incoming legs, the preceding
arguments give finitely many cover labels, input/output sheet-block
labels, compressed combinatorial types, and relative period terms.
For a tree with exposed inputs, the relevant period terms belong to
its boundary arcs; they do not bound the preexisting actions of the
unspecified incoming trees.

There is still a finite candidate-carrier statement in the space of
all boundary endpoints. Orient the boundary arcs as parts of the
root soliton path with its input paths deleted. Their total integral
is \(e^{i\theta}A\). After choosing primitive charts at each
endpoint, this total integral is one of finitely many functions

\[
 Q_\gamma(\mathbf y)
   =\sum_\nu\bigl(H_{\mathrm{end},\nu}(y_{\mathrm{end},\nu})
                   -H_{\mathrm{start},\nu}(y_{\mathrm{start},\nu})
             \bigr)+c_\gamma.
\]

These are holomorphic functions on local pieces of the product of
the root and input fiber products. Possible endpoint configurations
satisfy
\(\operatorname{Im}(e^{-i\theta}Q_\gamma)=0\) and
\(0\le\operatorname{Re}(e^{-i\theta}Q_\gamma)\le A_0\).
The same relatively compact projection argument as in the
bounded-energy note gives finitely many subanalytic candidate loci
in this configuration space. Their projections to the root base
alone need not be hypersurfaces when incoming endpoints are free.
If the inputs are actual positive trees of bounded total mass, the
previous root-wall carrier theorem applies to the completed tree.

These data give finite **geometric packet types** for a prospective
local cohomological construction. The same conclusion applies to
bounded common refinements of specified trees.

It does not identify the Milnor-cohomology morphisms attached to
those packets. In particular, it does not prove that their values
are constructible as endpoints move, or that replacing two small
pieces by their union leaves a composite unchanged. A comparison of
two different trees is also not a common refinement of one tree;
it requires its own cohomological relation. The global coefficient
construction needs these assertions in addition to the geometric
bounds. The unavoidable tangencies in §4 must be included among
its local continuation phenomena if it uses a single velocity
family.
