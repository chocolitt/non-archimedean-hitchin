# Direct construction after inverting the period parameter

This note separates the direct local-system problem from the lattice
problem. Throughout, \(k=\mathbf F_2\), \(B=k[[t]]\), and
\(K=k((t))\). The geometric data are a compact smooth holomorphic
Lagrangian \(Y\subset T^*X\), finite of degree \(r\) over \(X\), and a
circle-valued primitive \(\phi:Y\to\mathbb R/\mathbb Z\) of
\(\operatorname{Re}(\lambda|_Y)\).

## 1. Which local-system problem retains the geometry?

A rank-\(r\) local system on \(X_{\mathbb R}\times S^1\) whose circle
monodromy is \(tI_r\) is equivalent to a representation

\[
\rho:\pi_1(X)\longrightarrow\mathrm{GL}_r(K).
\]

The product representation is \((\gamma,n)\mapsto t^n\rho(\gamma)\).
Thus the circle factor adds no relation beyond centrality, already
satisfied by scalar multiplication. Taking \(\rho=1\) constructs such
a local system, but carries no information about \(Y\).

The geometrically meaningful direct problem is to construct \(\rho\)
whose pluriharmonic norm has differential spectrum \(Y\), with the
specified real action and phase normalization. Equivalently, one could
produce transport maps together with local norm functions satisfying
the prescribed spectral differential and prove that they agree on
overlaps. The latter condition still remembers geometric information
that an abstract local system forgets.

## 2. Induction across a branch does not become unramified over \(K\)

Let \(X^\circ\) be the complement of the branch divisor. The integral
class \([d\phi]\) gives a rank-one local system on \(Y\): its character
is

\[
\chi(\gamma)=t^{-\int_\gamma d\phi}.
\]

This sign matches the convention \(a=s-\phi\), with positive circle
monodromy \(t\). Reversing the circle orientation swaps the sign.

Its direct image is a rank-\(r\) local system on \(X^\circ\).
At a simple ramification point, use the transverse model
\(z=w^2\). The rank-one system is trivial on the small \(w\)-disk.
The monodromy of its direct image around \(z=0\), on the two involved
sheets, is

\[
P=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]

An extension as a local system over the disk requires this meridian
monodromy to be the identity. In characteristic two,

\[
P-I=\begin{pmatrix}1&1\\1&1\end{pmatrix}\ne0,
\qquad (P-I)^2=0.
\]

It is therefore unipotent but nontrivial. Scalar extension from \(B\)
to \(K\), or conjugation, cannot change this conclusion.

Passing to inertia invariants or coinvariants produces a one-dimensional
space from this two-dimensional block. More generally, on a regular
permutation representation, quotienting by the relations identifying
an inertia orbit replaces the orbit by a single basis vector. This
kills ramification by discarding dimensions. An infinite regular
representation does not solve the required finite-rank problem.

Global semisimplification is not a general replacement for those
quotients: an irreducible representation in characteristic two can
contain nontrivial unipotent elements of order two. For example, the
natural two-dimensional representation of
\(\mathrm{GL}_2(\mathbf F_2)\cong S_3\) is irreducible over
\(\mathbf F_2\), and a transposition acts by \(P\).

## 3. A genuine local repair: three detours cancel the permutation

The failure of bare induction is locally repairable without changing
rank. Over \(K\), put

\[
U(a)=\begin{pmatrix}1&a\\0&1\end{pmatrix},\qquad
V(b)=\begin{pmatrix}1&0\\b&1\end{pmatrix}.
\]

For every \(a\in K^\times\), direct multiplication gives

\[
U(a)V(a^{-1})U(a)
=\begin{pmatrix}0&a\\a^{-1}&0\end{pmatrix}=:P_a,
\qquad P_a^2=I.
\tag{1}
\]

In particular, \(U(1)V(1)U(1)P=I\). Taking three cuts issuing from the
branch and inserting these three transition maps cancels the original
sheet permutation. This constructs flat transport across the local
branch. The transition maps change the transport; they are not a
change of basis of the original induced system on the punctured disk.

This is a concrete advantage of first working over \(K\): both \(a\)
and \(a^{-1}\) are available. It is not a global construction by itself.
For a network of cuts one must also verify homotopy invariance at
intersections and around every global relation. If infinitely many
detours enter a transport coefficient, their sum must converge in
\(K\). Forgetting a chosen lattice does not make a divergent formal
sum meaningful. Prescribing the harmonic spectrum further constrains
the valuations of the transition coefficients.

## 4. A precise constructive network theorem and its coefficient scope

[Kineider–Rogozinnikov, *On partial abelianization of framed local
systems*](https://link.springer.com/article/10.1007/s00208-025-03093-x),
Theorem 2.1, constructs a homotopy-invariant map between integral
twisted path algebras. Its input is a punctured oriented real surface,
an ideal triangulation, and the adapted branched double cover and
network. Ordinary lifts are supplemented by detours. Proposition 3.9
evaluates this map in a rank-one local system to produce rank-two
transport; Theorem 3.1 proves the corresponding abelianization
bijection.

The coefficient qualification matters: despite the abstract's broad
ring language, Section 3 assumes a finite-dimensional real algebra.
Nevertheless the integral path-algebra map itself can be evaluated
over \(K\). Its defining tangent-circle relation becomes trivial in
characteristic two, so this evaluation descends to ordinary local
systems. This is an algebraic application of the displayed integral
construction, rather than the literal coefficient scope of Theorem
3.1.

The theorem does not construct a network subordinate to an arbitrary
given compact holomorphic spectral surface. Its base has real
dimension two. Nor does an arbitrary topological network enforce a
prescribed harmonic spectrum.

## 5. Equal-characteristic harmonic theory goes from representations to spectral data

[Deng–Mese, *Existence and unicity of pluriharmonic maps to Euclidean
buildings and applications*](https://ydeng.perso.math.cnrs.fr/harmonic2.pdf),
Theorem A, starts with a Zariski-dense representation into a reductive
group over a nonarchimedean local field and produces an equivariant
pluriharmonic map to its enlarged Bruhat–Tits building. Thus it includes
\(K=\mathbf F_2((t))\). Theorem C associates multivalued holomorphic
one-forms to this map and proves that they are independent of its
choice. Theorem B gives local uniqueness up to apartment translation
on a full-measure open set; the paper does not assert unconditional
global uniqueness of the map.

Consequently, this source supports the direction

\[
\rho\quad\longmapsto\quad
\text{pluriharmonic norm}\quad\longmapsto\quad
\text{spectral differentials}.
\]

It supplies neither a representation from a prescribed \(Y\) nor a
canonical normalization recovering its chosen circle primitive.

## 6. The inverse question is explicit even for closed curves

[Chen–He, *On the non-Archimedean Hitchin map for
\(\mathrm{SL}_2(F)\)*](https://arxiv.org/pdf/2511.03469),
Question 1.4, asks whether every Jenkins–Strebel quadratic differential
on a closed Riemann surface comes from such a representation, even
allowing \(F\) to vary, and asks for the image when \(F\) is fixed.
Theorem 1.2 proves containment of that image in the Jenkins–Strebel
locus. Section 2.3 explicitly assumes characteristic zero, so this is
not a claimed theorem or open-problem equivalence for our
characteristic-two setting.

In particular, this illustrative inverse question does not establish
that changing coefficients to characteristic two for our
already-\(\mathbf Q_2\)-realized spectral \(Y\) is an open problem,
or that no direct construction for that special situation is known.

The condition in our problem is compatible with the necessary
foliation condition on a curve: regular level sets of the circle
primitive on its compact spectral cover are compact one-manifolds.
Their projections give closed nonsingular trajectories, away from
the finitely many critical levels. This observation supplies the
necessary foliation property, not a representation with that Hopf
differential.

This makes the proposed harmonic-norm route precise: it would solve
an inverse spectral problem first. The forward harmonic-map theorem
cannot be used as its proof.

## 7. Positive global case and remaining construction

When \(\pi:Y\to X\) is étale, the character \(\chi\) in Section 2
has an ordinary induced rank-\(r\) representation on \(X\). Local
primitives of \(\operatorname{Re}(\lambda|_Y)\) give the apartment
coordinates of a diagonal norm; deck transformations permute the
coordinates and translate them by the integral periods. This is the
expected elementary construction. Multiplying by the circle character
gives its product with time monodromy \(t\).

For ramified \(Y\), equation (1) proves that branch cancellation is
possible locally over \(K\). The missing global datum in this direct
approach is a coherent set of detour corrections whose transport is
homotopy invariant and whose valuation data recover the prescribed
spectral differential. The sources checked here do not give that datum
for arbitrary compact finite holomorphic \(Y\) of complex dimension
two. This is a limitation of the proposed construction and these
theorems, not a nonexistence assertion.
