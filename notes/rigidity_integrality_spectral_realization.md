# Rigidity, integrality, and valuation approximation

Research audit, September 5, 2026. This supplements
`arbitrary_spectral_hitchin_image.md`. The question is whether the full
building spectral datum of every semisimple representation
\(\rho:\pi_1(X)\to\mathrm{GL}_r(K)\), for a finite extension
\(K/\mathbf Q_p\), belongs to the complex zero-Chern Dolbeault Hitchin
image \(B_X^r\). No preservation of the original representation or of its
character-variety component is part of this question.

The [constant-trace supplement](constant_traces_integrality_and_vertical_valuations.md)
checks one stronger integrality consequence and its limit: constant traces
on the entire fixed-determinant irreducible moduli problem are integral;
in rank two, Coccia--Litt also gives this on individual character-variety
components. Even dense integral points do not by themselves reproduce a
prescribed vertical valuation vector by a complex boundary valuation.

## 1. An individual rigid point does not give the purported obstruction

Let \(\rho\) be an irreducible rigid complex representation with finite
determinant. Its character is algebraic, and after a finite extension it
is defined over a number field. Its nonabelian Hodge correspondent
\((E,\theta)\) is fixed by Higgs scaling: a connected scaling orbit cannot
move an isolated point. Therefore its Hitchin datum is zero. This does
**not** say that \(\theta=0\); a nonunitary variation of Hodge structure
can have a nonzero nilpotent Higgs field.

If one strengthened spectral realization to require the complex
realization to lie in the component of the corresponding rigid complex
point, the following implication would be valid:

\[
 \text{component-preserving realization at every finite place}
 \Longrightarrow \text{integrality of the rigid representation}.
\]

Indeed the component has zero Hitchin datum. A building harmonic map with
*full* zero spectral datum has all its apartment differentials zero on
its regular locus, hence derivative zero almost everywhere and is
constant. Equivariance gives a bounded image in the extended
\(\mathrm{GL}_r\) building. Such an image preserves a lattice after a
finite coefficient extension. Applying this at every finite place gives
integrality. Equivalently, one can use the local-to-global lattice
criterion in the introduction to
[Esnault–Groechenig, Cohomologically rigid local systems and integrality](https://arxiv.org/pdf/1711.06436).

The original unmarked realization problem does not require the new
complex local system to belong to the isolated component. A nonzero
building datum of a hypothetical nonintegral rigid representation could
be realized on a different, positive-dimensional complex component.
Thus there is no established implication here from the original question
to Simpson's general rigid-integrality conjecture.

The distinction between rigidity and cohomological rigidity is real:
[de Jong–Esnault–Groechenig](https://arxiv.org/pdf/2206.03590) construct
rigid non-cohomologically rigid local systems on smooth projective
varieties. The known cohomologically rigid integrality theorem should
not silently be applied to all isolated points. General rigid
integrality is still described as conjectural in
[Lam–Litt, Conjecture 1.3.2 and its following paragraph](https://arxiv.org/html/2601.07933v1).

## 2. The entire zero-Hitchin-image case is already settled

For the full semisimple rank-\(r\) character variety, one has

\[
 B_X^r=\{0\}
 \quad\Longleftrightarrow\quad
 M_B(X,r)(\mathbf C)\text{ is finite}.
\]

For the forward direction, properness of the Hitchin map makes the
Dolbeault moduli space compact when its image is a point. Nonabelian
Hodge theory makes the Betti space compact as a topological space. An
affine complex variety that is compact has dimension zero, hence
finitely many points. Conversely, if the Betti space is finite, the
Dolbeault space is finite; scaling fixes all of its points, so all
positive-weight Hitchin coordinates vanish. Nilpotent structure on
these moduli spaces does not affect this argument about complex points.
The properness input is
[Simpson, Moduli of representations II, Theorem 6.11](https://www.numdam.org/item/PMIHES_1994__80__5_0.pdf).

This case supplies no new open integrality obstruction. The published
version of [Klevdal–Patrikis, §6.3](https://par.nsf.gov/servlets/purl/10323167)
explicitly proves integrality when every irreducible representation in
the relevant moduli problem is rigid. Their companion construction
produces distinct representations; since the whole set is finite,
the companions necessarily exhaust it. No preservation of
cohomological rigidity is then necessary. **Version warning:** this
section is absent from the older arXiv v2 PDF of arXiv:2009.07350.

Here is its application to \(B_X^r=\{0\}\). Finiteness in rank \(r\)
implies finiteness in each rank \(s\leq r\), by the injective operation
\(V\mapsto V\oplus\mathbf1^{r-s}\) on semisimple isomorphism classes.
In particular the rank-one character group is finite, so all determinants
are finite. The cited integrality argument applies to the irreducible
constituents in every rank \(s\leq r\). All semisimple rank-\(r\)
representations over \(p\)-adic fields are scalar extensions of these
algebraic points and are bounded at every prime. Consequently their
building spectral data are zero and have an immediate complex
realization.

Thus the unrestricted realization question is true for all primes when
the complex Hitchin image is zero. The argument uses an existing
integrality theorem; it does not manufacture integrality from the
unmarked realization conjecture.

## 3. A rigorous finite-coordinate approximation result

There is a useful positive statement behind the tropical approximation
idea, provided its finite-coordinate scope is retained.

**Lemma.** Let \(Z\subset\mathbf G_{m,\mathbf Q}^{N}\) be a fixed closed
subvariety. There is a nonzero integer \(D\), depending on this embedding,
such that for every prime \(p\nmid D\), every valued extension of
\(\mathbf Q_p\), and every \(z\in Z(K)\), its coordinate valuation vector
\(w=(v(z_1),\ldots,v(z_N))\) belongs to the tropicalization of
\(Z_{\mathbf C}\) for the trivial valuation on \(\mathbf C\). In
particular, there are \(z_n\in Z(\mathbf C)\) and \(R_n\to+\infty\)
such that

\[
 -R_n^{-1}(\log|z_{n,1}|,\ldots,\log|z_{n,N}|)\longrightarrow w.
\]

**Proof.** Choose a finite tropical basis \(f_1,\ldots,f_m\) for the
ideal of \(Z\) over \(\mathbf Q\). A basis can be chosen over
\(\mathbf Q\): the finite Gröbner-cone witness construction in
[Bogart–Jensen–Speyer–Sturmfels–Thomas, Theorem 2.9](https://arxiv.org/pdf/math/0507563)
uses rational algebraic operations when the original ideal is rational.
Multiply each polynomial by a nonzero rational scalar to clear its
denominators, and let \(D\) include every prime dividing a nonzero
coefficient of these finitely many polynomials. If \(p\nmid D\), all
their nonzero coefficients have valuation zero. Since \(f_j(z)=0\),
the minimum valuation of its terms occurs at least twice. Hence
\(w\in\bigcap_j\operatorname{Trop}_0(f_j)=\operatorname{Trop}_0(Z)\).
The logarithmic approximation is
[Jonsson, Degenerations of amoebae and Berkovich spaces, Theorem A](https://arxiv.org/pdf/1406.1430).
This proof asserts an inclusion, not an equality of complete valued
analytifications. ∎

Apply this to finitely many regular functions on a fixed affine
character variety, including selected characteristic-polynomial
coefficients of finitely many group elements. Adjoin the selected
functions to affine coordinates. Partition into the finitely many
patterns specifying which coordinates vanish, and treat the remaining
coordinates as torus coordinates. This gives finitely many very affine
models, so their finitely many exceptional primes can be combined.
It follows that **any fixed finite list** of such valuation tests admits
complex logarithmic approximation outside a finite set of primes.

Characteristic-polynomial coefficients control the valuation multiset
of eigenvalues through their Newton polygons. The analogous elementary
root-asymptotics argument for the complex polynomials controls their
rescaled logarithmic eigenvalue moduli. Thus one can, with these
characteristic coefficients as the tests, approximate the Jordan
translation vectors for any prescribed finite list of group elements.
This is an algebraic approximation statement; it does not identify a
limit of harmonic spectral differentials.

## 4. Finite generation is not finite determination of valuations

The previous lemma does not control all regular functions merely because
the chosen functions generate the coordinate ring. Valuations of sums
also depend on cancellation.

Here is an explicit representation-theoretic illustration. Let
\(x=y=p^{-1}\), and consider two choices

\[
 z_1=p^{-2}+p^{-1},\qquad z_2=p^{-2}+1.
\]

For both triples, the valuation vector of \((x,y,z)\) is
\((-1,-1,-2)\). Nevertheless

\[
 v(xy-z_1)=-1,\qquad v(xy-z_2)=0.
\]

These triples are traces of actual two-generator \(\mathrm{SL}_2\)
representations over finite extensions of \(\mathbf Q_p\). Choose a
root \(b\) of \(b+b^{-1}=z\) and set

\[
 A=\begin{pmatrix}x&-1\\1&0\end{pmatrix},\qquad
 B=\begin{pmatrix}0&b\\-b^{-1}&y\end{pmatrix}.
\]

Then \(\det A=\det B=1\),
\(\operatorname{tr}A=x\), \(\operatorname{tr}B=y\), and
\(\operatorname{tr}(AB)=z\), while the trace identity gives
\(\operatorname{tr}(AB^{-1})=xy-z\). The last word has positive tree
translation length in the first example and zero in the second.
Semisimplification preserves all these traces and translation lengths.
Both examples can be pulled back to a smooth projective genus-two
curve using the surjection of its fundamental group onto the free
group on two generators.

This example only refutes determination by these finite coordinates;
it is not a counterexample to spectral realization, and does not prove
that every possible enlarged finite test fails. It explains the precise
gap in invoking finite generation of the character algebra.

There are two further missing steps in using the lemma globally:

* Its bad-prime set depends on the selected finite tests. Adding more
  group words can enlarge that set; no uniform bound for an exhaustive
  list has been proved here.
* Even convergence of all translation lengths would require the
  additional harmonic-map comparison that identifies the prescribed
  holomorphic spectral datum, rather than merely an abstract limiting
  action.

## 5. Why elementary changes do not remove an exceptional prime

A finite extension of \(K/\mathbf Q_p\) does not change residue
characteristic. Its valuation restricted to \(K\) is the same, or a
positive multiple under a different normalization. In particular a
nonzero building datum does not become zero in this way. Rescaling
the metric likewise does not convert a mixed-characteristic valuation
into one trivial on \(\mathbf Q\).

More concretely, every limit \(-R_n^{-1}\log|a|\) of a fixed nonzero
rational number \(a\), with \(R_n\to\infty\), is zero. For \(a=p\)
this cannot equal the normalized \(p\)-adic valuation. Thus agreement
on *all* regular functions, including constants, is impossible. A
useful approximation theorem must specify which representation-theoretic
functions it retains. The fixed variety \(x=p\) shows the failure at
its exceptional prime already in one coordinate.

Passing to a finite étale cover of \(X\) does not turn an unbounded
representation into a bounded one. If a finite-index subgroup has
bounded image, the whole image is a finite union of translates of that
bounded set and is bounded. Pullback also retains a nonzero spectral
datum on the étale locus. These operations therefore do not by
themselves reduce a bad prime to a good prime.

Finally, [de Jong–Esnault, Integrality of the Betti moduli space,
Theorem 1.1](https://page.mi.fu-berlin.de/esnault/preprints/helene/146_dJ_esn_final.pdf)
gives an integral representation with specified rank, torsion determinant
and boundary data when an irreducible complex representation exists.
It does not preserve a prescribed representation, its valuation data,
or its spectral datum. Their Question 7.2 explicitly separates the
issue of retaining specified subloci. Replacing a given representation
by an arbitrary integral one would erase its nonzero building spectrum.

## 6. Result of this pass

The finite-coordinate tropical lemma is a genuine partial reduction,
with an explicit finite exceptional-prime mechanism. The entire
zero-Hitchin-image case is already an all-prime positive case by
integrality. Neither result settles the unrestricted spectral-realization
question, and there is no verified counterexample here. The precise
open comparison remains arithmetic approximation retaining sufficient
building data, followed by identification of its harmonic spectral
differential. The weaker quadratic-span comparison remains posed as
[Lam–Litt, Question 1.3.3](https://arxiv.org/html/2601.07933v1).
