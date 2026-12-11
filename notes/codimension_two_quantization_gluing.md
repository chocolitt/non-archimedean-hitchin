# Gluing clean quantizations across codimension two

Date: 2026-09-05.

This note separates two extension statements. Holonomic **Laurent
objects** have a Hartogs uniqueness theorem across codimension two in
their support. Good **integral lattices** require a further argument.
For locally irreducible rank-one supports, a fixed lattice away from
the deleted locus and local pure lattices suffice. No Cohen–Macaulay
symbol or pointwise index formula is needed.

## 1. Conventions

Let \(P\) be a complex symplectic manifold, let \(\mathcal A\) be a
fixed DQ algebra with central parameter \(h\), and put
\(\mathcal W=\mathcal A[h^{-1}]\). In the application,
\(P=T^*X\) and \(\mathcal A\) is the **untwisted** cotangent WKB
algebra of nonpositive order, completed formally in \(h\).

A lattice in a coherent \(\mathcal W\)-module \(\mathcal M\) means
a coherent \(\mathcal A\)-submodule \(N\subset\mathcal M\) with
\(N[h^{-1}]=\mathcal M\). It is automatically \(h\)-torsion-free.
Its symbol is \(N/hN\).

Let \(Y\subset P\) be a closed reduced Lagrangian analytic subset,
let \(Z\subset Y\) be closed analytic with
\(\operatorname{codim}_Y Z\geq2\), and put
\(P^\circ=P\setminus Z\), \(Y^\circ=Y\setminus Z\), with
inclusion \(j:P^\circ\hookrightarrow P\).

All isomorphisms and lattices below belong to this same algebra, or to
an explicitly fixed algebroid with its integral form. A Laurent
untwisting with unspecified compatibility with the order-zero algebra
is not implicitly an integral untwisting.

## 2. Laurent objects: local existence implies global extension

**Proposition.** Let \(\mathcal M^\circ\) be a global holonomic
\(\mathcal W|_{P^\circ}\)-module supported in \(Y^\circ\).
Suppose every point of \(Z\) has a neighborhood \(V_i\) and a
holonomic \(\mathcal W|_{V_i}\)-module \(\mathcal M_i\), supported
in \(Y\cap V_i\), together with an isomorphism
\[
\alpha_i:\mathcal M_i|_{V_i\setminus Z}
\xrightarrow{\sim}\mathcal M^\circ|_{V_i\setminus Z}.
\]
Then these objects extend uniquely to a global holonomic module
\(\mathcal M\) supported in \(Y\). As a sheaf,
\(\mathcal M=j_*\mathcal M^\circ\).

There is no generic-rank, irreducibility, or lattice assumption in this
proposition.

**Source and proof.** [Petit, Lemma 2.20](https://orbilu.uni.lu/bitstream/10993/19310/1/codim3v36arxiv.pdf)
gives
\[
\mathcal H^q_Z(\mathcal H)=0
\qquad(q<\operatorname{codim}_Y Z)
\]
for a holonomic Laurent DQ module \(\mathcal H\) supported in
\(Y\). The local-cohomology triangle therefore gives
\(\mathcal H\simeq j_*j^{-1}\mathcal H\). Restriction is fully
faithful: morphisms on the complement extend by \(j_*\).

On \(V_i\cap V_k\), the map
\(\alpha_i^{-1}\alpha_k\) consequently has a unique extension
\(\phi_{ik}:\mathcal M_k\to\mathcal M_i\). Its inverse extends
as well, so it is an isomorphism. On a triple overlap,
\(\phi_{ik}\phi_{k\ell}\) and \(\phi_{i\ell}\) agree away from
\(Z\); faithfulness makes them equal everywhere. Thus the cocycle
condition holds, and ordinary module descent glues the objects.
Coherence and holonomicity are local. The same argument proves
uniqueness with the specified identification on \(P^\circ\).
\(\square\)

The microdifferential version is stated explicitly in
[Kashiwara–Vilonen, introduction (1.3), and Section 2, equation (2.8)](https://annals.math.princeton.edu/wp-content/uploads/annals-v180-n2-p04-p.pdf).
Their codimension-three theorem supplies **existence** in codimension
at least three. At codimension two, the proposition above still
requires local existence; only uniqueness and gluing are automatic.

For a fixed smooth or codimension-one object, the groupoid of its clean
extensions across \(Z\), with the restriction identification included,
is therefore either empty or equivalent to a point. There is no new
singular gerbe obstruction after local existence and the global
complement object have been supplied.

## 3. Integral lattices in the locally irreducible rank-one case

We use the elementary
[pure rank-one lattice lemma](regular_holonomic_cm_lattice_audit.md#2-uniqueness-of-lattices-with-pure-rank-one-symbols):
two lattices in the same Laurent module whose symbols are torsion-free
rank-one modules on the same reduced irreducible germ differ by one
power of \(h\). Here is the proof. Finite generation makes the lattices
commensurable, and \(h\)-adic separatedness gives a least integer
\(a\) such that \(P=h^aN'\subset N\). The induced symbol map
\(P/hP\to N/hN\) is nonzero, since otherwise division by \(h\)
would contradict the minimal choice. It is generically nonzero by
torsion-freeness of the target, and hence injective by rank one and
torsion-freeness of the source. For \(Q=N/P\), the reduction exact
sequence identifies \(Q[h]\) with the kernel of this symbol map.
Thus \(Q\) is both \(h\)-torsion-free and killed by a power of
\(h\), so \(Q=0\). This statement concerns integral lattices and
is distinct from Laurent Hartogs full faithfulness.

**Theorem.** Assume the hypotheses of Section 2. Suppose additionally:

1. \(Y\) is locally irreducible;
2. \(\mathcal M^\circ\) has a specified global lattice
   \(N^\circ\), with torsion-free rank-one symbol over
   \(\mathcal O_{Y^\circ}\);
3. each local extension \(\mathcal M_i\) has a lattice \(N_i\)
   whose symbol is torsion-free rank one over
   \(\mathcal O_{Y\cap V_i}\).

Then the global Laurent extension \(\mathcal M\) has a global
coherent \(h\)-flat lattice \(N\) extending the specified
\(N^\circ\). Its symbol is torsion-free rank one. No CM assumption
is required.

**Proof.** Use the isomorphisms from Section 2 to regard all \(N_i\)
as submodules of the same \(\mathcal M\). Shrink \(V_i\) so that
the support \((Y\cap V_i)\setminus Z\) is connected. This is
possible for a locally irreducible analytic germ after deleting a
proper analytic subset of codimension at least two.

On this complement, the lattice lemma gives
\[
N_i=h^{a_i}N^\circ
\]
locally. The exponent is unique, hence locally constant; connectedness
makes \(a_i\) a single integer. Replace \(N_i\) by
\(h^{-a_i}N_i\). It now equals \(N^\circ\) on the entire punctured
neighborhood.

On overlaps, the adjusted lattices have the same restriction to
\(P^\circ\). At each point of the overlap the lattice lemma again
says they differ by a power of \(h\). That power is zero, since they
agree on the dense complement. They are consequently **equal as
subsheaves** of \(\mathcal M\). These equalities give their triple
overlap compatibility directly. They glue with \(N^\circ\) to the
claimed coherent lattice. Coherence, \(h\)-flatness, and the symbol
properties are all local. \(\square\)

In particular this applies when \(Y\) has isolated singularities and
\(Z=Y\setminus Y^{\mathrm{reg}}\). Local clean regular
microdifferential extensions supply the required local pure lattices
through the canonical-lattice theorem and the contactification/WKB
construction already checked in our notes. The torsion-free rank-one
symbol statement is [Neto–Silva, Theorem 2.7](https://msp.org/pjm/2002/207-2/pjm-v207-n2-p11-p.pdf).

The same theorem works with codimension-one singular strata included
in \(Y^\circ\): smoothness of \(Y^\circ\) is not used. Its full
quantization and integral lattice must then already be fixed there.

## 4. Consequence for a projective spectral surface

**Corollary.** Let \(X\) be a smooth projective complex surface, and
let \(Y\subset T^*X\) be compact, reduced, locally irreducible and
finite over \(X\). If the untwisted quantization and lattice data in
Section 3 exist, put \(F=N/hN\) for the lattice constructed there.
Then \(F\) is Cohen--Macaulay, and its original pushforward
\(E_0=\pi_*F\), with its original Higgs field, is a polystable Higgs
vector bundle with rational Chern classes zero. It therefore realizes
\([Y]\) by a semisimple complex local system on \(X\). If \(Y\)
is connected, \(E_0\) is stable for every polarization.

**Proof.** First assume \(X\) and \(Y\) are connected. A reduced
locally irreducible analytic space has disjoint irreducible components;
connectedness therefore makes \(Y\) integral. Its finite projection
dominates \(X\), and torsion-freeness of \(F\) over \(Y\) implies
torsion-freeness of \(E_0\) over \(X\).

Section 3 supplies an actual global coherent lattice for the untwisted
cotangent algebra. The finite-projection equivalence sends it to a
coherent \(h\)-flat sheaf \(\mathscr N\) on
\(X^{\mathrm{an}}[[h]]\), with an integrable \(h\)-connection and
central fiber exactly \(E_0\). Formal GAGA algebraizes this family.
After inverting \(h\), division of the connection by \(h\) gives a
flat vector bundle. Proper flatness consequently gives
\[
 \chi(X,E_0\otimes L)=r\chi(X,L)
 \qquad\text{for every line bundle }L\text{ on }X.
\]
The precise argument, including spreading the generic flat bundle from
\(\mathbf C((h))\) to a complex fiber, is in
[the integral-case bridge, Section 1](global_dq_lattice_higgs_bridge.md#1-the-algebraic-statement).
Riemann--Roch for all line-bundle twists shows that \(c_1(E_0)\)
is numerically trivial. Hodge index makes it zero in rational
cohomology; the displayed identity with \(L=\mathcal O_X\) then
gives \(\int_Xc_2(E_0)=0\).

The generic Higgs module \(E_0\otimes\mathbf C(X)\) is a
one-dimensional vector space over the field \(\mathbf C(Y)\).
The spectral algebra generated by the Higgs operators is that field,
so there is no nonzero invariant subspace of smaller rank. Hence
\(E_0\) is Higgs stable for every polarization. Its Higgs field
extends by Hartogs to the vector bundle \(E=E_0^{**}\), which is
stable for the same reason. The quotient \(Q=E/E_0\) has finite
length, and
\[
 c_1(E)=0,\qquad
 \int_X c_2(E)=-\operatorname{length}Q.
\]
The Higgs Bogomolov inequality gives \(\int_Xc_2(E)\geq0\).
Thus \(Q=0\): the original \(E_0\) is already locally free.
For a finite map to a smooth surface, a module whose pushforward is
locally free is Cohen--Macaulay. Indeed, a regular system of parameters
on \(X\) is a regular sequence on the pushforward, and remains so
after localization at each point of \(Y\). Therefore \(F\) is CM.
Nonabelian Hodge theory applied to this original Higgs bundle finishes
the connected case. The analytic inputs are
[Simpson's Higgs Bogomolov and nonabelian Hodge theorems](https://numdam.org/item/PMIHES_1992__75__5_0/).

In general, the finitely many connected components of \(Y\) are
disjoint integral surfaces. The quantization and its lattice split
over these components, so the preceding argument applies separately
to each summand over the appropriate connected component of \(X\).
Their direct sum is polystable with rational Chern classes zero.
\(\square\)

In this pure rank-one, locally irreducible setting, the global argument
therefore proves CM for the initial symbol; no lattice modification or
change of spectral sheaf is necessary. It still does not establish a
pointwise formula \(d_y=0\) without the corresponding local index
comparison. For arbitrary spectral multiplicities or intersecting
components, the
[semistable-reduction bridge](dq_semistable_reduction_arbitrary_cycles.md)
remains the more general realization statement and may change the
central spectral sheaf. Arithmetic applications of either statement
still require an actual complex quantization with the stated
coefficient comparison, untwisting, and integral lattice.

## 5. What supplies a smooth integral lattice?

One sufficient package is a reference simple quantization on
\(Y^{\mathrm{reg}}\) with an actual order-zero lattice, tensor a
complex rank-one local system, with the half-form untwisting performed
at order zero. Tensoring by its locally constant complex transition
scalars preserves the reference lattice. More generally, monodromy in
\(\mathbf C[[h]]^\times\) preserves such a lattice.

[D'Agnolo–Schapira, Theorem 6.1 and equation (6.1)](https://arxiv.org/pdf/math/0506064)
construct the half-form-normalized simple objects using order-zero
transition operators with invertible leading symbols. Those
transitions also glue the generated order-zero lattices. Their
Theorem 9.1 passes this construction to WKB modules. This provides the
smooth reference when the comparison and untwisting identify the
given smooth object with precisely that model and its complex local
system. It is stronger than merely knowing an unspecified Laurent
object is abstractly simple.

There is also a direct global microdifferential hypothesis:
[Kashiwara–Vilonen, Theorem 2.3](https://annals.math.princeton.edu/wp-content/uploads/annals-v180-n2-p04-p.pdf)
states that a global regular holonomic \(\mathcal E\)-module has a
global invariant \(\mathcal E(0)\)-lattice. If the object already
lives on a global contactification whose lifted support maps
isomorphically to \(Y\), and the centralizer construction and
order-zero untwisting descend to the chosen cotangent algebra, its
completed lattice pushes forward to the needed global WKB lattice.
The global contact lift and order-zero descent must be supplied; they
are not consequences of an arbitrary Laurent WKB presentation.

## 6. Limits: arbitrary Laurent objects and multiplicities

Regularity of a Laurent WKB object alone does not guarantee a global
lattice. For example, let \(X\) be a projective surface with an
elliptic-curve factor. On its zero section take a rank-one
\(\mathbf C((h))\)-local system sending one fundamental-group
generator to \(h\) and the others to \(1\), and tensor it with the
standard simple zero-section WKB module. It is a global locally
regular simple Laurent object over the untwisted algebra. The
classification by coefficient local systems is
[D'Agnolo–Schapira, Corollary 9.2](https://arxiv.org/pdf/math/0506064).

It cannot have a global coherent lattice. Such a lattice would push
forward to a rank-one formal \(h\)-connection; its total-space double
dual would be a formal line bundle, since the local total-space rings
are regular and factorial. The dual connection is defined by
\((\nabla_D\varphi)(m)=hD(\varphi(m))-\varphi(\nabla_Dm)\);
applying this twice gives an integrable connection on the double dual,
agreeing with the original one after inverting \(h\). Its central
Higgs field is generically zero, because the characteristic support is
the zero section, and is therefore zero everywhere. Dividing the
connection by \(h\) then gives a formal flat connection whose
monodromy preserves a \(\mathbf C[[h]]\)-line. Its monodromy
therefore has valuation zero, contradicting the value \(h\).
This example does **not** come from a complex local system by the
fixed scalar-extension normalization in Section 5.

For arbitrary \(Y\) and arbitrary generic multiplicities, Section 2
still glues Laurent objects after a full object on the complement of
codimension two has been fixed. It also applies to reducible supports.
The rank-one and local-irreducibility assumptions occur only in the
automatic integral-lattice matching in Section 3.

Without those assumptions, local existence of some lattice does not
identify it with a prescribed complement lattice: several relative
\(h\)-positions or filtrations can occur. A sufficient replacement is
to supply local lattices **extending the specified complement
lattice**, with compatible integral transition isomorphisms. Once
those glue to a global lattice, the arbitrary-cycle realization
proposition applies with all multiplicities. This note does not claim
automatic lattice matching in that greater generality.

Finally, if codimension-one singular strata have not been supplied,
even the Laurent gluing problem contains additional data. The
discussion preceding [Kashiwara–Vilonen, Theorem 1.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v180-n2-p04-p.pdf)
explicitly separates smooth twisted local systems from
Picard–Lefschetz gluing along codimension one. Trivializing the smooth
half-form gerbe does not supply those data or prove local extension
across codimension two.
