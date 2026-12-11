# Stable gluing of two even-degree spectral factors

5 September 2026.

This completes the even-degree/even-block-count case left by
[the genus-zero pencil reduction](genus_zero_near_balanced_spectral_realization.md).
The construction gives a stable Higgs bundle with trivial determinant
by gluing the two factors along a torsion quotient. It does not require
individual linear lifts of their projective local systems.

## 1. The precise pair-gluing theorem

Let \(\mathcal C\) be a smooth connected proper effective complex
orbicurve, and write \(K=K_{\mathcal C}\). Assume
\(\delta=\deg K>0\). Let \(d\ge2\) be even and let
\[
 0\ne q\in H^0(\mathcal C,K^d),\qquad D=\operatorname{div}(q).
 \tag{1}
\]
The divisor \(D\) can be nonreduced and can contain stacky points.
Choose distinct nonzero constants \(\alpha,\beta\in\mathbb C\).
Assume that the two binomials
\[
 P_\alpha(\lambda)=\lambda^d-\alpha q,\qquad
 P_\beta(\lambda)=\lambda^d-\beta q
 \tag{2}
\]
are irreducible over the function field, after a rational
trivialization of \(K\).

**Theorem.** There is a stable degree-zero
\(\mathrm{SL}_{2d}\)-Higgs bundle on \(\mathcal C\) with
characteristic polynomial \(P_\alpha P_\beta\). Its underlying
bundle is explicitly
\[
 F=K^{d/2}\oplus K^{-d/2}
       \oplus\bigoplus_{j=1}^{d-1}
                   \left(K^{d/2-j}\right)^{\oplus2}.
 \tag{3}
\]
In particular it corresponds to a semisimple complex
\(\mathrm{SL}_{2d}\)-local system.

No smoothness or normality is assumed for the spectral curves in
(2). Irreducibility is the only spectral hypothesis used in the
stability argument.

## 2. Construction and determinant

For \(c=\alpha,\beta\), the spectral algebra of \(P_c\) has underlying
vector bundle
\[
 H_c=\bigoplus_{j=0}^{d-1}K^{-j}.
 \tag{4}
\]
Its Higgs field is multiplication by the tautological spectral
coordinate. In the usual companion description, multiplication
sends the \(j\)-th summand to the next summand, while the final
entry is multiplication by \(c q\).

There is a surjective Higgs morphism
\[
 \epsilon_c:H_c\longrightarrow\mathcal O_D,
 \tag{5}
\]
given by taking the constant coefficient and restricting it to
\(D\). Give \(\mathcal O_D\) the zero Higgs field. Formula (5) is
Higgs-linear: the constant coefficient of the product by
\(\lambda\) is divisible by \(q\), and so vanishes in
\(\mathcal O_D\). Equivalently, this is the spectral-algebra
quotient obtained by setting \(\lambda=0\) and \(q=0\).

Define
\[
 0\longrightarrow E\longrightarrow H_\alpha\oplus H_\beta
   \xrightarrow{\epsilon_\alpha-\epsilon_\beta}
   \mathcal O_D\longrightarrow0.
 \tag{6}
\]
This is a Higgs-invariant kernel. It is a vector bundle, including
when \(D\) is nonreduced: the map on the two constant summands is
the difference map
\(\mathcal O^2\to\mathcal O_D\), whose kernel is
\(\mathcal O\oplus\mathcal O(-D)\). Thus
\[
 E\simeq\mathcal O\oplus\mathcal O(-D)
      \oplus\bigoplus_{j=1}^{d-1}(K^{-j})^{\oplus2}.
 \tag{7}
\]
The section \(q\) identifies \(\mathcal O(D)\simeq K^d\).
Consequently
\[
 \det E=K^{-d(d-1)}\otimes\mathcal O(-D)=K^{-d^2}.
 \tag{8}
\]
Because \(d\) is even, tensoring \(E\) with the zero-Higgs line
\(K^{d/2}\) gives the bundle \(F\) in (3), with
\[
 \det F=\det E\otimes(K^{d/2})^{2d}\simeq\mathcal O.
 \tag{9}
\]
Here tensoring a Higgs bundle by a line with zero Higgs field is an
algebraic operation; the line is not claimed to be flat.

At the generic point, (6) is the direct sum \(H_\alpha\oplus H_\beta\).
Thus both \(E\) and \(F\) have polynomial \(P_\alpha P_\beta\).
Their Higgs trace is zero since \(d\ge2\).

## 3. Stability

Orbifold degrees are additive in (6). The degree of its torsion
quotient is the divisor degree
\(\deg\mathcal O_D=\deg D=d\delta\). Hence
\[
 \deg H_c=-\frac{d(d-1)}2\delta,\qquad
 \deg E=-d^2\delta,\qquad \deg F=0.
 \tag{10}
\]

The irreducible polynomials \(P_\alpha\) and \(P_\beta\) are
distinct and therefore coprime. Their characteristic algebra over
the function field is a product of two degree-\(d\) fields, and
the generic module of \(E\) has rank one over each field. A
Higgs-invariant generic subspace is a submodule over this
characteristic algebra. Its only nonzero proper possibilities
are the two field factors, each of rank \(d\).

The saturation associated with the first factor is
\[
 E_\alpha=\ker(H_\alpha\to\mathcal O_D)
       \subset E.
 \tag{11}
\]
Indeed it is the intersection of \(E\) with the first generic
factor, and \(E/E_\alpha\simeq H_\beta\) is locally free:
surjectivity follows by lifting the value of any section of
\(H_\beta\) through the surjective map \(\epsilon_\alpha\).
The same argument gives \(E_\beta\). Their degrees are
\[
 \deg E_c=-\frac{d(d-1)}2\delta-d\delta
          =-\frac{d(d+1)}2\delta.
 \tag{12}
\]
After tensoring with \(K^{d/2}\), either invariant saturated
rank-\(d\) subbundle has degree
\[
 -\frac{d(d+1)}2\delta
       +d\frac d2\delta
   =-\frac d2\delta<0.
 \tag{13}
\]
Any invariant subsheaf with this generic subspace is contained in
its saturation and has no larger degree. There are no other
proper invariant generic subspaces. Equations (9), (10), and
(13) prove stability and degree zero.

The standard orbifold nonabelian Hodge correspondence then gives
the asserted complex local system. For a primary equivariant
formulation, see
[Alessandrini--Lee--Schaffhauser, Section 3.3, especially the discussion
of Simpson's Theorem 1 before their Theorem 3.18 and Proposition
3.20](https://arxiv.org/pdf/1811.05366).
One can work on a finite smooth Galois orbifold cover, apply the
equivariant degree-zero correspondence, and descend its harmonic
metric and connection. The determinant trivialization in (9) is
part of the equivariant data, so determinant normalization gives
an actual \(\mathrm{SL}_{2d}\)-connection. This is the
determinant-normalized vector-bundle argument already used in
[the odd-rank construction](odd_rank_orbicurve_hitchin_section.md).
Only equivariant stability is asserted on the cover; ordinary
stability after that finite pullback is not needed.

## 4. Completing every even/even composed pencil

In the remaining genus-zero case, the preceding pencil analysis
provides a primitive nonzero differential \(q_d\) and writes
\[
 r=e d,\qquad
 P(\lambda)=\lambda^r+c_1q_d\lambda^{r-d}
                +\cdots+c_e q_d^e,
 \tag{14}
\]
with both \(d\) and \(e\) even. A general member factors as
\[
 P(\lambda)=\prod_{j=1}^e(\lambda^d-\alpha_jq_d),
 \tag{15}
\]
with distinct nonzero \(\alpha_j\). Each binomial is integral by
the primitive-differential argument in
[the genus-zero note, Section 4](genus_zero_near_balanced_spectral_realization.md).

Pair the \(e\) factors in (15). Applying the theorem to each pair
and taking their direct sum gives a polystable degree-zero
\(\mathrm{SL}_r\)-Higgs bundle on \(\mathcal C\), hence a
semisimple complex local system. Its pullback along any
holomorphic \(f:X\to\mathcal C\), with \(X\) smooth projective,
has the prescribed pulled-back characteristic polynomial.

General tuples form a dense subset of (14). Properness of the
ordinary zero-Chern Hitchin map on \(X\) includes all limits,
including repeated or zero factors. Thus every datum (14) is
realized on \(X\). The limiting argument uses ordinary projective
\(X\)-moduli; no extra properness assertion about an orbifold
stable moduli space is needed.

This proof constructs trivial determinant on the orbicurve
itself at general points. It does not preserve, divide, or
cancel by assumption the reference arithmetic central class.
That class is unnecessary in this remaining even/even case.

## 5. Consequence and limits

**Corollary (all hyperbolic-orbicurve factorizations).**
Let \(X\) be a smooth projective complex variety, let \(L\) be a
characteristic-zero non-Archimedean local field with finite
residue field, and let \(V\) be a semisimple \(L\)-local system
of rank \(r\) on \(X\). Suppose its projectivization factors
through a holomorphic \(f:X\to\mathcal C\), where \(\mathcal C\)
is a compact hyperbolic effective orbicurve. Use the descended
actual harmonic-building map, and assume, as in the
factorization setting of the linked notes, that its holomorphic
trace-free spectral datum pulls back to that of \(V\).
Then a semisimple complex local system on \(X\) has exactly the
same spectral datum as \(V\).

For odd rank this is the odd-rank construction. In even rank,
positive coarse genus is covered by the genus-one and
near-balanced higher-genus results. In coarse genus zero,
the determinant-degree and Bertini reductions give an integral
spectral curve or reduce to a composed pencil. Odd degree and
odd block count were already treated; Section 4 treats the
remaining even/even case. These results are linked together in
[the genus-zero note](genus_zero_near_balanced_spectral_realization.md).
Finally restore an arbitrary scalar trace by tensoring the
realized Higgs bundle on \(X\) with a topologically trivial
Higgs line. Rank one is immediate.

All ranks, residue primes, and spectral cycles are covered
under these factorization and descending-differential
hypotheses.

This is not a theorem that every higher-rank representation of
a smooth projective variety factors through an orbicurve. It
does not settle arbitrary higher-dimensional spectral supports,
or identify a local Riemann--Roch defect for an independently
prescribed spectral module.

The original quartic example
[has a separate concrete description](quartic_orbifold_pencil_spectral_gluing.md):
when the signature is \((2,2,2,3)\), \(d=2\), and \(D\) is the
single stacky divisor of order three, (6) is the gluing of the
two branches of an orbifold tacnode at their values. The
general construction needs neither that local singularity
model nor reducedness of \(D\).
