# A constructible scattering construction over a compact complex curve

September 2, 2026.

This note treats arbitrary degree over a complex curve, with simple
ramification.  Its additional ingredient, compared with the higher
dimensional discussion, is a finite graph of actual carrier intersections
at every bounded action.  Coefficients are defined by finite triangular
matrix equations on that graph.  No count of an a priori infinite set
of flow trees is used.

The geometric input from bounded_energy_scattering_lemma.md is the
proved finite set of relative homotopy classes, hence holomorphic charge
functions, at bounded mass, together with small-mass localization.
The limiting sheaf construction uses dense_wall_completion_lemma.md.
The finite-graph and coefficient construction supplying its hypotheses
is given below.

## 1. Statement and conventions

Let \(X\) be a compact connected complex curve, and let
\[
 \pi:Y\hookrightarrow T^*X\longrightarrow X
\]
be a smooth connected embedded finite spectral curve of degree \(r\).
Assume every ramification index is two.  Distinct simple ramification
points may lie over the same branch value.  Write \(\lambda\) for the
Liouville form, and suppose
\[
 f:Y\longrightarrow\mathbb R/\mathbb Z,\qquad
 df=\operatorname{Re}\lambda
\]
is given.  Set \(k=\mathbb F_2\), \(B=k[[t]]\), \(K=k((t))\).

**Theorem.** There is an ordinary rank-\(r\) \(K\)-local system \(E\)
on \(X\times S^1\) and an ordinary lattice subsheaf \(F\subset E\)
with finite free rank-\(r\) \(B\)-stalks, whose nonzero microsupport is
the positive lift of \((Y,f)\), and whose normalized microlocal sheaf
is \(k_Y\).

The convention is
\[
 L_s=\bigoplus_i t^{\lfloor s-h_i\rfloor+1}Be_i,\qquad
 L_{s+1}=tL_s.                                                 \tag{1}
\]
The increasing-circle ambient holonomy is \(t^{-1}\).

An oriented wall root \(j\to i\) carries an integral path class from
the \(j\)-lift to the \(i\)-lift.  Its holomorphic charge is
\[
 Z_{ij}=S_i-S_j+c,\qquad dS_i=\xi_i.
\]
On its positive carrier,
\[
 Z_{ij}=e^{i\theta}A,\qquad A>0.                               \tag{2}
\]
The forward direction increases \(A\).  In a Hermitian metric this
is the positive gradient direction of
\(\operatorname{Re}(e^{-i\theta}Z_{ij})\).  Reversing both sheet labels
identifies this convention with the negative-gradient convention in
the bounded-mass note.  Original-real energy is \(A\cos\theta\).

## 2. A generic angle gives transverse noncommuting intersections

Let \(\widetilde Y\to X\) be the connected normalization of the Galois
closure, with group \(G\).  It is a smooth compact curve.  The labeled
pullbacks of \(\lambda\) are distinct global holomorphic forms
\[
 \omega_1,\ldots,\omega_r\in H^0(\widetilde Y,\Omega^1),
\]
and form one \(G\)-orbit.

**Finite-orbit lemma.** No three distinct \(\omega_i\) lie on an
affine real line in this vector space.

Choose a \(G\)-invariant positive Hermitian inner product by averaging.
All these vectors have the same norm.  An affine real line meets a
positive Euclidean sphere in at most two points.  In particular,
\[
 \omega_i-\omega_j=c(\omega_j-\omega_k),\quad c\in\mathbb R,
                                                               \tag{3}
\]
is impossible for distinct \(i,j,k\).

This is a statement about the global vector space of forms.  It does
not say that their pointwise norms at one point of \(\widetilde Y\)
are equal.

Choose countably many primitive charts away from the branch values,
and all relative integral path classes between the labeled lifts.
These give countably many holomorphic charge functions.  Fix two
composable roots with distinct outer endpoints, and denote their
charges by \(A(z),B(z)\) in this paragraph only.  Both derivatives are
nonzero.  On the locus where the two charges are positive in direction
\(\theta\), consider
\[
 \Psi(z,\theta)=
 \bigl(\operatorname{Im}(e^{-i\theta}A(z)),
       \operatorname{Im}(e^{-i\theta}B(z))\bigr).                \tag{4}
\]
At a zero with \(A=a e^{i\theta}, B=b e^{i\theta}\), \(a,b>0\),
the full differential of (4) can fail to have rank two only if
\[
 dB=(b/a)dA,\qquad B=(b/a)A.
\]
Equivalently, \(d(B/A)=0\).  The meromorphic function \(B/A\)
cannot be a constant positive real number: differentiating such an
identity and analytically continuing gives (3).  If it is a
nonreal constant, the positive aligned locus is empty.
Otherwise its critical points are discrete.  Exclude their associated
angles.  The remaining zero locus of (4) is a smooth real curve.
Sard's theorem for its projection to \(\theta\) shows that, outside a
measure-zero set of angles, every positive intersection is transverse.

There are countably many pairs of charge classes, so one angle works
for all of them.  The same argument includes any pair of noncommuting
matrix roots with three distinct endpoints.  Opposite roots cannot
meet positively once the period condition below is imposed.

Also impose
\[
 \cos\theta>0,\qquad
 \Gamma_\lambda\cap e^{i\theta}\mathbb R=\{0\},                 \tag{5}
\]
where \(\Gamma_\lambda\) is the group of integral periods.
Finally, for every branch value \(b\), every pair of distinct points
of \(\pi^{-1}(b)\), and every relative path class between them, exclude
the argument of its charge when that charge is nonzero.  This removes
only countably many further angles.  A positive-action wall therefore
cannot hit a branch value.  When its endpoints coincide there, the
same assertion follows from (5), since its class is an integral cycle.

This establishes all the required genericity by changing \(\theta\)
alone.  Coincident carriers for commuting roots are allowed.  For
comparison, the angle-deformation setting for spectral networks on
Riemann surfaces is also treated in
[Casals--Nho, Section 3.4](https://www.math.ucdavis.edu/~casals/CasalsNhoArXiv.pdf).
The argument above uses the finite-orbit lemma to exclude the constant
real-ratio case and does not assume that a tangency locus is smooth.

## 3. Charges and finite graphs at bounded mass

Fix a mass bound \(M\).  The bounded-homotopy-class lemma supplies,
on a finite cover of the compact base by primitive charts, finitely
many functions
\[
 Z_\gamma=S_i-S_j+c_\gamma                                  \tag{6}
\]
which contain every root of every finite positive tree of mass at most
\(M\).  Their candidate carriers are
\[
 \operatorname{Im}(e^{-i\theta}Z_\gamma)=0,\qquad
 0<\operatorname{Re}(e^{-i\theta}Z_\gamma)\le M.                \tag{7}
\]
They are finite subanalytic curves, obtained from holomorphic functions
on the finite sheet-pair cover; their closures include the indicated
zero-action and cutoff endpoints.  Use compact subcharts contained
in larger primitive charts, with the charge functions holomorphic
beyond their closures on the finite normalization.  The relevant
sets are then projections of relatively compact semianalytic sets.
This keeps subanalytic finiteness valid at chart boundaries and at
branch points; infinitely many intersections cannot accumulate at
an unexamined open-chart boundary.

At an unramified point, \(dZ_\gamma=\xi_i-\xi_j\ne0\).  Thus
each carrier is smooth, and its action \(A\) is strictly increasing
in its forward direction.

Two positive charges with the same ordered endpoints have the same
value: their difference is an integral period on the line
\(e^{i\theta}\mathbb R\), so (5) makes it zero.  Their holomorphic germs
are consequently the same.  Identify such labels, even when their
relative homotopy classes differ by a zero-period cycle.  They define
the same rank-one transport map in the local system used below.
Oppositely oriented roots cannot meet positively.

By Section 2, noncommuting distinct carriers have only transverse
intersections away from the branch points.  Their intersection sets
are zero-dimensional relatively compact subanalytic sets and are
therefore finite.  Commuting carriers may coincide on arcs; group
their commuting factors on those arcs.  Their other intersections,
tangencies, and endpoints have a finite subanalytic stratification.
Adding the finitely many primitive-chart boundaries gives a finite
graph of labeled arcs and event points.

The graph retains actual charge labels and action values.  It is not
a cell-adjacency graph of the base: an irrational flow can revisit a
cell, and no acyclicity statement about such a coarse graph is used.

## 4. What happens in small branch disks

For the fixed finite carrier list, shrink pairwise disjoint branch
disks.  A charge with nonzero value at a branch point has nonzero
rotated imaginary part there, by the choice of angle, so its carrier
avoids a smaller disk.

Charges vanishing at the branch point require a separate argument.
They cannot all be removed by choosing an angle.  On the local
normalization write a nonzero such function as
\[
 Z(w)=c w^m(1+O(w)),\qquad c\ne0.
\]
Its positive carrier consists of finitely many analytic or Puiseux
arcs emanating from the center.  On each such arc the base radius is
strictly increasing with the positive action, after shrinking.
This follows by inverting the displayed expression:
\(w\) is a convergent Puiseux function of \(A^{1/m}\) with nonzero
leading coefficient, and its radial derivative has positive leading
term.  Thus these arcs point out through the boundary of a sufficiently
small disk.  There are only finitely many such germs.

Any two noncommuting zero-action germs have no intersection in a
sufficiently small punctured disk.  Otherwise their analytic
intersection germ would contain an arc; that would contradict the
transversality proved in Section 2.  The remaining coincident germs
commute.

The actual initial sheaf on this disk is the direct sum of its Airy
double blocks and its ordinary graph blocks.  Give coefficient one
to each of the three outgoing Airy primary germs of each double block,
using the dual-cohomology Picard--Lefschetz maps.  Give coefficient
zero to every other candidate zero-action germ.  There is no
noncommuting interaction in the punctured disk, and all these germs
point outward, so these prescriptions are compatible with the actual
local cohomology model.

This conclusion also follows intrinsically from small-mass
localization.  A sufficiently small positive tree rooted near the
branch lies in one source ball.  A simple ramification ball contains
only the two local sheet labels.  The only possible nontrivial
composable join would use their opposite roots, which (5) forbids.
Thus such a tree is an Airy primary.  Distinct source balls cannot be
joined by a local zero-input tree.

In particular, at this fixed mass cutoff the actual nonzero network
has just the local Airy primaries in sufficiently small branch disks.
The entire candidate arrangement can have additional zero-coefficient
germs there; we do not claim it is empty off the primaries.

For later control, outside the smaller branch disks there is a
positive lower bound \(\epsilon_M\) for the mass of any nonzero
tree.  Indeed, its root is a positive distance from every branch
point, whereas the diameter of a small tree tends uniformly to zero.
Such a tree would have no branch leaf, a contradiction.

## 5. Finite factorization at an arbitrary multiple joint

The following elementary lemma supplies the coefficients at every
event point, including a simultaneous alignment of more than three
sheets.

At a point with positive root charges, the endpoint lemma supplies
potentials \(q_i\) such that every allowed arrow \(j\to i\) has
action \(q_i-q_j>0\).  Order vertices by these potentials and take
the transitive closure of the allowed roots.  Its matrix algebra
\(N\) is strictly triangular and \(N^r=0\).

For each allowed root there is one smooth local carrier through the
point, with one incoming half and one outgoing half.  Allow a
coefficient zero when a half is absent from the nonzero network.
Place their factors in their actual cyclic order on a small circle
around the point.  An incoming half contributes the inverse factor;
an outgoing half contributes its factor.  Coincident halves commute,
so their internal order is irrelevant.

**Joint factorization lemma.** Given all incoming coefficients, there
is a unique assignment of outgoing coefficients for which the product
around that circle is the identity.  The outgoing coefficients are
polynomials in the incoming ones.

**Proof.** Relabel the vertices so the allowed entries are upper
triangular.  Use a fixed integral endpoint calibration to remove the
monomial weights \(t^{n_{ij}}\); the endpoint lemma gives
\(n_{ij}=\nu_i-\nu_j\), so this is conjugation by a diagonal matrix.
Proceed by increasing \(j-i\).  In matrix entry \((i,j)\), the
outgoing variable for that root occurs exactly once, with coefficient
one, and the incoming coefficient occurs once with the opposite sign.
Every remaining term is a product along a path of shorter roots.
Those variables have already been determined.  Solving this equation
gives the unique outgoing coefficient.  A disallowed entry stays zero
because the allowed root set is transitive.  Restoring the diagonal
calibration gives the weighted statement. \(\square\)

Every non-linear term for a root of action \(a\) uses composable
positive roots whose actions add to \(a\); each of these actions is
strictly smaller than \(a\).  Its matrix monomial is precisely the
concatenation of their integral path classes.  Thus this factorization
has both the required action bookkeeping and a finite-tree
interpretation, without defining its coefficients by tree counting.

This is the cyclic-boundary version of the triangular factorization
in finite_block_stokes_factorization.md.  It does not require all
incoming directions to lie in one half-plane.  All higher simultaneous
alignments are handled by the same finite recursion.

## 6. Defining the global coefficients by a finite recursion

Work outside the branch disks with the finite graph from Section 3.
Seed the branch-boundary arcs by Section 4.  A candidate arc starting
at a zero-action point away from the branch also receives coefficient
zero: there is no branch leaf there, and small-mass localization
excludes a positive-tree history starting there.  Such a zero-action
root is not included among the positive inputs at another event at
that same point.  Propagate a coefficient along
each oriented regular arc.  At every event use the joint
factorization lemma.  At a commuting event this is simply continuation
of the commuting coefficients.

This system is a finite recursion, rather than a fixed-point equation.
The relevant states are pairs consisting of an event point and a root,
with their actual action values.  Propagation along a nonconstant arc
strictly increases action.  At an event, the outgoing value depends
linearly on the incoming value for that same root and nonlinearly
only on states of strictly smaller action.  The incoming value for
the same root came from an earlier point of strictly smaller action.
There are finitely many states, so these dependencies form a directed
acyclic graph.

Thus all coefficients are determined after finitely many polynomial
operations.  A closed oriented carrier component without an event
cannot be an exception: its single-valued action would be strictly
increasing around a circle.  The uniqueness of action at fixed
ordered endpoints in Section 3 prevents a hidden charge shift on
such a circuit.

Inductively, every nonzero coefficient has a finite tree history.
An initial coefficient has its Airy history; a propagated one extends
that history along its arc; a monomial produced by joint
factorization concatenates finitely many earlier histories.  Zero
length internal edges resolve a multiple joint into binary joins.
This also verifies that every newly required nonzero outgoing carrier
was in the finite candidate list: its history is a finite positive
tree of the stated mass.  At a joint solve the full finite transitive
root algebra, which can include outgoing roots of action greater
than \(M\).  Discard those outputs immediately from the bounded
network; they need not belong to its candidate list and are not
propagated.  Positivity ensures that they cannot occur in a monomial
of total action at most \(M\), so they do not affect any retained
coefficient.  Among the additional formal closure roots of action at
most \(M\), a nonzero outgoing coefficient has the finite history
just described and hence already has a carrier in the candidate
list.  Every other such coefficient is zero.

There is therefore no assumption of finiteness of individual trees
hidden in the construction.  As a separate check, after branch disks
are removed, every side tree used at a nontrivial join costs at least
\(\epsilon_M\).  This bounds the depth of any history by its mass
divided by \(\epsilon_M\); inside the disks there are no nontrivial
joins to evade that bound.

The assignment is unchanged by subdividing arcs or refining charts.
At an artificial subdivision the rule is the identity continuation.
At a joint uniqueness of the cyclic-boundary factorization determines
the same outgoing factors.  Changes of primitive charts conjugate
the matrix equations by the actual diagonal and permutation transport
maps, and hence preserve their unique solutions.

Increasing the mass bound does not change any nonzero coefficient
below the old bound.  New candidate arcs can have zero coefficients
there.  If one acquired a nonzero coefficient there, its finite
history would already belong to the old bounded-mass list.  New
nonlinear dependencies always have greater action than their factors.
The same finite recursive equations therefore give the old values.

## 7. From the network to finite ordinary sheaves

Define a rank-one source local system on \(Y\) by real phase lifts:
\[
 e_a=t^{h_a-h_b}e_b,\qquad h_a-h_b\in\mathbb Z.                 \tag{8}
\]
For a root with charge \(Z_{ij}=e^{i\theta}A\), its parallel transport
has coefficient
\[
 t^{n_{ij}},\qquad n_{ij}=A\cos\theta-h_i+h_j\in\mathbb Z.
\]
Multiply it by the coefficient \(c\in k\) constructed above and use
the wall matrix
\[
 I+c\,t^{n_{ij}}E_{ij}.                                       \tag{9}
\]
Changing phase lifts and sheet labels gives precisely the diagonal
and permutation conjugations used in Section 6.

Its gain in the strict filtration (1) is \(A\cos\theta>0\).
Consequently (9) preserves the whole graph lattice sheaf on a collar
of its wall.  At a joint all the finitely many root gains are
strictly positive, so every factor in its nilpotent root algebra
preserves one fixed graph-lattice model on a small disk.  The
identity boundary product therefore constructs an ordinary sheaf
there, isomorphic to that model.  The same assertion at the branch
uses the actual direct sum of Airy and graph models from Section 4.

Choose increasing mass cutoffs \(M_n\) with
\[
 M_n\cos\theta>n+2.
\]
Use a finite local cover with all real critical phase lifts in a
single interval of width less than one.  Roots discarded beyond
the cutoff, including roots born above it at a joint, have
\[
 n_{ij}\ge n+1.
\]
In any normalized comparison frame their matrices lie in
\(1+t^{n+1}\operatorname{End}_B(V_B)\), so they are the identity
in the constant image group acting on the entire local model
\(L/t^nL\).  This is stronger than acting trivially on a single
flag at a cutoff.

The retained finite graph now gives an ordinary \(B/t^n\)-sheaf
\(F_n\) on \(X\times S^1\): cut the naive sheet lattice quotient
and reglue by (9), use the joint factorization on disks around its
vertices, and use the actual Airy model around the branch values.
There is no terminal holonomy, since the cutoff transition is
identity on a full collar.  Discarding a root born above the
cutoff also leaves the boundary relation unchanged in this exact
constant group.  Indeed its gain exceeds the cutoff, and composition
with another positive root only increases that gain.

These local disk checks are all the consistency checks needed on
a real surface.  They give ordinary descent with no extra singular
support along the artificial walls.  The same path transports and
Airy identifications are used at every order.  Section 6 and the
cutoff estimate give compatible isomorphisms
\[
 F_{n+1}\otimes_{B/t^{n+1}}B/t^n\simeq F_n.                    \tag{10}
\]

## 8. Completion in fixed neighborhoods

One additional point is needed to apply the ordinary-sheaf completion
lemma.  In higher rank, avoiding the terminal cutoff set alone does
not guarantee a flat \(B\)-level low-action model: a joint could
have both inputs below the cutoff and its required output above it.

Fix \(x\in X\).  By (5), each ordered pair of points of
\(\pi^{-1}(x)\) has at most one positive aligned charge, among all
relative integral path classes.  Thus only finitely many positive
action values can occur over \(x\).  Choose a low-action cutoff
larger than all of them and larger than the fixed valuation threshold.
At a branch point there is no positive aligned charge at all, by
Section 2; retain its zero-action Airy germs.

No root required for a joint over \(x\) is omitted by this low cutoff.
After shrinking away from its finite terminal and other event sets,
the low-action presentation is therefore an actual flat
\(B\)-lattice model \(L\) on a fixed disk around \(x\), including its
branch stratum if present.

All its graph-frame root matrices and their inverses are in
\(\operatorname{GL}_r(B)\): positivity of gain and a common phase
window of width less than one imply that their exponents are
nonnegative.  The Airy thimble basis changes are over \(k\).
After absorbing this low presentation, all sufficiently high
remaining maps are therefore in the same constant group
\[
 C^1=1+t\operatorname{End}_B(V_B).
\]
Conjugation by the absorbed \(\operatorname{GL}_r(B)\) gauges
does not lower their valuation.

High walls may intersect low walls in this case.  Refine the finite
presentations at these intersections and transform every transition
by the chosen low chamber gauges.  The unchanged low factors cancel;
the remaining factors are constant elements of \(C^1\).  Exact
finite joint relations give identity products in the constant image
group
\[
 \overline C_n=\operatorname{im}
       \bigl(C^1\longrightarrow\operatorname{Aut}(L/t^nL)\bigr).
\]
Terminal factors are identity in this entire group by the stronger
cutoff estimate.  Near a branch value, each finite-order remote
network avoids a smaller disk, where both presentations are the same
Airy object.  The relative torsor is trivial there.

Hence the relative finite presentation is a locally constant
\(\overline C_n\)-torsor on the whole fixed disk.  Reducing its labels
gives equivariant maps of these torsors as \(n\) decreases.  This
verifies all hypotheses of dense_wall_completion_lemma.md, including
flatness at joints and branch values, in a single fixed neighborhood.

That lemma gives an ordinary completed sheaf \(F\), locally
isomorphic to \(L\).  Its stalks are finite free \(B\)-lattices and
\(F[1/t]\) is an ordinary rank-\(r\) \(K\)-local system.  Its
microsupport and normalized microstalk are those of the graph
and Airy models.  The rank-one normalized microlocal local system
over \(k=\mathbb F_2\) is constant, and the period convention (1)
is preserved.  This proves the theorem.

## 9. Scope

For a disconnected smooth spectral curve apply the construction to
each connected component and take their direct sum.  Positive tree
chains cannot connect different source components.

The curve argument uses two features absent from the present general
surface argument: the branch values are finitely many points that a
generic angle avoids at positive action, and bounded-action carriers
have a finite graph of event points.  The conclusion here does not
assert a construction for arbitrary branch divisors on complex
surfaces, or for non-simple ramification without additional local
input.
