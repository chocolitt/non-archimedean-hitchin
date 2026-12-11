# Stratified and relative obstructions to lifting a spectral microsheaf

Date: 5 September 2026.

This note gives a reduction that allows singular curves and arbitrary
generic microranks on a spectral surface. Its sheaf-theoretic statements
are proved below. Interpreting the resulting groups as coefficient-lifting
obstructions requires an integral deformation model of the same
microlocal category; that additional input is stated explicitly. No
arithmetic lifting or unrestricted spectral-realization theorem is claimed.

## 1. The hypotheses on the full endomorphism complex

Let \(Y\) be a reduced complex Lagrangian surface, let
\(S=Y\setminus Y^{\mathrm{reg}}\), and write
\[
 j:U=Y^{\mathrm{reg}}\hookrightarrow Y,
 \qquad i:S\hookrightarrow Y.
\]
Let \(k\) be a field, possibly of positive characteristic. Let
\(\mathcal F\) be a perverse complex-constructible microsheaf, and denote
its internal **derived** endomorphism complex on \(Y\) by
\[
 K=\underline{R\operatorname{Hom}}_{\mu sh}(\mathcal F,\mathcal F).
\]
Assume that this is bounded and constructible, and that
\[
 K[2]\in\operatorname{Perv}(Y,k),\qquad
 K|_U\simeq\underline{\operatorname{End}}(L)[0],\qquad
 \mathcal H^q(K)=0\quad(q<0).
 \tag{1}
\]
Here \(L\) is the microlocal local system on the smooth locus. Its ranks
may differ between components. Twists are allowed, provided its
endomorphism local system is defined. The last condition follows from
working locally in the perverse heart, with the appropriate mapping
comparison; it is included in (1) to specify exactly what is used.

The Hom-perversity input is available in the setting of
[Cote--Kuo--Nadler--Shende, Theorem 1.6 and Section 6.3](https://arxiv.org/html/2209.12998v3).
The exactness, complex scaling, and invariant-category hypotheses in that
symplectic theorem must be checked, or replaced by a verified
contactification and descent comparison. Merely having a real microsheaf
from a building map is not an assertion of (1). In this note,
"complex-constructible" describes the geometric category, not the
coefficient field.

The [real-contact comparison](real_contact_symplectic_same_category_comparison.md)
now checks the same-category hypothesis directly in CKNS's actual
Liouville-null, weight-one setting: Definition 4.25 identifies its
underlying real category with the height-zero Legendrian category,
and the concluding Hom in Theorem 1.6 is the Euclidean internal Hom.
Combined with the [local lifting theorem](ext_two_vanishing_microlocal_germ_lifting.md),
the absolute local vanishing below therefore gives effective clean
Witt lifts in that setting. An arbitrary nonconic spectral graph
still requires its own perverse-Hom comparison.

Set \(\mathcal A^q=\mathcal H^q(K)\). A local self-Ext group means
\(H^q(K_y)\), in the bounded constructible microlocal germ category.
It is not silently replaced by an Ext group of a larger ordinary-sheaf
representative or of a chosen incidence diagram.

## 2. Absolute local obstructions are concentrated at points

**Proposition.** Under (1), the only possible cohomology sheaves of
\(K\) are \(\mathcal A^0,\mathcal A^1,\mathcal A^2\), and
\[
 \operatorname{Supp}\mathcal A^1\subseteq S,\qquad
 \dim_{\mathbf C}\operatorname{Supp}\mathcal A^2\leq0.
 \tag{2}
\]
In particular, if \(Y\) is compact, the group \(H^2(K_y)\) vanishes
outside a finite set, including at general points of every singular
curve. No normality, embedding-dimension, or rank-one assumption is used.

**Proof.** The support inequalities for the perverse sheaf \(P=K[2]\)
give
\[
 \dim_{\mathbf C}\operatorname{Supp}\mathcal H^{q-2}(P)
 \leq 2-q.
\]
Since \(\mathcal H^{q-2}(P)=\mathcal A^q\), this proves vanishing
for \(q>2\) and the dimension bound for \(q=2\). Restriction to
\(U\) in (1) shows that all positive-degree sheaves are supported on
\(S\). Negative degrees vanish by (1). A zero-dimensional closed
constructible support is finite on a compact complex analytic space.
\(\square\)

This is a bound on the obstruction **space**, conditional on the
deformation comparison in Section 5. It does not say that the finitely
many remaining spaces vanish, or that arbitrary global objects lift.

Indeed the hypercohomology spectral sequence is
\[
 E_2^{a,b}=H^a(Y,\mathcal A^b)
 \Longrightarrow H^{a+b}(Y,K).
 \tag{3}
\]
Consequently global second self-Ext has a filtration whose graded pieces
are subquotients of
\[
 H^2(Y,\mathcal A^0),\qquad
 H^1(Y,\mathcal A^1),\qquad
 H^0(Y,\mathcal A^2).
 \tag{4}
\]
No splitting or degeneration of (3) is asserted. The middle term allows
global obstruction even when all local second self-Ext groups vanish.

## 3. Holding the smooth lift fixed changes the obstruction complex

For a relative lifting problem, fix an actual coefficient lift of
\(\mathcal F|_U\), including its restriction identifications. The
relevant endomorphism fiber is
\[
 \operatorname{fib}\bigl(R\Gamma(Y,K)\longrightarrow
                         R\Gamma(U,K|_U)\bigr)
 \simeq R\Gamma_S(Y,K).
 \tag{5}
\]
This follows from the recollement triangle
\[
 J:=i_*i^!K\longrightarrow K\longrightarrow Rj_*j^*K
 \xrightarrow{+1}.
 \tag{6}
\]
The deformation interpretation of (5) is conditional as in Section 5;
the displayed identification itself is an ordinary sheaf identity.

Put \(\mathcal Q^q=\mathcal H^q(J)\).

**Proposition.** Under (1),
\[
 J\in D^{\geq1}(Y,k),\qquad
 H^1_S(Y,K)\simeq H^0(Y,\mathcal Q^1),
 \tag{7}
\]
and there is an exact sequence
\[
 0\longrightarrow H^1(Y,\mathcal Q^1)
 \longrightarrow H^2_S(Y,K)
 \longrightarrow H^0(Y,\mathcal Q^2)
 \xrightarrow{d_2}H^2(Y,\mathcal Q^1).
 \tag{8}
\]

**Proof.** For a closed inclusion, \(i^!\) preserves the nonnegative
part of the perverse t-structure. Hence \(i^!P\in{}^pD^{\geq0}(S)\).
Since \(\dim_{\mathbf C}S\leq1\), this implies
\(i^!P\in D^{\geq-1}(S)\). Shifting by \([-2]\), and using
exactness of \(i_*\) for ordinary sheaves, gives the first assertion
of (7). The hypercohomology spectral sequence for \(J\), now with no
rows below degree one, gives the second assertion and the low-degree
exact sequence (8). \(\square\)

Unlike \(\mathcal A^2\), the sheaf \(\mathcal Q^2\) can be
supported along curves. For example, at a point \(y\) of a singular
curve outside \(\operatorname{Supp}\mathcal A^2\), (6) gives
\[
 \mathcal Q^2_y\simeq
 \operatorname{coker}\!\left(
 H^1(K_y)\longrightarrow
 H^1\bigl((Rj_*\underline{\operatorname{End}}L)_y\bigr)
 \right).
 \tag{9}
\]
Thus the absolute vanishing in (2) does not prove the relative vanishing
required to extend a previously specified smooth lift.

There is a sharper conclusion if \(P=K[2]\) comes with a specified
Verdier self-duality \(D_Y P\simeq P\), where \(D_Y\) denotes
Verdier duality over \(k\). This is an additional hypothesis here.
Let \(C\) be a smooth open part of a curve component of \(S\),
chosen so that all the cohomology sheaves under consideration are local
systems on \(C\) and \(\mathcal A^2|_C=0\). Then naturally
\[
 \boxed{\quad
 \mathcal Q^1|_C\simeq(\mathcal A^1|_C)^\vee,
 \qquad
 \mathcal Q^2|_C\simeq(\mathcal A^0|_C)^\vee.
 \quad}
 \tag{9a}
\]
Indeed self-duality gives \(D_YK\simeq K[4]\), and therefore
\[
 i^!K\simeq D_S(i^*K)[-4].
\]
On the oriented real surface \(C\), Verdier duality of a lisse
complex \(A\) is \(R\mathcal H om(A,k_C)[2]\). Hence the last
display restricts to
\(R\mathcal H om(i^*K|_C,k_C)[-2]\), which gives (9a).
No splitting of the lisse complex is required.

For nonzero object germs the identity gives an injection of local
systems \(k_C\hookrightarrow\mathcal A^0|_C\). Dualizing it in
(9a) gives a surjection
\[
 \mathcal Q^2|_C\twoheadrightarrow k_C.
 \tag{9b}
\]
This quotient is canonical relative to the specified self-duality. It
uses no division by the microrank, and so is valid even if the
characteristic divides that rank. In particular, the relative degree-two
sheaf is **necessarily nonzero** on such a curve stratum. A general
relative lifting proof cannot aim to make all these obstruction spaces
vanish; it must control the actual classes or allow the smooth lift to
vary. Neither (9a) nor (9b) proves that an actual lifting obstruction is
nonzero, or that \(H^2_S(Y,K)\) is nonzero globally: (8) still governs
the latter question.

There is a simple genuine local-system illustration of this distinction.
Take a bidisk \(Y=\Delta^2\), a smooth divisor \(D=\{z_1=0\}\),
and the constant rank-one object, so that \(K=k_Y\). Here we delete
\(D\) deliberately; it is not the singular locus. Absolute local
second self-Ext is zero, whereas
\(i_D^!k_Y\simeq k_D[-2]\), so the relative degree-two sheaf is
\(k_D\). Over \(\mathbf Z/p^2\), prescribe on \(Y\setminus D\)
the rank-one monodromy \(1+p\) around \(D\). Its reduction is
trivial, but it cannot extend as a local system to the bidisk. This
illustrates the relative obstruction; it is not an arithmetic spectral
counterexample, and the prescribed lift is not the Teichmuller lift of
the trivial character.

## 4. Isolated singularities: the relative obstruction is a sum of point terms

Suppose \(S\) is finite, as it is for a compact normal surface. Since
perversity on a point is ordinary degree zero, the proof above improves
to \(J\in D^{\geq2}\). Define
\[
 B_y=H^2(i_y^!K),\qquad y\in S.
\]
Then
\[
 \boxed{\quad H^1_S(Y,K)=0,\qquad
 H^2_S(Y,K)=\bigoplus_{y\in S}B_y.\quad}
 \tag{10}
\]
This is also valid locally with finitely many deleted points. The finite
hypothesis matters: ordinary global sections on an infinite discrete set
use a product, not a direct sum.

By adjunction each point term has the intrinsic description
\[
 B_y=\operatorname{Hom}_{\operatorname{Perv}(Y,k)}(k_y,K[2]).
 \tag{11}
\]
Thus, once the smooth lift has actually been supplied, the relative
coefficient obstruction in the stipulated deformation theory is entirely
pointwise. This is stronger than attempting to kill the entire absolute
group (4), which includes deformations and obstructions of the smooth
object itself. Formula (10) does not prove \(B_y=0\). The link exact
sequence in
[the isolated self-Ext note](singular_microlocal_self_ext_obstruction.md)
explains why even a rational-homology-sphere link does not imply that
vanishing.

## 5. The precise conditional arithmetic application

Let \(\mathcal O\) be a complete mixed-characteristic DVR with residue
field \(k\). Assume that an integral dg model has been established for
the **same localized microlocal category**, with coefficient base change
and restriction to \(U\), and that its object deformation theory has
the usual endomorphism obstruction complex. Assume also the required
effectivity for compatible lifts through \(\mathcal O/\pi^n\), and
the finite or perfect microlocal tests needed to preserve support and
microranks. These are substantive hypotheses, not consequences of (1).

For a square-zero coefficient extension with kernel annihilated by the
residue maximal ideal, the absolute obstruction then lies in
\(H^2(Y,K)\) tensored with that kernel. With the smooth object and its
identification fixed, the obstruction lies instead in
\(H^2_S(Y,K)\) tensored with the kernel, and, if nonempty, its lift
classes form a torsor under the corresponding \(H^1_S\). The relative
complex is the fiber (5), since the tangent complex for objects is their
derived endomorphism complex shifted by one. The general moduli-of-objects
framework is
[Toen--Vaquie, *Moduli of objects in dg-categories*](https://arxiv.org/abs/math/0503269).
One must verify its relevant finiteness hypotheses for the chosen model;
an arbitrary microlocal category is not being declared to satisfy them.

In particular, under this deformation package, a fixed smooth lift and
the vanishings \(B_y=0\) at every isolated singularity eliminate all
successive relative obstruction spaces. They give unique relative lift
classes at each stage by (10). For arbitrary singular curves, the target
instead is the vanishing of the actual classes in (8); neither the
point-support bound (2) nor isolated calculations settle it.

There is a concrete way to supply part of this deformation package.
[The finite-test Morita construction](finite_test_microlocal_morita_model.md)
proves that, if the actual microlocal localization is the quotient of
an integral finite-diagram category by the common kernel of finitely
many perfect tests \(Q_a\), its presentable category is modeled by
right modules over \(B=R\operatorname{Hom}(\bigoplus Q_a,\bigoplus Q_a)\).
This dg algebra commutes with derived coefficient extension. The
construction does not require lifting every invisible object separately.
Identifying the geometric quotient and its bounded constructible objects
with the relevant coefficient-perfect modules, restriction to \(U\),
effectivity, and required complex angular descent are still comparisons
to establish.

The ordinary finite-diagram criterion in
[the mixed-characteristic lifting note](mixed_characteristic_diagram_lifting_criterion.md)
has its own completely explicit deformation complex. Its Ext groups
must not be identified with the localized groups above without the
mapping comparison: the Morita model computes localized morphisms,
which can differ from those of an ordinary diagram representative.

Finally, lifting the finite-field microline by a multiplicative character
only provides the smooth rank-one local system. It supplies neither the
integral singular object nor the half-form untwisting and global lattice
needed for the
[global quantization criterion](dq_semistable_reduction_arbitrary_cycles.md).
None of the groups \(B_y\), \(\mathcal A^2_y\), or
\(\mathcal Q^2_y\) has been identified here with the coherent numerical
defect \(d_y\).
