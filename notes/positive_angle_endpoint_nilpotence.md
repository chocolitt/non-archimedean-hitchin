# Positive-angle chains and nilpotence at a fixed fiber

September 1, 2026.

This is a positive local lemma for a proposed wall construction.
Its hypotheses require actual oriented integral chains in the
spectral Lagrangian. It neither constructs those chains nor
asserts that all required comparison maps are given by them.

## 1. Hypotheses and the endpoint lemma

Let \(\lambda\) be the closed Liouville form on \(Y\), and let

\[
 \Gamma=\left\{\int_\gamma\lambda:
                       \gamma\in H_1(Y,\mathbf Z)\right\}
 \subset\mathbf C.
\]

Choose an angle with

\[
 \Gamma\cap e^{i\theta}\mathbf R=\{0\}.
 \tag{1}
\]

Fix an unramified fiber
\(\pi^{-1}(x)=\{y_1,\ldots,y_r\}\).
Suppose each wall under consideration at \(x\) carries a
piecewise smooth integral \(1\)-chain \(a\) satisfying

\[
 \partial a=y_i-y_j,\qquad
 \int_a\lambda=e^{i\theta}m(a),\quad m(a)>0.
 \tag{2}
\]

Orient its endpoint edge from \(j\) to \(i\).

**Lemma.**

1. Two chains in (2) with the same endpoints have the same
   action and the same mass.
2. On each connected component of the undirected endpoint
   graph there are real numbers \(q_i\), unique up to a
   common additive constant, such that every directed edge
   \(j\to i\) has \(m(a)=q_i-q_j>0\).
3. The directed graph is acyclic. After ordering the vertices
   by increasing \(q_i\) on each component, every allowed
   off-diagonal matrix \(c_aE_{ij}\) is strictly triangular.
   A product of \(r\) such off-diagonal factors is zero,
   over any coefficient ring.

**Proof.** If \(a,b\) have the same boundary, then \(a-b\)
is an integral cycle, and

\[
 \int_{a-b}\lambda=e^{i\theta}(m(a)-m(b))
                   \in\Gamma\cap e^{i\theta}\mathbf R.
\]

Equation (1) forces equality. For the second assertion,
choose a base vertex in a connected component and a path
in the undirected endpoint graph to each vertex. Sum the
edge masses with a plus sign when traversing an edge in
its direction and a minus sign otherwise. Two such paths
give integral chains with the same boundary. Their
difference is a cycle whose action lies on
\(e^{i\theta}\mathbf R\), so (1) makes their signed sums
equal. These sums define the \(q_i\).

The potential strictly increases along a directed edge,
so there is no directed cycle. A nonzero product

\[
 E_{i_\ell j_\ell}\cdots E_{i_1j_1}
\]

requires its indices to concatenate to a directed path
of length \(\ell\). Such a path has at most \(r-1\) edges.
This proves the nilpotence assertion. \(\square\)

The conclusion concerns the off-diagonal parts of the
wall matrices. Matrices \(I+c_aE_{ij}\) are unipotent
triangular; their product is not asserted to vanish.
Their strictly triangular algebra has nilpotence index
at most \(r\).

## 2. Integral weights for the original real filtration

Assume in addition

\[
 df=\operatorname{Re}\lambda,\qquad
 f:Y\to\mathbf R/\mathbf Z,\qquad
 \cos\theta>0.
 \tag{3}
\]

Choose real lifts \(h_i\) of \(f(y_i)\), and put
\(B=\mathbf F_2[[t]]\). In a sheet frame the strict
lattice at time \(s\) is

\[
 L_s=\bigoplus_i t^{\lfloor s-h_i\rfloor+1}Be_i.
 \tag{4}
\]

For a chain (2), define

\[
 n(a)=\operatorname{Re}\int_a\lambda-h_i+h_j.
 \tag{5}
\]

This is an integer: integration of \(df\) along the
integral chain agrees with \(f(y_i)-f(y_j)\) modulo
\(\mathbf Z\).

The associated root operation is \(t^{n(a)}E_{ij}\).
For the additive norm

\[
 \nu\!\left(\sum v_i e_i\right)
       =\min_i\bigl(v_t(v_i)+h_i\bigr),
\]

the \(j\)-th component has its norm raised by exactly

\[
 n(a)+h_i-h_j
   =\operatorname{Re}\int_a\lambda
   =m(a)\cos\theta>0.
 \tag{6}
\]

It therefore sends \(L_s\) into \(L_s\) for every \(s\);
\(I+t^{n(a)}E_{ij}\) is a lattice automorphism, and is
identity on the active phase-graded quotients.
The matrix exponent itself need not be positive in the
chosen sheet frame. The gain (6) is the relevant number.
If \(\cos\theta\le0\), positivity of \(m(a)\) alone does
not give this strict positive gain.

The formula is independent of the choice of phase lifts.
Replacing

\[
 h_i\longmapsto h_i+\ell_i,\qquad \ell_i\in\mathbf Z,
\]

requires \(e_i\mapsto e_i'=t^{\ell_i}e_i\) to describe
the same lattices in (4). In the new frame,

\[
 n(a)\longmapsto n(a)-\ell_i+\ell_j,
 \qquad
 M\longmapsto
 \operatorname{diag}(t^{\ell_i})^{-1}
 M\operatorname{diag}(t^{\ell_i}).
 \tag{7}
\]

Thus the underlying operation and its real norm gain
are unchanged.

There is a useful strengthening at this one fiber.
The integer edge weights \(n(a)\) have zero signed sum
on every undirected cycle, by the proof of the lemma.
Hence there are integers \(\ell_i\) with

\[
 n(a)=\ell_i-\ell_j
 \tag{8}
\]

on every edge. Choosing the lifts and frames in (7)
using these integers makes all the root exponents zero
simultaneously. In that frame their positivity is
expressed by
\(h_i'-h_j'=m(a)\cos\theta>0\).
The new real lifts need not all lie in one unit interval.
This is a pointwise change of frame; no global compatible
choice of the \(\ell_i\) is supplied.

## 3. Disconnected spectra and tree boundaries

The argument uses integral chains, not chains with
\(\mathbf F_2\)-coefficients. Complex integration of
\(\lambda\) must be performed before reducing any count
of geometric objects modulo two.

An integral \(1\)-chain has total boundary coefficient
zero in each connected component of \(Y\). Consequently
(2) can connect only endpoints lying in the same
component. The lemma applies separately to those
components. Including cycles in other components does
not affect the proof, since \(\Gamma\) includes all
integral periods of \(Y\).

Here is a precise class of trees for which the required
cancellation does hold. Orient each edge toward a distinguished
root. Decorate an edge by an ordered pair \((i,j)\) of continuous
spectral lifts along it, and assign the integral chain
\[
 [\widetilde e_i]-[\widetilde e_j].
 \tag{9}
\]
At a nonroot leaf require that its two lifted endpoints coincide
at a ramification point. At every internal vertex require that
the incoming endpoint charges sum to the outgoing charge.
For a trivalent vertex this is the rule
\[
 (y_i-y_j)+(y_j-y_k)=y_i-y_k.
 \tag{10}
\]
The same rule makes sense when some of the endpoints are
ramified, provided charges are interpreted as actual zero-chains.

**Boundary calculation.** The sum \(a_T\) of (9) over all edges
has boundary precisely \(y_i-y_j\) at the root, where \((i,j)\)
is its outgoing decoration. Indeed the terms at each internal
vertex cancel by (10), and the terms at a nonroot leaf vanish
because its two lifts meet. If every edge has action
\(e^{i\theta}m_e\), \(m_e>0\), then
\[
 \int_{a_T}\lambda=e^{i\theta}\sum_e m_e.
 \tag{11}
\]
Thus every finite tree with these rules satisfies the hypotheses
of the endpoint lemma. In particular such a positive tree
cannot end at a root where its two endpoint lifts coincide:
that would make \(a_T\) an integral cycle with a forbidden
nonzero period in the chosen direction. The same argument
excludes a cyclic collection of positive root charges at a joint.

This calculation proves the boundary and action identities
for finite trees obeying the stated rules. It does not assert
that all corrections needed by the sheaf comparison problem
are represented by these trees. An object with a more general
uncancelled boundary \(\sum_i d_i y_i\) is not a single matrix
root and cannot be included in the endpoint-graph argument
without further analysis.

## 4. What this gives for a wall construction

At a fixed joint, once all its wall factors satisfy
(2), their elementary matrix algebra is nilpotent of
bounded length independently of \(t\). Products and
commutators can be computed using finite matrix
identities in characteristic two. An iterated bracket
or a term requiring a directed path of length \(r\)
vanishes. There are at most \(r(r-1)/2\) possible
directed endpoint types at that point, and each has
one possible positive action.

These statements remove a possible source of infinite
algebraic complexity at a single joint. They do not
bound the number of geometric objects contributing to
one endpoint type and action. Distinct relative chains
may differ by a nonzero cycle with zero \(\lambda\)
period. The lemma asserts equality of actions, not
uniqueness of chains or finiteness of their counts.
For example, an infinite sequence of identical
elementary factors in characteristic two can alternate
between the identity and that factor, despite the
square-zero off-diagonal algebra.

Nor does the lemma give local finiteness of walls in a
neighborhood: infinitely many walls can approach a
point without passing through it. The endpoint
potential and ordering are constructed from chains
ending at one fixed fiber. Transport to another point
changes the endpoints and actions, and can permute
the sheets. The proof supplies no common ordering for
all joints of a global network and no bound on the
number of successive joints along a trajectory.

A global finite-action algorithm still needs existence
of the relevant chains and wall supports, finiteness
or a justified summation of their contributions,
and compatibility as walls propagate between joints.
The lemma is a rigorous local input to those tasks;
it does not establish them.
