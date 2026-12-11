# The cubic cone: a regular microlocal object excludes the nonzero-defect type

**Subsequent strengthening.** The
[analytic Weyl calculation](cubic_analytic_weyl_self_ext.md) supplies
explicit CM lattices for the two allowed characters and proves that
their Laurent self-Hom complexes are constant. With the comparison
hypotheses of this note, it also identifies the original canonical
symbol with the corresponding CM module, improving the reflexive-hull
conclusion below. This is still a cubic calculation over characteristic
zero, not a finite-field coefficient-transfer theorem.

## Statement and conventions

Let

\[
Y=\{(a,b,c,d)=(u^3,u^2v,uv^2,v^3)\}\subset V=\mathbf C^4,
\qquad \Omega=da\wedge dd-3\,db\wedge dc.
\]

Write `U=Y\{0}` and

\[
M_j=\bigoplus_{n\geq0}\mathbf C[u,v]_{3n+j},\qquad j=0,1,2.
\]

These are the three local rank-one reflexive module types. The canonical
type is `M1`, and `M2^[2]` is the canonical module.

Fix the standard holomorphic contactification of `V`, and the Legendrian
lift `Lambda` of `Y`. More explicitly, in any cotangent polarization the
restriction of its Liouville form to this homogeneous Lagrangian cone has
the primitive one half of the position-momentum pairing; thus `Lambda`
is a polynomial graph over `Y`. Write `rho` for the ambient contact
projection to `V`; its restriction `rho:Lambda -> Y` is an
isomorphism. Work with untwisted microdifferential operators in this
local contact chart; all ambient canonical bundles are trivialized.

**Theorem.** Suppose a nonzero regular holonomic complex
microdifferential module is defined on a neighborhood of `Lambda`, has
support exactly `Lambda`, and has generic multiplicity one. Let `F` be
the degree-zero symbol of its canonical regular lattice, transported
from `Lambda` to `Y`. Then

\[
\boxed{F^{**}\not\simeq M_2.}
\tag{1}
\]

In particular, the trivial microline on `U`, normalized by the relative
half-canonical type `M2`, does not extend to such a regular holonomic
object. Every such object's reflexive symbol has type `M0` or `M1`;
the previously computed cubic local correction therefore satisfies

\[
d_0(F^{**})=0.
\tag{2}
\]

The same proof applies to a formal regular microdifferential object with
the canonical lattice properties used below. The cubic-specific
comparison proved in `cubic_real_complex_microlocal_comparison.md`
also gives the following consequence.

**Corollary for real microsheaves.** A finite constructible complex
microsheaf germ in the real contactification, supported on the
Legendrian lift of this cubic and with a generic rank-one microstalk in
one degree, cannot have the trivial normalized microline on `U`.
Equivalently, use the half-form trivialization `M2|U` and write `ell`
for the resulting ordinary rank-one local system. Let `M` be the
reflexive extension of `M2|U tensor (ell tensor_C O_U)`. Then `M` has
type `M0` or `M1`, and

\[
\boxed{d_0(M)=0.}
\tag{2a}
\]

Here the reflexive extension exists: the fundamental group of the
punctured cubic is `mu3`, so its rank-one complex local systems have
finite monodromy, and their associated lines are precisely the three
quotient-character module types. The same conclusion holds after any
holomorphic symplectic identification with this cubic germ. Indeed,
such an identification lifts locally to a contact identification by
an exact change of primitive, preserving the canonical Maslov datum.

The corollary imposes no bound on the ordinary stalk dimensions of a
sheaf representative. It concerns complex coefficients. Neither the
theorem nor this corollary asserts a characteristic-independent
transfer, or that a `p`-adic representation supplies the required full
singular object.

The theorem does **not** assume that `F` itself is reflexive. The
possibility of a finite-colength symbol inside `M2` is included in the
proof.

## 1. The canonical lattice and its central-parameter pushforward

Let `Ncal` be the canonical regular `E(0)` lattice. We use the following
precise properties.

* It is coherent, generates the holonomic module, and is preserved by
  every order-one microdifferential operator whose principal symbol
  vanishes on `Lambda`.
* Its symbol `Ncal/Ncal(-1)` is a coherent torsion-free rank-one
  `O_Lambda` module.

These are [Neto--Silva, Theorems 2.3 and
2.7](https://msp.org/pjm/2002/207-2/pjm-v207-n2-p11-p.pdf).
The first theorem is their stated consequence of Kashiwara--Kawai,
Theorem 5.1.6; their notation `I_Lambda` is defined just before
Proposition 2.1. If needed, first complete the lattice for its
negative-order filtration.

In the standard contact chart put

\[
h=\partial_t^{-1},\qquad
\widehat W(0)=\rho_*\widehat E_{\partial_t}(0).
\]

Here the subscript denotes operators commuting with `partial_t`.
This is the usual formal WKB algebra; its parameter `h` is central.
The relation with microdifferential operators is recalled in
[D'Agnolo--Schapira, Section 7](https://arxiv.org/pdf/math/0506064).

Since `h` is elliptic of order `-1`, it is injective on the lattice and
`h Ncal=Ncal(-1)`. All the underlying sheaves in this filtration are
supported on the closed set `Lambda`. Direct image by `rho` is exact
on this category of sheaves: restriction to `Lambda` identifies it
with sheaves on `Y`, because `rho|Lambda` is a homeomorphism. Consequently

\[
Q:=\rho_*\widehat{Ncal},\qquad
Q/hQ=\rho_*(Ncal/Ncal(-1))=:F.
\tag{3}
\]

In particular, reduction commutes with this direct image. This is not
an extension by `j_*` across a deleted point.

Direct image commutes with inverse limits, so `Q` is `h`-complete. All
its successive `h`-graded pieces are coherent `O_Y` modules, and
`h` is injective. The formal coherence criterion
[Kashiwara--Schapira, Theorem
1.2.5(iv)](https://arxiv.org/pdf/1003.3304) now shows that `Q` is coherent
over `W_hat(0)`. Thus an actual regular microdifferential object supplies
a coherent central-parameter lattice with a torsion-free rank-one
symbol. No reflexive replacement of that lattice has been made.

The smooth half-form normalization used in the statement is compatible
with (3): the proof of D'Agnolo--Schapira's Theorem 6.1 constructs the
simple generators with symbols equal to local square roots of canonical
forms and has symbol transition functions given by those roots
(equation (6.1)). Their Theorem 9.1 and Corollary 9.2 give the corresponding
WKB description. With the fixed local ambient trivializations, a
trivial normalized microline therefore has symbol `M2|U`; normality
then gives `F**=M2`.

## 2. The invariant operators

In the polarization with positions `(a,b)`, put

\[
d=h\partial_a,\qquad c=-\frac h3\partial_b.
\]

The symmetrized quadratic moment maps are

\[
E=3bh\partial_a-\frac{h^2}{3}\partial_b^2,\qquad
F_{\rm op}=-ah\partial_b-3b^2,\qquad
H=h(3a\partial_a+b\partial_b+2).
\tag{4}
\]

Their classical symbols are the three Hessian quadrics defining `Y`.
Set

\[
e=E/h,\qquad f=F_{\rm op}/h,\qquad H_0=H/h.
\]

Direct calculation gives

\[
[H_0,e]=-2e,\qquad [H_0,f]=2f,\qquad [e,f]=H_0.
\tag{5}
\]

Thus `-f,e,H0` are the raising, lowering, and Cartan operators of
`sl2`. Viewed as contact microdifferential operators, `e,f,H0` have
order one and principal symbols equal to `tau` times moment-map
components. Their symbols vanish on `Lambda`, so they preserve the
canonical lattice and hence `Q`. They commute with `h`. Their
commutators with `a,b,c,d` are linear combinations of these coordinates.
All of these statements are exact identities, not identities modulo
`h`.

## 3. A finite commutative base and the relevant completion

We take one extra completion explicitly, to avoid confusing a complete
sheaf with a complete analytic stalk. At the vertex let

\[
N=\varprojlim_n Q_0/h^nQ_0.
\]

The short exact sequences between these quotients have surjective
transition maps. Since `h` is injective on `Q_0`, their inverse limits
show that `h` is injective on `N` and

\[
N/hN=F_0.
\tag{6}
\]

Choose the finite cotangent projection used in the explicit cubic
calculation, for example

\[
x=a+d,\qquad y=b+2c,\qquad p=d,\qquad q=-3c.
\]

Its only point over `(0,0)` on `Y` is the vertex. Its degree is three.
The symbol `F_0` is finite over `R0=C{x,y}`. Lift finitely many
`R0` generators of `F_0` to `N`. Successive reduction modulo `h`,
followed by completeness, shows that these lifts generate `N` over the
commutative Noetherian ring

\[
R=R_0[[h]].
\]

This is the elementary complete Nakayama argument; it does not assert
freeness.

Let `m=(x,y,h)` in `R`, and let `I` denote the two-sided ideal of the
polynomial Weyl subalgebra generated by `a,b,c,d,h`. We use its action
to form `I^rN`. The `m`-adic and `I`-adic topologies on `N` coincide.
Indeed, `m^rN` is contained in `I^rN`. Conversely, the operators `p,q`
preserve `m^rN`, since their commutators with its coefficients lie in
`h m^(r-1)`, which is contained in `m^r`. On the finite-dimensional
quotient

\[
V_r=N/m^rN,
\]

the ideal `I` is nilpotent modulo `h`: the classical support of this
quotient is only the vertex. Thus `I^sV_r` is contained in `hV_r` for
some `s`. Because `h` is central and `h^rV_r=0`, it follows that
`I^(sr)V_r=0`. This proves the reverse continuity for every `r`.

It follows that

\[
\widehat N:=\varprojlim_rN/I^rN
\simeq N\otimes_R\mathbf C[[x,y,h]].
\tag{7}
\]

This is ordinary completion of a finite module over a commutative
Noetherian local ring. It is exact and preserves injectivity by `h`.
Moreover

\[
\widehat N/h\widehat N\simeq\widehat{F_0},
\tag{8}
\]

where the right-hand side is the ordinary completion of the coherent
symbol at the vertex. The completed symbol is torsion-free on the
completed normal cubic cone. Since `a` is nonzero in its domain,
`a` acts injectively on (8). Reducing successively modulo `h` and using
`h`-separatedness then shows that `a` acts injectively on `N_hat` too.

## 4. The classical SL2 action on a putative M2 hull

Assume for contradiction that `F**=M2`. The `sl2` action on `F`
has the prescribed derivation action on `O_Y`, by the commutator
identities in Section 2. Such an action extends to the reflexive hull:
one may extend it first to the dual by

\[
(X\cdot\varphi)(s)=X(\varphi(s))-\varphi(X\cdot s)
\]

and then dualize again. Complete at the vertex.

Compare this action on `M2_hat` with its natural action on polynomial
semi-invariants. Their difference is a Lie algebra one-cocycle with
values in

\[
\operatorname{End}_{\widehat O_Y}(\widehat M_2)
=\widehat O_Y
=\prod_{n\geq0}\operatorname{Sym}^{3n}(\mathbf C^2).
\tag{9}
\]

Whitehead's lemma applies to each finite-dimensional factor.
Since `sl2` is finite-dimensional, its cochain complex with coefficients
in this product is the product of the cochain complexes. Hence `H1`
vanishes. The cocycle is `X -> X(g)` for a formal function `g`.
Its constant component can be chosen zero, so `exp(-g)` is a well-defined
formal unit. Changing the identification with `M2_hat` by this unit
makes the action the natural one.

Consequently the irreducible types that can occur in the completed
symbol, or any finite continuous quotient of it, have highest weights

\[
2,5,8,\ldots,3N+2,\ldots.
\tag{10}
\]

Here there is no assumption that `F=M2`. To see the assertion for
finite quotients of `F_hat`, use the inclusion `F_hat -> M2_hat` and
commutative Artin--Rees: any such quotient factors through a finite
jet subquotient of `M2_hat`. Each finite jet of `M2_hat` is a finite
direct sum of the representations in (10).

## 5. A finite highest-weight vector in the completed lattice

The quotient `N/IN` is nonzero by Nakayama; equivalently it is the
nonzero quotient `F_0/m_Y F_0`. By Section 4 it contains an irreducible
`sl2` representation of highest weight `m=3N0+2` for some integer
`N0 >= 0`.

Every quotient `N/I^rN` is finite-dimensional over `C`, and is preserved
by `e,f,H0`. In characteristic zero it is a semisimple `sl2` module.
The transition maps are surjective, so the chosen irreducible summand
can be lifted compatibly through these quotients. Passing to the inverse
limit gives a nonzero highest vector `v` in `N_hat` satisfying

\[
fv=0,\qquad H_0v=(3N_0+2)v,\qquad e^{3N_0+3}v=0.
\tag{11}
\]

This argument uses only finite-dimensional semisimplicity and inverse
limits. It does not use an analytic `SL2` action, an integration of
Lie algebra operators, or Peter--Weyl approximation.

## 6. The Weyl identity contradicts finite dimensionality

Restrict to the polynomial Weyl subalgebra acting on `N_hat`, and invert
`h` and `a`. Localization at the position coordinate `a` is the usual
Ore localization of this Weyl algebra. The map on the module is
injective because both `a` and `h` act injectively, as proved in
Section 3. Thus `v` remains nonzero.

The first two equations of (11), together with (4), give

\[
\partial_bv=-\frac{3b^2}{ah}v,\qquad
\partial_av=\left(\frac{N_0}{a}+\frac{b^3}{a^2h}\right)v.
\tag{12}
\]

These are identities in the localized module. No analytic exponential,
choice of horizontal graph generator, or convergence assertion is
needed.

Write `m=3N0+2`. Repeated application of `e` to (12) gives

\[
e^nv=\sum_{k=0}^{\lfloor n/3\rfloor}
C_{n,k}h^kb^{n-3k}a^{-n+k}v,
\]

where

\[
C_{n+1,k}=(m-n-3k)C_{n,k}
-\frac{(n-3k+3)(n-3k+2)}3 C_{n,k-1}.
\tag{13}
\]

Its closed formula is

\[
C_{n,k}=\frac{(-1)^kn!}{9^kk!(n-3k)!}
\prod_{\substack{0\le j<n\\j\notin\{2,5,\ldots,3k-1\}}}(m-j).
\tag{14}
\]

For completeness, substituting (14) into (13), cancelling the common
product and factorial, leaves

\[
m-n-3k+\frac{3k}{n-3k+1}(m-3k+1)
=\frac{n+1}{n-3k+1}(m-n).
\]

The boundary `n+1=3k` follows directly from the second term of (13).
Thus induction proves (14) for all allowed `n,k`.

At `n=3N0+3`, every term with `k <= N0` contains the zero factor
`m-m`. The only remaining term gives

\[
\boxed{
e^{3N_0+3}v=
(-1)^{N_0+1}
\frac{((3N_0+2)!)^2}{3^{3N_0+1}(N_0!)^2}
h^{N_0+1}a^{-2N_0-2}v\ne0.
}
\tag{15}
\]

This contradicts the last equation of (11). It proves (1).

## 7. The local correction and limits of the result

For this cone the resolution calculation gives

\[
d_0(M_j)=\frac{j(j-1)}6,
\qquad (d_0(M_0),d_0(M_1),d_0(M_2))=(0,0,1/3).
\]

Thus (1) proves (2). The theorem supplies a genuine restriction imposed
by a full regular holonomic singular object, stronger than the
smooth-locus half-form gerbe or character alone.

The proof depends on characteristic zero, especially finite-dimensional
`sl2` semisimplicity and the nonzero factorial coefficient in (15).
It does not provide a characteristic-independent or uniform
large-characteristic argument. It also does not identify a finite-field
building/norm-lattice construction with the regular holonomic complex
category appearing in the hypothesis.

The result is specific to the embedded cubic cone. It is not a general
relative index theorem for arbitrary normal Lagrangian surface
singularities.
