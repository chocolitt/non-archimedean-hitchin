# When clean front sheaves are automatically subspace filtrations

Date: 2026-09-05.

This note proves an automaticity lemma for an already constructed sheaf representative. It does not assert that every abstract microsheaf admits a whole-front representative with the required boundary data.

## 1. What the arithmetic construction retains

In [the arithmetic exposition](exposition_arithmetic_section.tex), an
isolated active norm block gives an ordinary sheaf

\[
 F=\mathcal P/L_+\ \hookrightarrow\ W_{B\times I},
 \qquad W=L_-/L_+,
\]

where \(W\) is a fixed residue-field vector space. For a block of
spectral degree \(n\), \(\dim W=n\). Thus this is more explicit than
an arbitrary object of the localized derived category: its stalks are
subspaces of one space, and generization maps, in this identification,
are inclusions. Along a vertical line they form a decreasing filtration
as the height increases. The lower boundary is \(W\), the upper
boundary is zero, and generic jumps have dimension one.

These properties refer to the original real front and its polarization.
An arbitrary contact transformation is a derived integral transform;
it does not preserve ordinary degree zero, ordinary support, or the
specified embedding in \(W\). In particular, the subspace description
does not turn a transported object into an IC sheaf supported on the
holomorphic front considered in
[the front IC test](monomial_cone_front_ic_test.md).

## 2. A precise automaticity lemma

Let \(V\) be a real vector space, \(\gamma\subset V\) a closed,
convex, proper polyhedral cone with nonempty interior, and write
\(\gamma^{\circ a}\) for the negative of its polar cone. A
\(\gamma\)-sheaf is a complex with

\[
 SS(F)\subset V\times\gamma^{\circ a}.
\]

The positive bounded-slope condition from the norm construction fits
this framework: on \(V=\mathbf R^m_x\times\mathbf R_t\), the cone
\(\{\tau\geq0,\ |\xi|\leq L\tau\}\) is contained in
\(\gamma^{\circ a}\) for a suitable solid polyhedral downward cone
\(\gamma\). One may choose a polyhedral cone contained in
\(\{(v,s):s\leq-L|v|\}\).

**Lemma.** Let \(O\subset V\) be dense and open.

1. A constructible \(\gamma\)-sheaf whose restriction to \(O\)
   vanishes is zero.
2. If a bounded constructible \(\gamma\)-sheaf \(F\) is concentrated
   in ordinary degree zero on \(O\), then it is concentrated in that
   degree everywhere.
3. If \(a:F\to G\) is a morphism of ordinary constructible
   \(\gamma\)-sheaves and \(a|_O\) is injective on stalks, then
   \(a\) is injective on every stalk.

The assertions are local on an open subset as well: the cone and
microsupport bounds are used only near the point under consideration.

**Proof.** Ordinary cohomology preserves the category of
\(\gamma\)-sheaves. Further, a constructible \(\gamma\)-sheaf is
constant on a sufficiently small sector
\((x+\gamma^a)\cap U\) based at any point \(x\). Consequently a
nonzero stalk forces nonzero stalks on the nonempty open set
\((x+\operatorname{Int}\gamma^a)\cap U\). Such a set meets \(O\),
proving assertion 1. Apply this to the ordinary cohomology sheaves
of \(F\) to obtain assertion 2. The kernel of \(a\) is again an
ordinary constructible \(\gamma\)-sheaf; assertion 1 applied to that
kernel proves assertion 3. The primary source is
[Kashiwara–Schapira, *Persistent homology and microlocal sheaf theory*,
Corollaries 1.6–1.7 and Theorem 3.10 / Corollary 3.11](https://arxiv.org/pdf/1705.00955).

Here is its relevant consequence. Suppose a whole-front sheaf
representative has the positive bounded-slope microsupport condition,
is zero above the front, and has generic rank-one jumps in the
ordinary-filtration degree. On the open set where the sheets and their
heights are distinct, the one-dimensional vertical Morse calculation,
starting from zero above the last jump, gives an ordinary filtration.
Assertion 2 extends ordinary degree zero across the discriminant and
height-collision loci. If a morphism to a fixed lower-boundary local
system \(W\) has been constructed, the same vertical calculation makes
it generically injective, and assertion 3 extends injectivity everywhere.

Thus the ordinary-degree and subspace conditions are not necessarily
additional arithmetic obstructions: they already follow from this
clean-front and boundary package. The lemma does **not** establish that
every abstract microsheaf germ has such a whole-front representative,
nor construct its morphism to \(W\). Those are separate realization
and boundary-normalization issues. It also does not supply a coherent
symbol or a formal holomorphic connection.

