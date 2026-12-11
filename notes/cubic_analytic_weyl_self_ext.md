# The two cubic quantizations have no higher analytic Laurent-Weyl self-Ext

Date: 2026-09-05.

This note computes an actual local derived endomorphism complex for
the twisted-cubic cone. The computation uses holomorphic coefficients
and a formal quantization parameter; it does not replace holomorphic
germs by formal power series in the spatial coordinates. It also explains
why microlocal duality and the unit/trace maps alone would not give this
vanishing.

## 1. Category and statement

Let
\[
 Y=\{(a,b,c,d)=(u^3,u^2v,uv^2,v^3)\}\subset W=\mathbf C^4,
 \qquad \Omega=da\wedge dd-3\,db\wedge dc.
\]
Let \(\mathcal A\) be the holomorphic formal Weyl algebra on \(W\),
with parameter \(h\) and commutators
\[
 [d,a]=h,\qquad[c,b]=-h/3,
\]
all other coordinate commutators being zero. Equivalently, use the
symmetric Moyal presentation, so that linear symplectic transformations
act on \(\mathcal A\). Put
\(\mathcal W=\mathcal A[h^{-1}]\) and
\(\kappa=\mathbf C((h))\).

Here \(\mathcal A(B)=\mathcal O_W(B)[[h]]\): every coefficient is
holomorphic on the same open set \(B\). In particular its analytic
stalk is a direct limit of these spaces; we do not identify it with
\(\mathcal O_{W,0}[[h]]\), or with a formal completion in
\(a,b,c,d\).

In products of Weyl generators, set
\[
 E=bd-c^2,\qquad F=ac-b^2,\qquad H=ad-bc+2h/3.
 \tag{1}
\]
In the symmetric Moyal presentation these are precisely the ordinary
quadratic functions \(bd-c^2,ac-b^2,ad-bc\). Define
\[
 \mathcal N_0=\mathcal A/(\mathcal A E+\mathcal A F+\mathcal A H),
 \qquad \mathcal M_0=\mathcal N_0[h^{-1}].
 \tag{2}
\]

**Theorem.** The lattice \(\mathcal N_0\) is coherent and
\(h\)-flat, with symbol \(\mathcal O_Y\). Its Laurent module is
holonomic, with support exactly \(Y\) and generic multiplicity one.
At the analytic vertex stalk,
\[
 \operatorname{Ext}^q_{\mathcal W_0}
       ((\mathcal M_0)_0,(\mathcal M_0)_0)
 =\begin{cases}\kappa&q=0,\\0&q>0.\end{cases}
 \tag{3}
\]
The dual construction in Section 5 has symbol \(\omega_Y=M_1\)
and satisfies the same formula.

In fact the unit gives, on a sufficiently small representative of
either germ,
\[
 \kappa_Y\xrightarrow{\sim}
 R\mathcal H om_{\mathcal W}(\mathcal M_j,\mathcal M_j),
 \qquad j=0,1.
 \tag{3a}
\]
Indeed (3) checks the assertion at the vertex, and the standard
simple-module calculation checks it on the smooth locus.

For the internal Hom sheaf of either of these Laurent-DQ modules,
the point term \(B_0\) in
[the self-Ext recollement note](singular_microlocal_self_ext_obstruction.md)
therefore vanishes. This is a statement over \(\kappa\). No
finite-field coefficient-transfer theorem follows from it.

## 2. The exact resolution and its representations

The two identities
\[
 aE+cF-bH=0,\qquad bE+dF-cH=0
 \tag{4}
\]
are exact Weyl identities. For example, the first reduces to
\(b^2c-cb^2-(2h/3)b=0\). They give a complex of left modules
\[
 0\longrightarrow\mathcal A^2
 \xrightarrow{\ S\ }\mathcal A^3
 \xrightarrow{\ q\ }\mathcal A
 \longrightarrow\mathcal N_0\longrightarrow0,
 \tag{5}
\]
where \(q(r_1,r_2,r_3)=r_1E+r_2F+r_3H\), and the images of the
two source generators under \(S\) are
\[
 (a,c,-b),\qquad(b,d,-c).
\]
Thus the displayed vectors are *left* syzygies, with the indicated
convention for maps of free left modules.

Modulo \(h\), (5) is the Hilbert--Burch resolution of the cubic
Veronese ring. Complete filtered lifting gives exactness of (5),
\(h\)-flatness, and
\(\mathcal N_0/h\mathcal N_0=\mathcal O_Y\). One can check
this successively modulo \(h^m\); exactness modulo \(h\) kills
the obstructions at every stage, and the transition maps are
surjective. The resulting coherent completed cokernel is the quotient
in (2). The same argument is the usual coherent formal-DQ Nakayama
argument; see
[Kashiwara--Schapira, *Deformation Quantization Modules*, Section 1.2](https://arxiv.org/pdf/1003.3304).

The principal \(\mathrm{SL}_2\) acts linearly on the four coordinates
as \(\operatorname{Sym}^3\mathbf C^2\), preserves the symplectic
form, and acts on (5). The moment operators
\(3E/h,3F/h,3H/h\) generate its Lie algebra, up to the usual
choice of raising and lowering signs. The three generators in the
middle term of (5) form \(V_2=\operatorname{Sym}^2\mathbf C^2\);
the two relation generators form \(V_1=\mathbf C^2\).
For instance their Cartan weights are respectively \(+1,-1\).

Applying \(\operatorname{Hom}(-,\mathcal M_0)\) to (5) gives
the three-term analytic stalk complex
\[
 C^0=(\mathcal M_0)_0,
 \quad C^1=(\mathcal M_0)_0\otimes V_2,
 \quad C^2=(\mathcal M_0)_0\otimes V_1.
 \tag{6}
\]
The representations are self-dual, so no dual-representation notation
is needed here. The differential from degree one is explicitly
\[
 (n_E,n_F,n_H)\longmapsto
 (a n_E+c n_F-b n_H,\ b n_E+d n_F-c n_H).
\]

## 3. The moment action is chain-homotopic to zero

We first work in the polynomial Weyl algebra with \(h\) inverted.
The Bernstein symbols of (5) give the same Hilbert--Burch resolution,
so it is already a free resolution there. Write \(P_\bullet\)
for this equivariant resolution and \(\mu_X\) for the moment
operator of \(X\in\mathfrak{sl}_2\).

Let \(L_X^P\) denote the diagonal infinitesimal action on the
resolution: the commutator action on coefficients together with the
action on its generator spaces. Then
\[
 T_X=l_{\mu_X}-L_X^P
 \tag{7}
\]
is a homomorphism of complexes of left modules. Indeed both terms
have the same commutator with multiplication by a coefficient.
It induces zero on the quotient module: the moment operators
annihilate its generator, so its given Lie action agrees with left
multiplication by \(\mu_X\).

A chain map of a projective resolution inducing zero on its resolved
module is chain-nullhomotopic. Choose such a homotopy for each member
of a basis of \(\mathfrak{sl}_2\), and extend linearly in \(X\).
Its entries are polynomial Weyl operators with finitely many negative
powers of \(h\). On (6), the infinitesimal action is
\[
 L_X\varphi=l_{\mu_X}\varphi-\varphi L_X^P
            =\varphi T_X.
\]
Consequently there are degree-minus-one operators \(\iota_X\)
on (6) with
\[
 L_X=d\iota_X+\iota_Xd.
 \tag{8}
\]
These same finite operator formulas act on holomorphic stalks. This
step does not appeal to exactness of a spatial completion functor.

## 4. Compact averaging on actual holomorphic germs

Use an \(\mathrm{SU}_2\)-invariant Hermitian norm on \(W\) and
small invariant balls centered at the vertex. The action in symmetric
Moyal coordinates is linear, preserves \(h\), and preserves the
moment ideal. It therefore acts on the quotient germs in (6).

The following description makes the required integration precise.
Represent the finitely many entries of a cochain by holomorphic
formal-Weyl coefficient functions on one such ball, with a common
finite bound on negative powers of \(h\). Average those functions
coefficient by coefficient over \(\mathrm{SU}_2\). Each coefficient
remains holomorphic on the same ball. This defines averaging on the
quotient: changing a representative by \(\sum f_i\star q_i\)
changes its average by another element of the moment ideal, since
\(gq_i\) is a constant linear combination of the three \(q_j\).
The same assertion applies to the finite generator representations
in (6). Thus no completeness assertion about an arbitrary quotient
topological vector space is being used.

For \(g\in\mathrm{SU}_2\), choose a bounded measurable logarithm
\(X\) with \(g=\exp X\); the ambiguity at the cut locus is
irrelevant to Haar integration. Equation (8) gives
\[
 g-1=dH_g+H_gd,
 \qquad H_g=\int_0^1\iota_X\exp(tX)\,dt.
\]
Integrating over \(g\) gives
\[
 \operatorname{Av}-1=dT+Td.
 \tag{9}
\]
All the integrals can be performed on the coefficient representatives
just described. The homotopies have a uniform bound on negative
\(h\)-order, because the finitely many \(\iota_X\) have such a
bound and the compact group preserves \(h\). Polynomial differential
operators and integration over a compact parameter set preserve
holomorphy on an invariant ball. Hence (9) holds for the analytic
stalk complex itself.
In particular, (8) comes from finite polynomial matrix identities on
the free resolution. Any ideal-valued discrepancies on free
coefficient representatives therefore have specified polynomial
coefficients and can be integrated with the same bounds. The argument
does not integrate an unspecified family of elements of an image
whose topological closure would need to be established.

It remains to find its invariant part. The Taylor expansion of a
holomorphic germ on
\(Y=\mathbf C^2/\mu_3\) has only the representations
\[
 V_0,V_3,V_6,\ldots.
\]
Consequently
\[
 (\mathcal O_{Y,0}\otimes V_1)^{\mathrm{SU}_2}
 =(\mathcal O_{Y,0}\otimes V_2)^{\mathrm{SU}_2}=0.
 \tag{10}
\]
If an invariant element of \((\mathcal N_0)_0\otimes V_i\),
\(i=1,2\), is reduced modulo \(h\), (10) makes it zero.
Dividing by \(h\) preserves invariance, and iteration, together
with \(h\)-separatedness, makes the original element zero. Laurent
localization does not change this conclusion, since \(h\) is
invariant.

For clarity, the separatedness used here does not identify two sorts
of stalk completion. The coherent lattice is complete and separated
as a sheaf in the \(h\)-adic filtration. On a small connected
\(Y\)-ball, each finite quotient has a filtration with pieces
\(\mathcal O_Y\). Its sections are determined by their germ at
the vertex, by the identity theorem and induction on that filtration.
A section whose germ is divisible by every power of \(h\) therefore
vanishes in every finite quotient on this same ball, and is zero.
The same argument makes restriction from sections on the ball to the
vertex stalk injective. Thus an invariant germ represented on an
invariant ball is invariant as a section there: for each group element
the two sections have the same germ and hence agree. An invariant
choice of its free coefficient representative is not required.

Similarly the invariants of \((\mathcal M_0)_0\) are precisely
\(\kappa\): reduce modulo \(h\), obtain a constant, subtract
it, and repeat. Thus the invariant subcomplex of (6) is
\(\kappa\) in degree zero and zero elsewhere. Equation (9)
identifies its cohomology with that of the whole complex. This proves
(3).

## 5. The second character and the original lattice

Since \(\mathcal O_Y\) is Cohen--Macaulay of codimension two,
dualizing (5) and shifting by two gives a coherent \(h\)-flat
right \(\mathcal A\)-module
\[
 \mathcal N_1^{\rm right}
 =R\operatorname{Hom}_{\mathcal A}(\mathcal N_0,\mathcal A)[2],
 \qquad
 \mathcal N_1^{\rm right}/h
 =\operatorname{Ext}^2_{\mathcal O_W}(\mathcal O_Y,\mathcal O_W)
 =\omega_Y=M_1.
 \tag{11}
\]
There is no higher cohomology or \(h\)-torsion in (11), as follows
by reduction of its finite free complex and complete Nakayama.
Identify \(\mathcal A^{\rm op}\) with \(\mathcal A\) by
\(h\mapsto-h\) in the symmetric Moyal presentation. This preserves
the spatial support and produces a left lattice \(\mathcal N_1\).
The identification is \(\mathbf C\)-linear and semilinear over
\(\kappa\); it is not a \(\kappa\)-linear identification fixing
\(h\). Duality identifies self-Ext groups, with this harmless
coefficient involution, so (3) also holds for
\(\mathcal M_1=\mathcal N_1[h^{-1}]\).

The half-canonical type on the punctured cubic is \(M_2\). Thus
the smooth objects of \(\mathcal M_0,\mathcal M_1\), normalized by
this half form, have the two nontrivial inverse characters of
\(\pi_1(Y\setminus\{0\})=\mu_3\). There is no hidden formal
deformation of either character: an element of \(\kappa^\times\)
of order dividing three is one of the constant cube roots of unity.

Consequently, **if** an already existing holonomic Laurent-Weyl
extension has one of these normalized smooth microlines, codimension-two
full faithfulness identifies it with the corresponding
\(\mathcal M_j\). If it additionally has an \(h\)-flat lattice
with torsion-free rank-one symbol, the pure rank-one lattice lemma in
[the gluing note](codimension_two_quantization_gluing.md) identifies
that lattice with \(h^m\mathcal N_j\) for some integer \(m\).
Its original symbol is therefore \(M_j\), not merely a
finite-colength submodule with that reflexive hull.

In particular, this applies to the Laurent-Weyl pushforward of a
regular holonomic microdifferential cubic germ once its canonical
lattice and half-form normalization are supplied as in
[the regular cubic note](cubic_regular_microlocal_vanishing.md).
That note excludes the remaining character. The canonical symbol
of each such regular germ is therefore itself Cohen--Macaulay.
This conclusion uses the already established central-parameter
pushforward and smooth-line comparison; it does not assert that every
formal-Weyl module has a regular microdifferential enhancement.

## 6. Duality and the scope of the point-term calculation

For holonomic Laurent-DQ modules on a complex symplectic fourfold,
[Kashiwara--Schapira, Theorem 7.2.3](https://arxiv.org/pdf/1003.3304)
says that the internal derived Hom is \(\kappa\)-constructible,
its shift by two is perverse, and that shifted self-Hom is Verdier
self-dual. The theorem is over \(\kappa=\mathbf C((h))\).
Applied to (3), it gives \(B_0=0\) for the two actual objects above.

There is also an arbitrary-field microlocal duality theorem for
bounded finite-rank constructible sheaves: KS90, Proposition 8.4.14,
restated in
[Schapira, Section 3.3](https://webusers.imj-prg.fr/~pierre.schapira/ResPapers/Newspaces.pdf).
In an oriented real cotangent model of base dimension four it makes
\(\mu hom(\mathcal F,\mathcal F)[2]\) self-dual. Appropriate
contactification and descent hypotheses remain necessary when using
that assertion in another ambient model.

Neither duality theorem alone proves vanishing. In the notation of
the recollement note it gives
\[
 B_y\simeq(E_y^2)^*.
\]
Moreover, writing \(P=K[2]\), dualizing the unit
\(k_Y[2]\to P\) gives a trace
\(P\to\omega_Y^{\rm top}[-2]\), where
\(\omega_Y^{\rm top}=D_Yk_Y\). The target can be replaced by
\(k_Y[2]\) only with the appropriate homology-manifold
identification. Even then, splitting off the constant summand does
not exclude a point summand. The explicit resolution and compact
averaging, rather than unit/trace formalism, prove (3).

Finally, the result does not identify a finite-field arithmetic object
with either complex quantization, does not prove the same self-Ext
formula in characteristic \(p\), and does not identify the Hom
complex of an arbitrary real microsheaf with this Laurent-DQ Hom.
The compact characteristic-zero averaging argument supplies no
characteristic-independent vanishing theorem.
