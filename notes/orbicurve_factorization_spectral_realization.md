# Spectral realization for every compact-orbicurve factorization

5 September 2026.

This note assembles the completed curve arguments and makes explicit
why factorization of the representation gives the required factorization
of its actual harmonic spectral datum. It imposes no condition on
spectral singularities, multiplicities, or the residue prime. The
factorization of the representation is a hypothesis; it is not asserted
for an arbitrary surface representation.

## 1. The theorem

Let \(X\) be a connected smooth projective complex variety, let \(K\)
be a finite extension of \(\mathbb Q_p\), and let
\[
 \rho:\pi_1(X)\longrightarrow\mathrm{GL}_r(K)
\]
be semisimple. Suppose that, possibly after a smooth projective
modification \(b:X'\to X\), its projectivization factors as
\[
 \overline{\rho}\circ b_*=\psi\circ f_*,
 \qquad
 f:X'\longrightarrow\mathcal C,\qquad
 \psi:\pi_1^{\mathrm{orb}}(\mathcal C)
                     \longrightarrow\mathrm{PGL}_r(K),
 \tag{1}
\]
where \(\mathcal C\) is a smooth proper effective complex orbicurve.

**Theorem.** There is a semisimple complex local system on \(X\) with
the same Hitchin datum as \(\rho\), including all generic spectral
multiplicities.

The theorem asks for equality of the Hitchin point. It does not retain
the arithmetic inertia, the monodromy group, or a chosen coherent
spectral module. In particular it does not assert a pointwise
Riemann--Roch correction identity.

## 2. Reductive factorization and the actual spectral datum

If the coarse map of \(f\) is constant, its projective image lies in a
finite stabilizer. Its trace-free building differential is zero, and
the scalar construction in Section 5 proves the theorem.

Otherwise let \(H=f_*\pi_1(X')\). The connected orbifold cover
\(\mathcal C_H\to\mathcal C\) associated to \(H\) admits a holomorphic
lift of \(f\). The lift is nonconstant and its source is compact. Its
image is therefore both open and closed in the connected coarse
curve of \(\mathcal C_H\), so the image is all of it and the cover is
compact. Consequently the cover has finite degree. Replace
\(\mathcal C\) by \(\mathcal C_H\). Now \(f_*\) is surjective and
\(\psi\) has exactly the same image as \(\overline\rho\).
Its Zariski closure is reductive.

For a hyperbolic or Euclidean \(\mathcal C\), choose a finite smooth
Galois orbifold cover \(C_1\to\mathcal C\), with group \(A\).
The flat building bundle on \(C_1\) for
\(\psi|_{\pi_1(C_1)}\) has a nonempty space of energy-minimizing
sections. Choose an \(A\)-invariant metric on \(C_1\).
Its \(L^2\) section space is a complete CAT(0) space. Energy is lower
semicontinuous and geodesically convex, so the minimizer set is
nonempty, closed, convex, and complete. The full representation
\(\psi\), not just its restriction, defines an isometric \(A\)-action
on this set. A finite orbit has a unique circumcenter in the
minimizer set. That center is \(A\)-fixed.

The harmonic representative of this section is continuous, so its
almost-everywhere equivariance is actual equivariance. It gives a
\(\psi\)-equivariant harmonic building map on the orbifold universal
cover. On a curve this map is pluriharmonic. The energy convexity
input is [Korevaar--Schoen, Section 2.6, especially (2.6ii)](https://intlpress.com/site/pub/files/_fulltext/journals/cag/1993/0001/0004/CAG-1993-0001-0004-a004.pdf).
Existence, regularity, and holomorphic pullback are the projective
building-map results recalled in
[Deng--Mese, Theorem A](https://ydeng.perso.math.cnrs.fr/harmonic2.pdf).

This construction gives an orbifold holomorphic trace-free datum
\[
 q=(q_2,\ldots,q_r),\qquad
 q_k\in H^0(\mathcal C,K_{\mathcal C}^{\,k}).
 \tag{2}
\]
Its pullback is the actual trace-free datum of \(\rho\) on \(X'\).
To verify this last assertion, base change by \(C_1\to\mathcal C\).
The resulting cover of \(X'\) is finite étale, hence smooth and
projective. Pulling back the curve map and pulling back the original
building map give two pluriharmonic maps for the same representation.
[Deng--Mese, Theorem B](https://ydeng.perso.math.cnrs.fr/harmonic2.pdf)
puts them locally in a common apartment on a dense open set and says
that they differ there by a translation.

In that same apartment, each standard trace-free weight of
\(\mathrm{PGL}_r\) therefore has the same differential for the two
maps. Changing an apartment chart only permutes those weights.
All their symmetric characteristic tensors agree, with
multiplicities; equality extends holomorphically and descends
through the finite étale cover. Thus the comparison retains the
full standard spectral datum, not merely the energy density.

For a spherical orbicurve the projective image is finite and the
trace-free datum is again zero. These cases include bad spherical
orbifolds; a smooth orbifold cover is not being asserted for them.
The classification and fundamental-group assertions are recalled in
[Corlette--Simpson, Section 2](https://math.univ-cotedazur.fr/~carlos/preprints/classifR2.pdf).

## 3. Hyperbolic orbicurves: the completed arithmetic realization

If \(\deg K_{\mathcal C}>0\), apply
[the all-rank hyperbolic factorization theorem](even_degree_pencil_spectral_gluing.md#5-consequence-and-limits).
Its descending-datum hypothesis has just been verified. Normalize its
complex output to have trace zero by tensoring with the topologically
trivial Higgs line whose field is minus its trace divided by \(r\).
The resulting datum is precisely \(f^*q\); Section 5 will restore the
original scalar part once.
Here is the dependency of that result, so that its full scope is
visible.

* Odd rank is covered by the
  [orbifold Hitchin construction](odd_rank_orbicurve_hitchin_section.md).
* In even rank and positive coarse genus,
  [near-balanced inertia](near_balanced_orbicurve_spectral_realization.md)
  and [the genus-one argument](genus_one_orbicurve_spectral_realization.md)
  construct the required complex realization. The
  [actual arithmetic norm theorem](nonzero_spectral_cluster_inertia_bound.md)
  forces the extra determinant vanishing needed when balanced
  inertia has the wrong central lifting class.
* In coarse genus zero,
  [the determinant-degree and pencil reduction](genus_zero_near_balanced_spectral_realization.md)
  either gives an integral spectral curve in the constrained
  parabolic base or a composed pencil of integral binomials
  \(\lambda^d-\alpha q_d\). The
  [weighted companion construction](weighted_companion_parabolic_realization.md)
  handles the integral case. Odd \(d\) and odd block count are
  handled in the pencil reduction. When both are even,
  [pairwise gluing](even_degree_pencil_spectral_gluing.md)
  gives stable determinant-trivial bundles for pairs of factors.

The final construction for even \(d\) is the Higgs-invariant kernel
\[
 0\longrightarrow E\longrightarrow
 \left(\bigoplus_{j=0}^{d-1}K_{\mathcal C}^{-j}\right)^{\oplus2}
 \longrightarrow\mathcal O_{\operatorname{div}(q_d)}
 \longrightarrow0,
\]
where the last arrow is difference of constant-coefficient
evaluations. Tensoring by \(K_{\mathcal C}^{d/2}\) gives trivial
determinant. Either possible proper generic invariant field factor
has saturated degree \(-d\deg(K_{\mathcal C})/2<0\).

These constructions first realize a dense set of the required
coefficient space. Properness of the ordinary zero-Chern Hitchin
map on the smooth projective source includes every limit, including
reducible and multiple spectral cycles. In the matched-class cases
the complex flat connection is lifted on \(X'\) using the reference
central lifting class. The pairwise construction gives an actual
linear flat bundle on the orbicurve itself. None of these steps
requires transfer of a full finite-field singular microsheaf.

## 4. Nonhyperbolic orbicurves in every rank

When \(\deg K_{\mathcal C}<0\), every space in (2) is zero. The
trivial rank-\(r\) Higgs bundle realizes that datum.

When \(\deg K_{\mathcal C}=0\), in fact every holomorphic orbifold
Hitchin datum has a complex \(\mathrm{GL}_r\)-realization, without
an arithmetic hypothesis. Take a finite elliptic Galois orbifold
cover \(C_1\to\mathcal C\). Its deck transformations are affine;
their derivatives lie in a cyclic group \(\mu_e\), where
\(e\in\{1,2,3,4,6\}\). Fix a nonzero one-form \(dz\) on \(C_1\).
The pulled-back coefficients in (2) are constants times \((dz)^k\).
Write their polynomial as
\[
 \prod_{i=1}^r(\lambda-a_i),\qquad a_i\in\mathbb C.
\]
The multiset of \(a_i\), including repetitions, is invariant under
\(\mu_e\). On \(\mathcal O_{C_1}^r\) put
\[
 \theta=\operatorname{diag}(a_1,\ldots,a_r)\,dz
\]
and use the constant Hermitian metric. It is a direct sum of
harmonic Higgs lines.

For a deck transformation of derivative \(\zeta\), let its action
on the fiber permute the basis labeled by \(a\) to the basis
labeled by \(\zeta^{-1}a\). Use the same cyclic permutation on
each repeated copy of a nonzero orbit, and fix the zero-root
space. This is a genuine representation of the derivative
group, hence a genuine deck linearization. It preserves the
Higgs field and metric. Translations act trivially on the fiber.
The harmonic bundle descends to \(\mathcal C\), giving the
required complex local system.

The determinant of this permutation linearization can be nontrivial;
it is unitary and does not affect the Hitchin datum. The theorem
requires a \(\mathrm{GL}_r\)-realization, so the determinant-one
adjustment used for odd rank in the earlier note is unnecessary.

## 5. Restoring the scalar part and removing the modification

Let \(\tau\in H^0(X,\Omega_X^1)\) be the trace of the original
spectral datum. Tensor the constructed trace-free harmonic bundle
by the Higgs line
\[
 (\mathcal O_{X'},b^*\tau/r).
\]
This line has a harmonic metric because holomorphic one-forms on
a smooth projective variety are closed. Tensoring adds \(\tau/r\)
to every eigenform and restores the full original datum.

A smooth projective modification induces an isomorphism on
fundamental groups. The resulting semisimple complex local system
on \(X'\) therefore descends to \(X\). Nonabelian Hodge theory
commutes with holomorphic pullback. Equality of the Hitchin data
after pullback by \(b\) implies equality on \(X\), since \(b\) is
an isomorphism over a dense open set. This proves the theorem.

## 6. Consequence and remaining scope

Combining this theorem with
[the rank-one building-differential factorization](rank_one_building_differential_orbicurve_factorization.md)
realizes every semisimple local system with unbounded, Zariski-dense
\(\mathrm{PGL}_r\) projective monodromy for which the trace-free
spectral one-forms pairwise wedge to zero. The stated adjoint-simple
irreducible projective-image extension of that factorization also
applies.

For an arbitrary projective surface the trace-free building
differential can have complex rank two. No curve factorization is
proved in that case. Also, the present existence theorem does not
retain arbitrary principal-group topological data needed for
simultaneous assembly through central covers. These are separate
remaining issues in the unrestricted objective.
