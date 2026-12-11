# Arbitrary p-adic spectral data and the complex Hitchin image

Research note, September 4, 2026. The question here is realization of the
**same spectral cycle**, with its multiplicities, by a semisimple complex
local system. It is stronger than realization by an arbitrary Higgs
bundle. No change to the delivered normal-surface TeX note is made here.

## 1. The precise target and what properness proves

Let

\[
 h:M_{\mathrm{Dol}}^r(X)\longrightarrow
 A_X^r=\bigoplus_{i=1}^r H^0(X,\operatorname{Sym}^i\Omega_X^1)
\]

be the Hitchin map for polystable Higgs bundles with vanishing rational
Chern classes. Write \(B_{\mathrm{Dol}}=h(M_{\mathrm{Dol}}^r(X))\).
The desired assertion is that the building spectral datum \(a_V\)
belongs to this subset.

Simpson's properness theorem, in its relative fixed-Hilbert-polynomial
form, is Theorem 6.11 of
[Moduli of representations II](https://www.numdam.org/item/PMIHES_1994__80__5_0.pdf),
printed page 23 (PDF page 19). In particular \(B_{\mathrm{Dol}}\) is a
closed algebraic subset. It is invariant under weighted scaling
\(t\cdot(a_1,\ldots,a_r)=(ta_1,\ldots,t^ra_r)\).

Consequently the following reduction is rigorous:

**Closure criterion.** If complex local systems give Higgs data
\((E_n,\theta_n)\), and positive real numbers \(s_n\) satisfy

\[
 (s_n h_1(E_n,\theta_n),\ldots,s_n^r h_r(E_n,\theta_n))
       \longrightarrow a_V,
\]

then \(a_V\in B_{\mathrm{Dol}}\).

Indeed each term is the Hitchin datum of \((E_n,s_n\theta_n)\), which
remains polystable with the same Chern classes; the image is closed in
the ordinary complex topology. An algebraic family whose special datum
is \(a_V\) gives the same conclusion. No lift of the limiting spectral
line need be chosen once this approximation is available.

The substantive missing input is the approximating family **with this
limiting spectral datum**. Properness alone produces no such family.

## 2. What surjectivity results do and do not say

Chen–Ngô's spectral base is the space of sections of the relative Chow
scheme of length-\(r\) cycles in \(T^*X\). It is usually smaller than
the ambient vector space \(A_X^r\). For every smooth projective surface,
Song–Sun prove that the spectral-data map from the stack of **all Higgs
vector bundles** surjects onto this base: Theorem 1.2 = Theorem 4.3 of
[On the image of Hitchin morphism for algebraic surfaces](https://arxiv.org/html/2107.01679v3).
This theorem does not impose vanishing Chern classes or semistability.
Their introduction explicitly distinguishes the fixed-Hilbert-polynomial
semistable question. Theorem 1.4 = Theorem 5.3 proves birational
invariance of the spectral base. These facts do not establish the
required inclusion in \(B_{\mathrm{Dol}}\).

There are actual counterexamples to surjectivity from the Dolbeault
space onto the entire spectral base. He–Liu,
[On the spectral variety for rank two Higgs bundles](https://arxiv.org/pdf/2310.18934),
Example 3.4(5), give a simply connected smooth projective surface with
nonzero rank-two spectral base. It is obtained by resolving the quotient
of a suitable invariant ample surface in an abelian threefold by the
involution \(-1\). Its complex Dolbeault image is just the origin,
because every semisimple complex local system is trivial. Their
polystable-Higgs surjectivity theorem therefore cannot impose zero
Chern classes. This example is **not** a counterexample to the p-adic
question: its p-adic local systems are also trivial.

Positive cases stronger than the requested statement are known.
Patel–Weissmann,
[The Hitchin morphism for K-trivial varieties](https://arxiv.org/html/2604.03217),
Theorem 1.2 = Theorem 4.11, prove full Dolbeault surjectivity when
\(K_X\) is numerically trivial. Their Theorem 1.3 = Proposition 4.8
assumes, for every \(1\leq k\leq r\), that no nonzero section of
\(\operatorname{Sym}^{k(k-1)}\Omega_X^1\) vanishes in codimension one.
They prove the same surjectivity under this more general condition.
The proof uses normalization of spectral covers and purity of the
branch locus. These are additional hypotheses on \(X\), not a result
for arbitrary surfaces.

If a spectral datum is pulled back from a smooth projective curve,
curve Hitchin surjectivity and pullback of the corresponding complex
flat bundle give a realization on \(X\). This direct argument allows
critical points of the map \(X\to C\). The related paper
[The Hitchin morphism for certain surfaces fibered over a curve](https://arxiv.org/pdf/2504.01874),
Theorems 1.1–1.2, distinguishes unrestricted Higgs surjectivity and
Dolbeault surjectivity; its second theorem uses reduced fibers for
certain classical groups. In our complex \(\mathrm{GL}_r\) setting,
pullback of an already existing harmonic bundle is sufficient.

## 3. Normal spectral data need not be dense

Here is an explicit obstruction to extending the normal-surface result
by a naive density argument. This is a calculation, not a claim that
complex realization fails.

Let \(C\) be a smooth curve of genus at least two and set

\[
 X=\operatorname{Bl}_{(c_0,z_0)}(C\times\mathbf P^1),\qquad f:X\to C.
\]

The fiber over \(c_0\) consists of the proper transform of the original
fiber and the exceptional curve. At their intersection \(q\), there
are analytic coordinates with \(f(u,v)=uv\), after choosing a coordinate
on \(C\) vanishing at \(c_0\). Thus \(df(q)=0\).

All symmetric differentials on \(C\times\mathbf P^1\) come from \(C\):
restrict to a \(\mathbf P^1\) fiber and use the negative degrees of
its positive symmetric cotangent powers. The same assertion on the
blowup follows either by extension across the removed point on the
smooth surface or by the birational-invariance result above. Hence its
spectral base is the curve spectral base.

Take rank \(r\geq2\) and a curve spectral datum with distinct eigenvalues
at \(c_0\). This is a nonempty Zariski open condition. Near \(c_0\),
write the eigenforms as \(b_i(t)\,dt\). Its pulled-back spectral support
has the distinct smooth local branches

\[
 \Gamma_i=\operatorname{graph}\bigl(b_i(uv)(v\,du+u\,dv)\bigr).
\]

All branches pass through \((q,0)\in T^*X\), and two different branches
intersect there. The reduced spectral germ is therefore not normal.
It follows that the normal locus of spectral data is contained in the
proper closed locus where the discriminant vanishes at \(c_0\).
In particular, a datum in this open set is **not in the closure of the
normal locus**.

Such data occur for genuine p-adic representations, for every prime.
Choose \(\nu:\pi_1(C)\to\mathbf Z\) nonzero and the diagonal
representation \(\rho=\chi\oplus\chi^{-1}\), where
\(\chi(\gamma)=p^{\nu(\gamma)}\). The apartment harmonic map is the
harmonic representative of the real cohomology class \(\nu\). If
\(\eta\) is its associated nonzero holomorphic one-form, choose
\(c_0\) with \(\eta(c_0)\ne0\). The pulled-back spectral branches
\(\pm f^*\eta\) meet as above. This example still has an immediate
complex realization by the direct sum of two Higgs line bundles.

Thus a proof by normal approximation would need a different change of
the problem, such as a controlled birational operation, and cannot
follow from density on the fixed \(X\).

## 4. Abstract embeddings do not preserve the spectral datum

A p-adic representation is defined over a finitely generated
characteristic-zero subfield, which admits complex embeddings. This
alone gives no comparison of harmonic spectral data, since valuations
are not carried to logarithms of absolute values.

A rank-one example makes the issue exact. Fix \(p\ne2\), choose
\(0\ne\nu\in\operatorname{Hom}(\pi_1(C),\mathbf Z)\), and put
\(\rho(\gamma)=2^{\nu(\gamma)}\in\mathbf Q_p^\times\). Its p-adic
valuation is identically zero, so its building differential is zero.
Every characteristic-zero field embedding into \(\mathbf C\) fixes
\(2\), and the resulting complex representation has nonunitary
monodromy. Its rank-one Higgs field is nonzero: its real periods are
a nonzero multiple of \((\log 2)\nu\). This does not refute existence
of some other complex realization of the zero datum.

For comparison, He–Liu–Mok,
[The spectral base and quotients of bounded symmetric domains](https://arxiv.org/pdf/2401.15852),
§4, define the nonarchimedean Dolbeault spectral base. Their Question
4.5 asks about equality after a fixed field embedding. The example
above shows that the literal fixed-embedding equality is too strong.
It should not be used as an established comparison theorem.

## 5. Degeneration and tropicalization do not automatically repair this

Parreau,
[Compactification d'espaces de représentations de groupes de type fini](https://www-fourier.univ-grenoble-alpes.fr/~parreau/Recherche/Parreau_2012_compactification.pdf),
constructs compactifications from limits of suitably rescaled
translation-length functions, with boundary actions on affine
buildings. This starts from degenerating archimedean representations;
it does not assert that every prescribed mixed-characteristic building
action is obtained in this way with its prescribed harmonic
differential.

There is an elementary algebraic obstruction to treating those two
valuations as interchangeable. For a fixed nonzero integer \(N\),
every rescaled archimedean valuation satisfies
\((\log|N|)/R_n\to0\) as \(R_n\to\infty\), whereas
\(v_p(p)=1\). On the affine scheme defined by \(x=p\), the latter
valuation gives weight \(1\) to \(x\), while every archimedean
degeneration of its complex point gives weight zero. This example
only blocks a formal valuation comparison; its exceptional prime
depends on the equation, so it does not disprove a carefully proved
large-prime uniform theorem for a fixed character scheme.

Even a valuation comparison for finitely many trace functions must be
followed by a theorem identifying the **harmonic spectral differential**
in the limit. One must not silently replace that requirement by an
abstract building action or by convergence of a finite list of lengths.
The WKB discussion in Katzarkov–Noll–Pandit–Simpson,
[Harmonic maps to buildings and singular perturbation theory](https://arxiv.org/pdf/1311.7101),
§§1.1–1.3 and §4, makes explicit that the relation between spectral
data and asymptotic representations is additional analysis. Its
general discussion is not an inverse realization theorem for arbitrary
mixed-characteristic representations on projective surfaces.

## 6. What remains open in this research pass

I found no primary-source theorem settling the full desired inclusion
for arbitrary \(X,r\) and all sufficiently large \(p\). There is a
particularly close explicit open question: Lam–Litt,
[p-curvature and non-abelian cohomology](https://arxiv.org/html/2601.07933v1),
Question 1.3.3, ask whether p-adic building Hopf differentials lie in the
linear span of the complex quadratic Hitchin image. Full equality of
spectral cycles would imply this weaker quadratic-span statement.
The paper presents it as a question, not as a consequence of
properness or specialization.

A satisfactory general proof could therefore take either of two forms:

1. construct polystable Higgs data with zero rational Chern classes and
   the prescribed spectral cycle, including the coherent information
   along the nonnormal locus; or
2. produce the archimedean approximation in the closure criterion,
   proving both the requisite arithmetic approximation and convergence
   of harmonic spectral data.

The known unrestricted-Higgs surjectivity theorem, abstract field
embeddings, and normal-cover density each leave a specific gap described
above. None supplies the missing argument by itself.
