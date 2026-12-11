# Bounded fibre monodromy in arbitrary genus

The subsequent [total orbifold polynomial theorem](bounded_fibre_total_orbifold_polynomial.tex)
proves the forward realization for every rank and every determinant-one
bounded-fibre system. The componentwise determinant comparisons below
remain valid; the total-polynomial argument removes their restrictions.

Let \(f:X\to\mathcal D\) be an orbicurve pencil with connected fibres,
\(\Gamma=\pi_1(X)\), \(N=\ker(\Gamma\to\Pi)\), and
\(\Pi=\pi_1^{\rm orb}(\mathcal D)\). A modification of the projective
manifold \(X\) is allowed. Let \(\rho\) be a classical semisimple
\(\mathrm{SL}_r\)-representation over a finite extension of \(\mathbb Q_p\)
such that \(\rho(N)\) is bounded. The pencil has its effective
multiplicities. Use compatible rank-one differential normalizations.

**Theorem.** The spectrum of \(\rho\) has a complex determinant-one
realization in each of the following cases.

1. The representation is absolutely irreducible.
2. The odd part of \(r\) is coprime to
   \(\lvert H_1(X,\mathbb Z)_{\rm tors}\rvert\).
   This includes every power of two in every genus and every rank on
   \(X\) with torsion-free \(H_1\).
3. More generally, let \(n_i\) denote the dimensions of the absolutely
   irreducible constituents, counted separately. In (2), one may replace
   \(r\) by \(\gcd_i(n_i)\). There is also no restriction if all the
   Clifford multiplicities \(t_i\) defined below are even, or if all are
   odd.

If \(N\) is finitely generated, the conclusion in case (2) extends to
every Berkovich character having a bounded-\(N\) realization. Cases
(1) and (3) extend to the analytic closure of the indicated classical
loci. This statement is pointwise in a given pencil.

## 1. Each even multiplicity has an exact determinant replacement

Use the Clifford decomposition in the
[bounded-fibre note](bounded_fibre_orbicurve_hitchin_realization.tex).
For an absolutely irreducible constituent choose an \(N\)-isotype \(W\)
with stabilizer \(G\subset\Gamma\). The constituent is
\(\operatorname{Ind}_G^\Gamma W\). Write \(W=U\otimes M\) on \(N\),
\(s=\dim U,\ t=\dim M\). Its projectivization is
\(\alpha\otimes\tau\), where \(\alpha:G\to\mathrm{PGL}_s\) is bounded
and \(\tau:G/N\to\mathrm{PGL}_t\) is a representation of the finite
orbicurve cover \(\mathcal D'\) corresponding to \(G/N\). The trace-free
spectrum on this cover is the spectrum of \(\tau\) repeated \(s\) times.
The scalar sheet is the real harmonic character with periods
\((st)^{-1}\log|\det W|\), with the common rank-one conversion.

Fix a single coefficient embedding \(\sigma\) into \(\mathbb C\) for the
whole representation and all its finite central lifts. Put
\[
   \Phi(z)=\sigma(z)|\sigma(z)|^{-1}|z|_K^c.
\]
We claim that if \(t\) is even the whole block admits complex
realization with **exact flat determinant** \(\Phi(\det W)\). The
virtually abelian case is already covered by the main bounded-fibre
theorem. We henceforth suppose the orbifold hyperbolic.

If the trace-free spectrum of \(\tau\) is realized in its original
complex projective lifting class, use the original simultaneous
central extension for \(\alpha,\tau\), a zero-spectrum complex
replacement of \(\alpha\) in its original class, and the character
\(\Phi\circ\chi\) on that extension. This gives exactly
\(\Phi(\det W)\) by the linear assembly lemma in the bounded-fibre
note. Generic realizations in this same class suffice: assemble first
on the smooth stabilizer cover of \(X\), keeping the flat determinant
fixed throughout. Properness of the Dolbeault Hitchin map and
closedness of the flat-determinant fibre under nonabelian Hodge then
give the limiting realization.

For even \(t\ge4\), choose the near-balanced space \(\mathcal W\) for
the original central class of \(\tau\). The nonzero-cluster inertia
bound puts its actual spectrum in \(\mathcal W\). If \(\mathcal W\)
contains a generically irreducible polynomial, the weighted companion
theorem gives the required same-class generic construction. This
always holds in coarse genus \(\ge2\). In genus one the only remaining
case is rank four with one involution, in which all sheets are
individual holomorphic one-forms on the coarse elliptic curve.
[Genus-one classification](genus_one_orbicurve_spectral_realization.md)

For coarse genus zero write \(\Delta\) for the degree of the adjusted
determinant coefficient line. If \(\Delta>0\), an Eisenstein polynomial
at a simple unmarked zero gives an integral point. If \(\Delta=0\),
the base either contains an integral point or is one of the six
composed pencils. **Every** composed pencil has a generic stable
projective realization in the full original central class. This includes
the coarse component of its class. Apply the same-class assembly on
the stabilizer cover before taking limits.
[Pencil reduction](genus_zero_near_balanced_spectral_realization.md) ·
[Six-signature classification and prescribed-class gluing](composed_pencil_classification_and_central_gluing.md)

If \(\Delta<0\), the degree-\(t\) trace-free determinant coefficient
vanishes identically. The polynomial is \(\lambda Q(\lambda)\) for a
trace-free degree-\(t-1\) orbifold polynomial. Its rank is odd, so the
orbifold Hitchin section gives a genuine complex \(\mathrm{SL}_{t-1}\)
realization. Add the trivial line, obtaining a rank-\(t\) system with
the required sheets. Take \(s\) copies, pull them back to the
stabilizer cover of \(X\), and multiply the whole system by the
positive character \(|\det W|_K^{c/(st)}\). Twist **one distinguished
line summand** by the unitary character
\(\sigma(\det W)/|\sigma(\det W)|\). Its flat determinant is now
exactly \(\Phi(\det W)\) and the entire spectrum is unchanged. In the
exceptional elliptic case above use the diagonal harmonic lines with
the specified holomorphic forms, obtained from exponentiated real
harmonic periods. Their product is the trivial character by trace
freeness. The same distinguished-line correction applies. These
constructions require no same-class projective representative of
\(\tau\). [Odd-rank orbifold section](odd_rank_orbicurve_hitchin_section.md)

For \(t=2\) the same near-balanced alternative follows directly.
In coarse genus at least two the determinant coefficient line has
an unmarked simple-zero section. In coarse genus one this holds if
its degree is at least two. Otherwise its effective pole divisor has
degree at most one and all sections as meromorphic functions are
constant, so both sheets are honest multiples of an elliptic form.
In coarse genus zero every nonzero quadratic in the allowed space
gives an integral spectral polynomial, since a rational root whose
square is holomorphic would be a holomorphic orbifold one-form, and
these are all zero. The zero datum splits into two trivial lines.

## 2. Assembly for mixed multiplicities

Choose a group retraction \(u:U(1)\to\mu_{2^\infty}\), available by
divisibility of the Prüfer \(2\)-group, and write \(A=\ker u\).
This is a divisible direct summand of \(U(1)\) with no \(2\)-torsion,
so squaring on \(A\) is an automorphism. Set
\[
   \Phi_2(z)=u(\sigma(z)/|\sigma(z)|)\,|z|_K^c.
\]
Both \(\Phi,\Phi_2\) preserve the sign \(-1\). If \(t\) is odd,
the exact determinant replacement by \(\Phi_2(\det W)\) is
Corollary 3 of the bounded-fibre note (label \(\texttt{oddmult}\)).
Indeed use the rank-\(t\) orbifold companion for \(\tau\), take \(s\)
copies, multiply the real scalar of all copies, and twist one copy by
the unique \(t\)-th root in \(\mu_{2^\infty}\) of the desired
unitary determinant.

Apply the even or odd replacement to each block and induce. The
determinant of an induced action is the permutation sign to power
\(st\) times the product of the determinants at its transporters.
Consequently each constituent of dimension \(n_i=[\Gamma:G]st\)
has determinant \(D_i=\Phi(\det\rho_i)\) in the even case and
\(D_i=\Phi_2(\det\rho_i)\) in the odd case. If there is just one
constituent, its determinant is \(1\) in either construction. The same
holds for the direct sum if all multiplicities have the same parity.
In general the residual determinant \(D=\prod_iD_i\) takes values in
\(A\), because its modulus is one and its projection by \(u\) is
trivial.

Set \(d=\gcd_i n_i\). The obstruction to twisting the constituent
determinants to have product one vanishes when \(D^{-1}\) admits a
\(d\)-th root \(L\) in \(\operatorname{Hom}(\Gamma,A)\): take
Bézout integers \(b_i\) with \(\sum_i n_i b_i=d\) and twist the
constituents by \(L^{b_i}\). These twists are unitary. On the free
part of \(\Gamma^{\rm ab}\) the root exists by divisibility.
On its finite torsion part the image in \(A\) has odd order, so
raising to \(d\) is invertible on that image whenever the odd
part of \(d\) is coprime to the order of
\(H_1(X,\mathbb Z)_{\rm tors}\). This proves the assertions for
classical points. In case (2) the condition is independent of the
decomposition. The bounded-\(N\) strict affinoid density construction
of the bounded-fibre note and closedness of the complex image apply
to every indicated analytic point.

For the componentwise construction alone, an odd-primary finite
determinant character on \(\Gamma^{\rm ab}\) can lack a \(d\)-th root.
In the exceptional genus-zero case in which this matters, a sheet of
the total polynomial is zero. The total orbifold polynomial theorem
uses that sheet to realize the full system with determinant one.
