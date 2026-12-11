# Audit of first-order quantization and arbitrary spectral cycles

Research memorandum, 5 September 2026.

## 1. Findings

The vector-bundle Chern-class lemma in
[first_order_holomorphic_quantization_criterion.md](first_order_holomorphic_quantization_criterion.md)
is correct, including when the underlying holomorphic bundle deforms.
It proves vanishing of all positive rational Chern classes on a compact
Kähler manifold. Its conclusion is not merely a vanishing in a quotient
of Hodge cohomology. Section 6 now extends the Chern-class conclusion
to arbitrary coherent central sheaves on a smooth projective variety,
using an explicit first-jet/Baer-difference construction.

For arbitrary spectral cycles this proves a sufficient criterion if the
central Higgs sheaf is torsion-free and semistable. First-order quantizability
does **not** imply semistability: Section 4 gives an explicit counterexample
on a projective surface, even with an all-orders quantization.

This counterexample does not refute the weaker existential assertion
that the same spectral cycle has some complex realization. Its cycle is
the double zero section, which certainly has one. The present audit
does not prove or refute that weaker assertion for arbitrary cycles from
first-order data alone. The all-orders argument genuinely uses information
not supplied by a dual-number lift.

## 2. Checking the trace argument

Let \((E,\theta)\) be a holomorphic Higgs **vector bundle**, and suppose
that a vector bundle \(E_A\) over
\(A=\mathbf C[\varepsilon]/(\varepsilon^2)\) has a holomorphic
\(\varepsilon\)-connection reducing to \(\theta\).
After a smooth trivialization of the deformation write
\[
 \bar\partial_A=\bar\partial_E+\varepsilon a,\qquad
 \nabla_\varepsilon=\theta+\varepsilon D.
 \tag{1}
\]
Here \(a\in A^{0,1}(\operatorname{End}E)\),
\(\bar\partial_Ea=0\), and \(D\) is a smooth \((1,0)\)-connection.
The ability to choose (1) follows from the fineness of the sheaf of
smooth endomorphisms; it does not assert holomorphic triviality of
\(E_A\).

The coefficient of \(\varepsilon\) in holomorphicity is
\[
 B:=[\bar\partial_E,D]=-[a,\theta].
 \tag{2}
\]
The brackets are graded by **total form degree**, so
\([a,\theta]=a\wedge\theta+\theta\wedge a\).
The form \(B\) is the \((1,1)\)-curvature of the smooth connection
\(\bar\partial_E+D\) and represents the Atiyah class.
There is no assumption that \(D\) is unitary, or that its \((2,0)\)
curvature vanishes.

Set \(\delta=[\theta,-]\). Since \(\theta\wedge\theta=0\),
\(\delta^2=0\). For every \(n\ge1\),
\[
 (\delta a)^n=\delta\bigl(a(\delta a)^{n-1}\bigr),
 \qquad
 \operatorname{Tr}((\delta a)^n)=0.
 \tag{3}
\]
The second identity uses cyclicity with the graded sign. It is an
identity of differential forms, not merely an assertion that the
trace is \(\delta\)-exact.
Consequently \(\operatorname{Tr}(B^n)=0\).

Traces of powers of the Atiyah class represent the Hodge components
of the Chern character. For a holomorphic bundle on compact Kähler
\(X\), its ordinary Chern-character class is of type \((n,n)\), and
Hodge decomposition identifies that component with
\(H^n(X,\Omega_X^n)\). Thus these vanish as complex cohomology classes,
and hence rationally. Newton identities give vanishing of the positive
Chern classes. The characteristic-class construction is
[Atiyah, *Complex analytic connections in fibre bundles*](https://www.ams.org/journals/tran/1957-085-01/S0002-9947-1957-0086359-5/S0002-9947-1957-0086359-5.pdf).

The separate first-order integrability equation is
\[
 [\theta,D]=0,
 \tag{4}
\]
where \(D\) is extended to forms as a connection. It includes the
derivative of \(\theta\). It is unnecessary for (2)–(3), but it must be
imposed when claiming an actual module over the first-order Rees algebra.
On a curve it is automatic because \(\Omega^2_X=0\).

In particular, the cohomological condition
\[
 \operatorname{At}(E)\in
 \operatorname{im}\left(
 [\theta,-]:H^1(X,\operatorname{End}E)
 \longrightarrow H^1(X,\operatorname{End}E\otimes\Omega_X^1)
 \right)
 \tag{5}
\]
is sufficient for Chern-class vanishing. It produces a holomorphic
first-order lift by choosing a representative \(a\) and correcting
the \((1,0)\)-connection by an endomorphism-valued \((1,0)\)-form.
Condition (5) alone does not assert (4).

## 3. A valid arbitrary-cycle consequence

**Proposition.** Suppose \((E,\theta)\) is a torsion-free slope-semistable
Higgs sheaf on a smooth projective complex surface. If it has a coherent,
\(A\)-flat holomorphic first-order \(\varepsilon\)-connection lift, then its spectral cycle,
including multiplicities, is realized by a semisimple complex local
system.

Indeed, Section 2 gives \(c_1(E)=c_2(E)=0\) in the vector-bundle case,
and Section 6 gives the same conclusion for a coherent sheaf.
[Simpson, *Higgs bundles and local systems*, Theorem 2, p.
39](https://archive.numdam.org/item/PMIHES_1992__75__5_0.pdf)
gives stable locally free Chern-zero Higgs factors. Their direct sum is
polystable and has the same characteristic tensors, because these are
multiplicative in Higgs exact sequences. Nonabelian Hodge theory gives
the local system.

There is no restriction on the spectral singularities, irreducibility,
or multiplicities in this proposition. Integral generic support of
multiplicity one is one way to ensure stability without an extra
assumption, explaining the scope of the earlier note.

**Integral-cycle corollary.** Let \(M\) be a pure coherent spectral
module on an integral surface \(Y\) finite over \(X\), generically of
rank one over \(Y\). If its base pushforward has a coherent \(A\)-flat
holomorphic first-order lift, then its spectral cycle is realized.
Indeed, purity makes the pushforward torsion-free: multiplication by
a nonzero base function is injective, since that function does not
vanish identically on \(Y\). The generic field module gives stability,
and the proposition applies. Thus this first-order implication needs
neither normality of \(Y\) nor CM of the initial \(M\).

This also works when \(E\) is a direct sum of semistable Higgs bundles
which each satisfy the first-order hypothesis. If the full Higgs
bundle is holomorphically split into Higgs summands, projecting (2)
to a diagonal block supplies the same Atiyah-class criterion on each
summand. No such projection is justified for arbitrary non-split
Higgs subquotients.

## 4. Explicit failure of automatic semistability

On \(C=\mathbf P^1\), consider the trivial bundle \(V=\mathcal O_C^2\)
with its trivial integrable connection \(d\), and the tautological
subbundle
\[
 S=\mathcal O_C(-1)\subset V,\qquad Q=V/S=\mathcal O_C(1).
\]
Its second fundamental form
\[
 \beta:S\longrightarrow Q\otimes\Omega_C^1
 \tag{6}
\]
is an isomorphism: locally differentiate the vector \((1,z)\), and
project \((0,dz)\) to the quotient. Both sides of (6) are
\(\mathcal O_C(-1)\), and the map has no zero.

Inside \(V((h))\), put
\[
 \mathcal R=V[[h]]+h^{-1}S[[h]].
 \tag{7}
\]
Locally a splitting \(V=S\oplus Q\) identifies (7) with
\(h^{-1}S[[h]]\oplus Q[[h]]\), so it is a rank-two vector bundle over
\(\mathcal O_C[[h]]\). It is stable under \(h\,d\):
for a local section \(s\) of \(S\),
\((h\,d)(h^{-1}s)=ds\in V[[h]]\).
This is a global integrable all-orders \(h\)-connection.

Its central Higgs bundle is
\[
 E=S\oplus Q,\qquad
 \theta|_S=\beta:S\longrightarrow Q\otimes\Omega_C^1,\qquad
 \theta|_Q=0.
 \tag{8}
\]
The invariant line \(Q=\mathcal O_C(1)\) has positive degree, whereas
\(\deg E=0\). Thus (8) is Higgs-unstable. In particular its reduction
modulo \(h^2\) is an integrable first-order lift of an unstable Higgs
bundle.

Pull (7) back by the first projection
\(X=\mathbf P^1\times\mathbf P^1\to C\), and use the trivial connection
in the second direction. This gives a projective-surface example.
With polarization \(\mathcal O_X(1,1)\), the invariant
\(\mathcal O_X(1,0)\) still has positive slope. The total bundle has
\(c_1=c_2=0\), since the square of the first ruling class is zero.

This example also shows why the Chern-class lemma cannot simply be
applied to the Higgs Harder--Narasimhan factors: the two factors in
(8) have first Chern classes of opposite nonzero degree.
The first-order deformation of the whole bundle does not give
first-order deformations of those factors.

All the eigenvalues in (8) are zero. Its spectral cycle is twice the
zero section and is realized by the trivial rank-two complex local
system. Hence this example identifies a gap in a proposed proof; it
is not a counterexample to existence of some realization of the cycle.

## 5. Why the all-orders reduction cannot be used verbatim

[The all-orders theorem](dq_semistable_reduction_arbitrary_cycles.md)
uses an actual generic fiber over \(\mathbf C((h))\), with an ordinary
flat connection. Its semistability is the hypothesis ensuring that
Langton's modifications terminate.
The ring \(\mathbf C[\varepsilon]/(\varepsilon^2)\) has no corresponding
generic fiber: inverting \(\varepsilon\) gives the zero ring.

There is also a concrete loss of precision in elementary modification.
In a local splitting lifting an invariant subbundle \(B\subset E\),
write the connection matrix schematically as
\[
 A(h)=
 \begin{pmatrix}
  A_{11}(h)&A_{12}(h)\\
  hA_{21}'(h)&A_{22}(h)
 \end{pmatrix}.
 \tag{9}
\]
Invariance of \(B\) gives the displayed divisibility by \(h\).
The modified lattice has basis scaled by
\(\operatorname{diag}(1,h)\). Conjugation divides the lower-left
entry by \(h\). To know that entry of the **modified connection
modulo \(h^2\)** requires knowing the original entry modulo \(h^3\).
First-order data do determine the new central Higgs extension, but
do not supply its first-order quantization for the next step.

Thus the finite lattice-modification proof for an all-orders connection
is not a proof for a single dual-number lift. A replacement theorem
preserving first-order liftability, or a direct construction of a
semistable realization with the same cycle, would be additional work.

## 6. The coherent-sheaf extension via first jets

The original trace proof uses a smooth vector bundle, its Dolbeault
operator, and a smooth connection \(D\). These objects do not exist
for an arbitrary coherent central sheaf.
The assertion that a coherent \(A\)-flat lift is locally free over
\(\mathcal O_X\otimes A\) is valid **when its central fiber is locally
free**, by the local criterion for flatness and Nakayama. It is not
valid from \(A\)-flatness alone. Nevertheless the Atiyah-class identity
has a direct proof without local freeness.

Let \(F_A\) be coherent and \(A\)-flat, with holomorphic
\(\varepsilon\)-connection \(D\) reducing to the Higgs field \(\theta\).
Write \(G=F_A\), regarded as an \(\mathcal O_X\)-module, and put
\(\Omega=\Omega_X^1\). Flatness gives an exact sequence
\[
 0\longrightarrow F\xrightarrow{i}G\xrightarrow{p}F
 \longrightarrow0,\qquad \varepsilon=ip.
 \tag{10}
\]
Let \(e\in\operatorname{Ext}^1_X(F,F)\) be its class.
The operator satisfies
\[
 Di=i\theta,\qquad (p\otimes1)D=\theta p,\qquad
 D(fg)-fD(g)=i(p(g))\otimes df.
 \tag{11}
\]

Form two extensions of \(F\) by \(F\otimes\Omega\):
\[
 P=\theta_*G,\qquad Q=\theta^*(G\otimes\Omega).
 \tag{12}
\]
Explicitly,
\[
 P=(G\oplus F\otimes\Omega)/
       \{(i(s),-\theta(s)):s\in F\},
 \quad
 Q=\{(s,z)\in F\oplus G\otimes\Omega:\theta(s)=(p\otimes1)(z)\}.
 \tag{13}
\]
Their extension classes are respectively
\(\theta_*e\) and \(\theta^*(e\otimes1_\Omega)\).
Equations (11) define a \(\mathbf C\)-linear map
\[
 \Phi:P\longrightarrow Q,\qquad
 [g,\omega]\longmapsto(p(g),D(g)+(i\otimes1)(\omega)).
 \tag{14}
\]
It is the identity on the kernel \(F\otimes\Omega\) and on the
quotient \(F\). Its failure of \(\mathcal O_X\)-linearity is
\[
 \Phi(fu)-f\Phi(u)=j_Q\bigl(p_P(u)\otimes df\bigr),
 \tag{15}
\]
where \(j_Q\) and \(p_P\) are the kernel inclusion and quotient map.

The Baer difference \(Q-P\) is represented by
\[
 H=(Q\times_F P)/\{(j_Q(\omega),j_P(\omega)):\omega\in F\otimes\Omega\}.
 \tag{16}
\]
For a local section \(s\) of \(F\), choose locally a lift \(u\in P\)
and take the class of \((\Phi(u),u)\) in \(H\).
Because \(\Phi\) is the identity on the kernel, this does not depend on
the lift and glues to a \(\mathbf C\)-linear section
\(\sigma:F\to H\). Equation (15) gives
\[
 \sigma(fs)-f\sigma(s)=j_H(s\otimes df).
 \tag{17}
\]
The universal property of first principal parts now gives an
\(\mathcal O_X\)-linear map \(P_X^1(F)\to H\), identity on the
kernel \(F\otimes\Omega\) and quotient \(F\). It is an isomorphism
of extensions. The first-jet sequence remains exact for a nonfree \(F\):
the diagonal first-jet bimodule sequence is split as a sequence of
modules on the side used for tensoring by \(F\). This is also the
coherent-sheaf definition of the derived Atiyah class in
[Markarian, Section 1.1, Definitions 1 and 3](https://arxiv.org/pdf/math/0610553).
Therefore
\[
 \operatorname{At}(F)=
 \theta^*(e\otimes1_\Omega)-\theta_*e
 \quad\text{in }\operatorname{Ext}^1_X(F,F\otimes\Omega),
 \tag{18}
\]
with the convention for the first-jet class determined by (17).
Reversing the conventional sign of the Atiyah class changes no
vanishing assertion.

To check the trace step, use the associative bigraded algebra
\[
 \mathcal B^{p,q}=\operatorname{Ext}^q_X(F,F\otimes\Omega_X^p).
 \tag{19}
\]
For classes \(x,y\) of bidegrees \((p,q),(p',q')\), let \(xy\)
mean first apply \(y\), then \(x\) on the \(F\)-factor, and wedge
the form factors in the order \(x,y\). Put
\(x\star y=(-1)^{p q'}xy\). This totalized multiplication is
associative.
Both \(\theta\in\mathcal B^{1,0}\) and \(e\in\mathcal B^{0,1}\)
have odd total degree. In this convention (18) reads
\[
 [\theta,e]_\star
 =-\theta_*e+\theta^*(e\otimes1_\Omega)
 =\operatorname{At}(F).
\]
Since \(\theta^2=0\),
the same computation as (3) expresses every positive power of
\(\operatorname{At}(F)\) as a graded commutator. Compared with the
untotalized Yoneda convention, its \(n\)-th power acquires the sign
\((-1)^{n(n-1)/2}\).

The sheaf \(F\) is perfect on smooth \(X\), so its categorical trace
is graded-cyclic. It kills these commutators.
In particular, the surface calculation can be checked without
totalization: for \(U=e\theta-\theta e\), cyclicity gives
\(\operatorname{Tr}(U)=0\), while \(\theta^2=0\) and
\[
 \operatorname{Tr}(e\theta e\theta)
 =-\operatorname{Tr}(\theta e\theta e),\qquad
 \operatorname{Tr}(\theta e^2\theta)=0
\]
give \(\operatorname{Tr}(U^2)=0\). The minus sign in the first
identity comes from moving the degree-one extension \(e\) past
the remaining degree-one extension; exterior-form signs account
for the second. Thus both the first and second Chern-character
vanishings have an explicit independent sign check.
The identity
\(\operatorname{ch}(F)=\operatorname{Tr}(\exp(\operatorname{At}(F)))\),
with the chosen conventional sign, is the perfect-complex
Atiyah/Chern-character identity; see
[Markarian, *The Atiyah class, Hochschild cohomology and the
Riemann–Roch theorem*, Section 2.2, Definition 5 and Proposition
5](https://arxiv.org/pdf/math/0610553).
It is additive on perfect complexes and agrees with the ordinary
coherent-sheaf Chern character. Hodge decomposition therefore gives
\[
 \operatorname{ch}_{>0}(F)=0
 \quad\text{in rational cohomology}.
 \tag{20}
\]
No integrability of the lifted operator is used, only the Higgs
identity for its reduction.

This removes the vector-bundle restriction from the **Chern-class
conclusion**. It does not make an arbitrary coherent central sheaf
torsion-free or semistable. Under those two additional hypotheses,
Section 3 applies and repairs point defects through Simpson's theorem.

### 6.1. Independent checks with nonfree sheaves

The following checks distinguish the hypotheses actually used.

**A nonfree example satisfying the conclusion.** Let \(D\subset X\)
be an effective Cartier divisor and, in the trivial formal line bundle,
take
\[
 \mathcal I=\mathcal O_X(-D)[[h]]+h\mathcal O_X[[h]].
\]
It is \(h\)-flat and stable under \(h\,d\). Hence
\(\mathcal I/h^2\mathcal I\) is an \(A\)-flat first-order lift.
Its central sheaf, as an ordinary coherent sheaf, is
\[
 F=\mathcal O_X(-D)\oplus\mathcal O_D.
\]
The central Higgs operator takes a section \(s\) of
\(\mathcal O_X(-D)\) to \(ds\bmod D\) in
\(\mathcal O_D\otimes\Omega_X^1\), and vanishes on \(\mathcal O_D\).
Thus the displayed ordinary splitting is not a Higgs splitting.
Nevertheless
\[
 \operatorname{ch}(F)
 =\operatorname{ch}(\mathcal O_X(-D))+
   \operatorname{ch}(\mathcal O_D)=1.
\]
The positive Chern character really does vanish for this nonfree
central sheaf, including on \(X=\mathbf P^2\) with \(D\) a line.
It also shows why applying the lemma to arbitrary ordinary summands
would be wrong.

**A nonfree example correctly excluded.** On a smooth projective
surface, the ideal sheaf \(I_z\) of a point has
\(\operatorname{ch}(I_z)=1-[z]\). Every Higgs operator on \(I_z\)
is multiplication by a global one-form, since
\(\mathcal H om(I_z,I_z)=\mathcal O_X\).
Such scalar operators commute with every extension class under the
untotalized compositions in (18), so (18) would force
\(\operatorname{At}(I_z)=0\). That would give a holomorphic connection
on \(I_z\), which is locally impossible: for
\(I_z=(x,y)\), differentiating the relation \(xy-yx=0\)
with respect to \(x\) would put \(y\) in \((x,y)I_z\), a contradiction.
Here the two occurrences of \(x,y\) in the relation respectively
denote coefficient functions and ideal generators.
Thus the theorem does not
mistakenly assert the existence of a first-order lift here.

**Flatness cannot be omitted.** Any \(F\) with \(\varepsilon\)
acting by zero and \(D=\theta=0\) satisfies the displayed
\(\varepsilon\)-Leibniz formula, but is not \(A\)-flat. For example
\(F=\mathcal O_{\mathbf P^2}(1)\) has nonzero Chern character.
The exact extension (10), which fails in this example, is essential.

These checks reveal no flaw in (18) or its trace consequence.
On smooth projective \(X\) the coherent first-order lemma proves
vanishing of all positive **rational** Chern-character and Chern
classes. It leaves the separate purity and semistability issues intact.

## 7. Consequence for the arithmetic research target

The first-order target is useful and precise when the intended
classical Higgs sheaf is torsion-free and semistable, or is torsion-free
with integral generic support of multiplicity one. A coherent flat
global holomorphic first-order lift is then enough for the
Chern-class and realization step. The first-jet calculation makes
this valid without assuming that the initial central sheaf is a
vector bundle; integrability adds the Rees-module interpretation.

For the unrestricted arbitrary-cycle target, the currently proved
unconditional-in-the-cycle bridge still asks for a **global coherent
flat all-orders formal \(h\)-connection**. Its existence is equivalent
to complex spectral realizability when one may choose the spectral
module, as explained in Section 9 of the all-orders memorandum.
A finite-field microsheaf, multiplicative character lift, or
constructible self-extension has not here been shown to produce
either the holomorphic identity (2) or the coherent lift underlying
(18).

One stale sentence in the older first-order note should consequently
be updated when that note is revised: its final paragraph describes
the all-orders criterion as requiring a pure central fiber. The
5 September all-orders theorem now handles arbitrary coherent
flat lattices and arbitrary generic spectral cycles. This upgrade
does not remove the separate hypotheses of the first-order lemma.
