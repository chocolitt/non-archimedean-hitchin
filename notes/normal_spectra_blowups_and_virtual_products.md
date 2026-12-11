# Normal spectra under blowups and virtual product decompositions

## Scope

These are exclusion results for constructing a singular normal embedded
spectral surface from an actual nonarchimedean representation. They do not
prove the vanishing of local spectral defects in general.

The first result is purely geometric and does not assume that the spectrum
before blowing up is normal or flat. It rules out every nonminimal smooth
projective surface as the source of a normal reduced spectrum of degree
greater than one.

The second result treats smooth projective surfaces whose fundamental
groups are virtually products of closed orientable surface groups. In
particular it treats resolutions of nonfree unmixed quotients of products
of curves, not merely free quotients. Its full-degree hypothesis is
essential.

## 1. A monogenic algebra lemma

Let \(C\) be a scheme, let \(N\) be a line bundle on \(C\), and let \(B\)
be a finite locally free commutative \(\mathcal O_C\)-algebra of constant
rank \(r\). Suppose that an \(\mathcal O_C\)-linear map \(N\to B\)
generates \(B\) as a unital algebra. Then the multiplication map

\[
  \bigoplus_{k=0}^{r-1}N^{\otimes k}\longrightarrow B
\]

is an isomorphism of vector bundles.

Indeed, over a point of \(C\), the image \(t\) of a local generator of
\(N\) generates a vector-space algebra of dimension \(r\). Its minimal
polynomial therefore has degree \(r\), and
\(1,t,\ldots,t^{r-1}\) is a basis. The displayed map is consequently an
isomorphism on every fiber, and hence an isomorphism of bundles. No
reducedness of the fiber algebra is required.

## 2. Blowing up destroys normality of a multisection of degree greater than one

Let \(X_0\) be a smooth complex surface and
\(S_0\subset T^*X_0\) a reduced closed multisection, finite of degree
\(r\) over \(X_0\), with every component dominating \(X_0\).
Let \(b:X\to X_0\) be the blowup of a point \(x\), with exceptional
curve \(E\). Let \(S\subset T^*X\) be the reduced image of the pullback
multisection under the cotangent map \(db^*\). Its generic degree is \(r\).

**Proposition.** If \(S\) is normal, then \(r=1\).

**Proof.** Set \(A_0=\pi_{0*}\mathcal O_{S_0}\) and
\(A=\pi_*\mathcal O_S\). Normality makes \(S\) Cohen--Macaulay, and
finite pushforward to the regular surface \(X\) makes \(A\) locally
free of rank \(r\).

Choose coordinates \(z_1,z_2\) near \(x\). Let \(\eta_1,\eta_2\) be
the corresponding original cotangent-coordinate functions. They are
integral over \(\mathcal O_{X_0}\) because \(S_0\to X_0\) is finite.
Away from \(E\), \(b\) identifies the two spectra and their total
function algebras. Viewed as rational functions on \(S\), the
\(\eta_i\) remain integral over \(\mathcal O_X\subset A\), so normality
of \(S\) makes them regular.

The resulting map

\[
  b^*A_0\longrightarrow A
\]

is surjective: the new cotangent-coordinate functions are regular linear
combinations of the \(\eta_i\), and these new functions generate the
coordinate algebra of the closed embedded image \(S\). The relations
of \(A_0\) hold because they hold on the dense open set away from \(E\)
and \(S\) is reduced. In particular,

\[
  A|_E
  \quad\text{is a quotient of}\quad
  (A_0\otimes_{\mathcal O_{X_0}}\mathbf C(x))\otimes_{\mathbf C}\mathcal O_E.
\]

Thus \(A|_E\) is a globally generated vector bundle.

On the other hand, the pulled-back covectors vanish on \(T_E\), since
\(db(T_E)=0\). The algebra-generating map
\(T_X|_E\to A|_E\) consequently factors through

\[
  T_X|_E/T_E=N_{E/X}\simeq\mathcal O_{\mathbf P^1}(-1).
\]

The monogenic algebra lemma gives

\[
  A|_E\simeq
  \bigoplus_{k=0}^{r-1}\mathcal O_{\mathbf P^1}(-k).
\]

For \(r>1\), its degree is \(-r(r-1)/2<0\), contrary to global
generation. This proves the proposition.

The argument uses the original algebra only as a finite coherent
algebra. It does not assume it is normal or locally free, and does not
replace the embedded spectral image by its normalization.

### Consequence for actual local systems

A local system on the blowup of a smooth surface descends to the
blowdown, since the blowup induces an isomorphism on fundamental groups.
For the nonarchimedean pluriharmonic construction, holomorphic pullback
preserves pluriharmonicity, and the resulting multivalued one-form is
independent of the chosen pluriharmonic map. These are
[Deng--Mese, Theorem A(iii) and Theorem C(ii)](https://ydeng.perso.math.cnrs.fr/harmonic2.pdf);
in the compact case the pullback assertion goes back to Gromov--Schoen.
Thus the actual spectral forms on a blowup are the differential
pullbacks of the forms on its blowdown.

It follows that, if an actual system has a normal reduced embedded
spectral support of degree greater than one, its smooth projective
surface \(X\) is minimal. This statement concerns the degree of the
reduced support; it does not require that this degree equal the rank
of the representation.

## 3. Surfaces with virtually product fundamental groups

Write \(\Pi_g\) for the fundamental group of a closed orientable surface
of genus \(g\), allowing \(\Pi_0=1\) and \(\Pi_1=\mathbf Z^2\).

**Proposition.** Let \(X\) be a smooth projective complex surface and
assume that \(\pi_1(X)\) has a finite-index subgroup isomorphic to a
finite product of groups \(\Pi_g\). Let \(V\) be a semisimple local
system over a nonarchimedean local field. Assume that its spectral
support is full, meaning that its rank-many covectors are distinct at
the generic point. If its reduced embedded spectral support \(S\) is
normal, then \(S\) is smooth.

**Proof.** Pass to the finite étale cover \(X'\to X\) corresponding to
the product subgroup. Normality and the full-degree property survive
this base change, and smoothness descends along it. We may therefore
assume

\[
  \pi_1(X)=\prod_i\Pi_{g_i}.
\]

For every \(g_i\ge2\), projection onto \(\Pi_{g_i}\) has finitely
generated kernel. By
[Catanese, *Fibred Kähler and quasi-projective Groups*, Theorem A](https://arxiv.org/pdf/math/0307065),
this projection is induced by a holomorphic pencil
\(f_i:X\to C_i\), for a suitable complex structure on the curve.
The theorem supplies the specified projection, up to the target-group
identification; it does not merely supply some map to a curve.

After a finite coefficient extension, decompose \(V\) into absolutely
irreducible summands. A finite-dimensional irreducible representation
of a direct product is an external tensor product of irreducible
representations of its factors. The representations of the abelian
factors \(\Pi_1\) have dimension one. Consequently every summand has
the form

\[
  L\otimes\bigotimes_{i:g_i\ge2} f_i^*V_i,
\]

where \(L\) is a rank-one system on \(X\) and the \(V_i\) are systems
on curves. Rank-one factors can all be absorbed into \(L\).
Its spectral form is the scalar form of \(L\) plus the tensor sums of
the curve spectral forms.

Full degree for \(V\) implies full degree for each summand and forbids
generic coincidences between different summands. The support of a
summand is therefore a union of irreducible components of \(S\).
Since a normal scheme has disjoint irreducible components, each such
support is an open-and-closed normal subscheme.

Apply the geometric result of
[Normal full spectra of curve tensors are smooth](curve_tensor_normal_spectra.tex)
to each summand. For clarity, its input is the original monic spectral
curve algebra of each \(V_i\), not a selected normalization. Normality
forces the tensor image algebra to equal the full tensor algebra.
It then forces the curve maps to be submersions, the original curve
covers to be smooth, and the ramified factors to be transverse.
Thus every summand support is smooth. A rank-one summand is simply
the graph of a holomorphic one-form. Their disjoint union \(S\) is
smooth.

The finite coefficient extension does not change the complex
embedded support, apart from an immaterial common fiber scaling if
the valuation is renormalized.

### Nonfree quotients of products of curves

Let \(C_1,C_2\) be smooth projective curves of genus at least two,
and let a finite group \(G\) act diagonally, faithfully on each
factor. The action is allowed to have fixed points. Let \(X\) be
a resolution of \((C_1\times C_2)/G\).

[Bauer--Catanese--Grunewald--Pignatelli, Theorem 0.10](https://arxiv.org/pdf/0809.3420)
identifies the fundamental group of the quotient with that of its
resolution and gives a finite-index normal subgroup
\(\Pi_{h_1}\times\Pi_{h_2}\), with \(h_i\ge0\).
Therefore the preceding proposition applies to every semisimple
system on \(X\) satisfying the full-degree condition. Fixed points
in the original action do not produce a singular normal spectral
surface on the smooth resolution.

### Constituents and restrictions of products

The proposition is a statement about every semisimple representation
of the indicated fundamental group. Thus taking an irreducible
constituent, a symmetric power, an exterior power, or another
algebraic functor of a representation cannot evade it, provided the
resulting representation still has full spectrum. One first
decomposes the resulting representation of the product group; one
does not identify a selected spectral constituent with the original
full tensor algebra.

Likewise it applies to a smooth complete-intersection surface in a
product of curves whenever the Lefschetz theorem identifies its
fundamental group with that of the ambient product. The surface need
not itself be a product.

This does not settle arbitrary non-full tensor spectral images,
representations on surfaces whose fundamental group has no such
virtual product structure, or general branched maps to higher-rank
locally symmetric varieties. No global arithmetic realization of the
twisted-cubic local defect is constructed here.
