# Rank three with a single quadratic differential of rank two

Let \(X\) be smooth, connected, and projective over \(\mathbf C\), with
\(H^0(X,\operatorname{Sym}^2\Omega_X^1)=\mathbf C q\) and \(q\) of
generic rank two. In particular \(H^0(X,\Omega_X^1)=0\). Write \(S_X\)
for the locus of pointwise unordered trace-free triples of cotangent
forms in the symmetric-tensor base. A full-rank triple has generic
complex span two. The splitting cover is the normalization in the
generic sheet splitting field.

**Theorem.** Suppose \(S_X\) has a full-rank point with geometric sheet
monodromy \(S_3\). For every finite extension \(K/\mathbf Q_p\), the
complex and full Berkovich \(\mathrm{SL}_3\) Hitchin images are equal.
In particular the existence of a full-rank arithmetic spectrum forces
the existence of a full-rank complex one.

## Rigidity of the full-rank line

Fix a full-rank triple \(b\) with \(S_3\) monodromy. On a smooth
projective resolution of a common splitting cover, all sheets define
closed holomorphic one-forms: their entries in the pulled-back
cotangent frame are integral by the monic evaluation polynomials and
extend by normality. At the generic point the differential of the
cover is invertible. Order the sheets of \(b\) as
\(\lambda_0,\lambda_1,\lambda_2\). For \(\zeta=e^{2\pi i/3}\) put
\(\eta_\pm=\sum_{j=0}^2\zeta^{\pm j}\lambda_j\). These are independent
at the generic point and their product is a fixed nonzero multiple of
the quadratic coefficient.

For a second triple with nonzero quadratic coefficient use unique
factorization in the symmetric algebra of the generic cotangent space.
Interchanging the new factors if necessary gives \(\eta_+'=f\eta_+\),
\(\eta_-'=c f^{-1}\eta_-\), with \(c\in\mathbf C^\times\). Closedness
gives \(df\wedge\eta_+=df\wedge\eta_-=0\), so \(f\) is constant. The
new triple therefore already splits on the first cover and has the
form \(\{u\zeta^j\eta_++v\zeta^{-j}\eta_-\}_{j=0}^2\). The deck
transposition fixing sheet zero interchanges \(\eta_+,\eta_-\).
Invariance forces \(u/v\in\mu_3\). Cycling the labels makes \(u=v\).
All full-rank triples are thus \(D_zb\) for \(z\in\mathbf C^\times\),
where \(D_z\) multiplies the sheets by \(z\). The parametrization
\(z\mapsto(z^2b_2,z^3b_3)\) including the vertex is finite onto its
image. Off that closed line, every point has quadratic coefficient
zero. The nonzero such triples are equilateral cubics
\(\{\eta,\zeta\eta,\zeta^2\eta\}\).

## Integrality for a finite set selected by restrictions

Fix finitely many morphisms \(Z_j\to X\) from smooth connected
projective varieties. Suppose there are only \(N<\infty\) irreducible
complex local systems of some fixed rank and determinant one that
remain irreducible on every \(Z_j\). Then every one is integral at
every finite place.

The set is constructible over \(\mathbf Q\), since restriction uses
group words and irreducibility is open. Its finitely many characters
and representatives are algebraic. Given a target prime \(p\), choose
an auxiliary prime \(\ell\) where all \(N\) are integral. Spread the
varieties and maps over one finite-type base with smooth proper
geometrically connected fibers. Choose a common closed specialization
of residue characteristic \(s\ne p,\ell\) prime to the orders of all
residual matrix images. The compact \(\ell\)-adic images have
pro-order prime to \(s\) since congruence kernels are pro-\(\ell\).
Smooth proper prime-to-\(s\) specialization transports all \(N\)
systems to the geometric special fiber and commutes with each
restriction.

Frobenius permutes these \(N\) systems: after Frobenius pullback the
same geometric tests hold, and pulling back to the complex fiber by
specialization embeds the result in the original set. A common power
fixes each. They extend to arithmetic systems with trivial determinant
after a constant twist. Explicitly, an intertwiner normalizes the
irreducible compact geometric image. Its fixed set in the reduced
local-field building is nonempty and bounded: an unbounded fixed set
would supply a fixed point at infinity, hence an invariant proper flag.
The intertwiner preserves its circumcenter. After finite extension
normalize its determinant to one, so its bounded powers extend
continuously from \(\mathbf Z\) to \(\widehat{\mathbf Z}\). A rational
basepoint after finite base extension splits the arithmetic group
sequence.

Take \(p\)-adic companions of these \(N\) arithmetic systems. On every
\(Z_j\) and on \(X\) geometric irreducibility is preserved. Indeed the
restrictions are pure of weight zero and geometrically semisimple.
Their endomorphism sheaves have a common cohomological \(L\)-function
by the Frobenius characteristic polynomials. Its weight-zero factors
come exactly from \(H^0\), since on a smooth proper variety \(H^i\) is
pure of weight \(i\). The dimension of geometric endomorphisms is
therefore one. Distinct original geometric systems still give distinct
geometric companions: a geometric isomorphism would identify their
arithmetic extensions up to a constant twist, torsion by their trivial
determinants, hence imply a geometric isomorphism at \(\ell\) by
compatibility and Chebotarev. The companions pull back by specialization
to \(N\) distinct \(p\)-integral systems passing all tests. There are
only \(N\) such points over \(\overline{\mathbf Q}_p\), proving the
claim. This is the counting-with-companions argument with the additional
irreducibility tests on the \(Z_j\).
[de Jong–Esnault, Theorems 1.4–1.5](https://arxiv.org/abs/2211.03857)

## Forcing a full-rank complex value

Suppose \(B_{\mathbf C}\) contains no full-rank value but a classical
arithmetic system \(\rho\) has one. A reducible ternary system has a line
summand with zero sheet and its other sheets are opposites. A virtually
diagonal irreducible system with nonconstant sheets is monomial. Replace
its inducing character by a positive-real character with the same
logarithms, allowing the fixed common Higgs normalization. Its induction
realizes the same complex sheets. Its determinant is the permutation sign:
the positive character part is trivial by the original determinant-one
condition. Twisting by the sign corrects the determinant in rank three.

Thus \(\rho\) has Zariski-dense monodromy in \(\mathrm{SL}_3\). To see
this, if the connected reductive monodromy of an irreducible ternary
character acts reducibly, Clifford theory gives either three permuted
lines or scalar connected monodromy, which here gives finite image.
An irreducibly acting proper connected reductive subgroup has derived
group of type \(A_1\) in its three-dimensional representation. On the
finite étale cover for connected monodromy the representation is
self-dual and its sheets are \(0,\eta,-\eta\). These alternatives
hold over either coefficient field.

Each positive-dimensional Betti component containing irreducible
characters has a nonempty ordinary open in its irreducible locus with
nonzero complex spectrum. Otherwise the entire closed affine component
would lie, under the nonabelian Hodge homeomorphism, in the compact
nilpotent fiber. All systems in this open have equilateral cubic
spectrum by hypothesis. Each either diagonalizes on a finite étale
cover or has Zariski-dense monodromy by the preceding classification.
In the first case use the finite étale cover as a test \(Z_j\).

In the dense case let \(a:Y\to X\) be a smooth projective resolution
of the spectral splitting cover. The Higgs field diagonalizes on the
open where the chosen eigenform \(\eta\) is nonzero; all three sheets
are constant multiples of it. Thus the Higgs field annihilates complex
tangent vectors to its regular leaves. The symmetric-space harmonic
map has zero differential on them, by its relation with the Higgs
field. There is a connected-fiber map \(g:Y\to D\) to a smooth curve
with \(\eta=g^*\beta\). In fact, were there none, Simpson's theorem
on the cover killing all periods of \(\eta\) would make the
fundamental group of a connected regular primitive fiber surject
onto the period kernel. The projective image of that normal kernel
is bounded, since the harmonic map is constant along the lifted
leaf. A bounded normal subgroup of an unbounded Zariski-dense
subgroup of \(\mathrm{PGL}_3(\mathbf C)\) is trivial: otherwise its
Zariski closure is the entire simple group, its nonempty fixed set
in the symmetric space is bounded by the flag-at-infinity argument,
and its circumcenter is fixed by the entire group. The monodromy on
\(Y\) remains dense and unbounded since \(a_*\pi_1Y\) has finite
index. Killing the period kernel would make it abelian, a contradiction.
[Simpson, Theorem 1](https://www.numdam.org/item/CM_1993__87_1_99_0/)

Use a connected smooth general fiber \(F\to Y\to X\) of \(g\) as
a test. Its group image is normal in \(a_*\pi_1Y\), by the homotopy
sequence with the gcd orbifold fiber multiplicities. The complex
system acts projectively trivially there by the bounded-normal
argument. In contrast, the hypothetical arithmetic \(\rho\) restricts
irreducibly to \(F\). The Zariski closure on \(F\) is normal in
\(\mathrm{SL}_3\) by finite index. If it were central, the projective
system on \(Y\) would factor through the orbicurve of \(g\), so its
building sheets would pull back from that curve. Their rank would be at
most one, contradicting generic finiteness of \(a\). On every finite
étale test the arithmetic system also remains Zariski dense.
[Orbicurve pullback comparison](orbicurve_factorization_spectral_realization.md)

Only countably many images of these test groups occur in \(\pi_1X\),
since they are finitely generated. Select one geometric representative
for each. The characters reducible on any given test form a closed
algebraic locus inside the irreducible character locus: impose an
invariant subspace in a projective Grassmannian on the representation
scheme and take the closed GIT image. The nonempty ordinary open on
each component above cannot lie in a countable union of proper closed
algebraic subsets. One test therefore excludes that entire component's
irreducible locus. There are finitely many components. The systems
passing all the resulting tests form a finite set, and the hypothetical
\(\rho\), transported abstractly to \(\mathbf C\), passes every test.
The integrality argument forces it to be bounded at its original
prime, a contradiction. Density of classical characters and openness of
the full-rank condition cover Berkovich points.

## Comparing the images

Whenever either image has a full-rank point, the complex image now has
one. Higgs scaling realizes its entire complex line, so all full-rank
building values belong to the complex image.

Every classical nonzero pure cubic building value also belongs to the
complex image. The rank-three pure-cubic pencil argument uses the
vanishing of global one-forms for irreducibility and the cyclic
splitting cover. Integration gives an elliptic integral and then a
pencil on a modification of \(X\). Its bounded normal fiber subgroup
gives the monomial case or projective pullback from an orbicurve.
The established complex realization for compact-orbicurve
factorizations applies. Equivalently in the triangle argument, every
orbifold quadratic would pull back to a tensor of rank at most one and
hence vanishes under the present hypothesis; a target with nonzero
cubic is again a triangle with all orders at least three.
[Rank-three pencil argument](no_quadratic_rank_three_equality.tex) ·
[Orbicurve realization](orbicurve_factorization_spectral_realization.md)

It follows by density and closedness of the complex image that
\(B_K\subset B_{\mathbf C}\). The
[compactly supported degree theorem](fixed_scale_hitchin_image_by_compactly_supported_degree.tex)
with \(S=B_{\mathbf C}\) gives the reverse inclusion.

## An implication independent of the quadratic line

For any smooth projective \(X\) with \(H^0(X,\Omega_X^1)=0\), a
characteristic-zero building \(\mathrm{SL}_3\) spectrum of generic
complex span two forces the existence of a complex spectrum of generic
span two. This assertion concerns the rank of the differential; the
two coefficient tuples need not be identified by the argument.

To prove it, suppose all complex spectra have span at most one. A
nonzero ternary spectrum has distinct generic sheets: a sheet of
multiplicity two would be rational on \(X\), hence a holomorphic
one-form by integrality, and trace zero would then kill every sheet.
Repeating the positive-dimensional-component argument above applies
to dense complex monodromy. Indeed choose any nonzero sheet \(\eta\)
on its splitting resolution. The vanishing of its wedges with the
other sheets implies \(\theta\wedge\eta=0\) on the open set of
distinct eigenvalues and therefore everywhere. The map is constant
on the regular leaves, and Simpson's theorem again gives a geometric
fiber test. The putative full-rank arithmetic representation remains
irreducible on each such fiber.

There is one additional case on the complex side. A proper connected
irreducible monodromy subgroup of type \(A_1\) can now have nonzero
rank-one spectrum. On a finite étale cover with connected monodromy,
the symmetric square of its three-dimensional representation contains
the invariant quadratic line. Add the test of irreducibility of the
symmetric square on that cover. The hypothetical dense arithmetic
\(\mathrm{SL}_3\) system passes it. The finite-test integrality proof
applies unchanged with symmetric powers before testing irreducibility:
the eigenvalue multiset and therefore every Frobenius characteristic
polynomial of a symmetric power is functorial, and the symmetric power
of a weight-zero pure system remains pure. The same Baire and
counting arguments complete the contradiction. Reducible and
virtually diagonal arithmetic systems are handled as above.
