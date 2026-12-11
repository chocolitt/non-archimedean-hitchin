# Periodic lattice quantizations: completion and the first gluing equation

September 1, 2026.

We work in the setting and with the microlocal normalization of
`spectral_square_root_idea.tex`. Put

\[
k=\mathbf F_2,\qquad B=k[[t]],\qquad K=k((t)),\qquad
N=X_{\mathbf R}\times S^1.
\]

The spectral surface is \(Y\), its positive Legendrian lift is
\(\Lambda\), and \(Q=\mathcal P/2\mathcal P\) is the original
ordinary sheaf, with stalk dimension \(r\) everywhere. Write
\(\mathcal C=\operatorname{Sh}_{\Lambda}(N;k)\),
\(\mu:\mathcal C\to\operatorname{Loc}(Y;k)\), and \(G=\mu^r\).
The circle-translation calculation gives

\[
Q\simeq G(k_Y),\qquad
\operatorname{Cone}(t_H:H\longrightarrow H)\simeq G\mu H.
\tag{1}
\]

Here \(t_H\) denotes geometric continuation through one full period.
It is a natural endomorphism and equips each \(H\) with a
\(k[t]\)-action. In particular \(t_Q=0\). The second identity is the
natural period triangle recorded in §6 of `direct_ambient_sheaf_audit.md`;
it is the same translation comparison used for the universal property
of \(Q\). Its ingredients are the positive-gap comparison and the
Sato–Sabloff triangle in
[Kuo–Li, §3](https://arxiv.org/html/2408.04085v1#S3).

## 1. Any ambient simple quantization has a lattice representative

**Proposition.** Given \(F\in\mathcal C\) with
\(\mu F\simeq k_Y\), its derived completion with respect to geometric
continuation,

\[
\widehat F
=R\varprojlim_n F_n,\qquad
F_n=F\otimes^L_{k[t]}k[t]/(t^n),
\tag{2}
\]

is an ordinary sheaf of \(B\)-modules with free rank-\(r\) stalks.
It has \(\mu\widehat F\simeq k_Y\). Moreover

\[
\mathcal E=\widehat F[1/t]
\]

is a rank-\(r\) \(K\)-local system, and
\(\widehat F\hookrightarrow\mathcal E\) is a lattice subsheaf.
Its geometric full-period continuation is multiplication by \(t\).

**Proof.** Equation (1) identifies \(F_1\) with \(Q\). Put
\(R_n=k[t]/(t^n)\). Tensoring the exact sequences

\[
0\longrightarrow R_{n-1}\xrightarrow{\ t\ }R_n
\longrightarrow k\longrightarrow0
\]

with \(F\) shows inductively that \(F_n\) is an ordinary sheaf,
an iterated extension of \(n\) copies of \(Q\). Its stalks therefore
have \(k\)-dimension \(nr\). Derived base change also gives

\[
F_n\otimes^L_{R_n}k\simeq Q.
\tag{3}
\]

In particular each stalk modulo \(t\) has dimension \(r\).
Nakayama's lemma supplies a surjection \(R_n^r\to(F_n)_x\);
both sides have dimension \(nr\), so it is an isomorphism.
The transition maps \(F_{n+1}\to F_n\) are quotient maps.

Choose one finite subanalytic triangulation of compact \(N\) adapted
to \(Q\). Since the \(F_n\) are successive extensions of \(Q\),
they are constructible for this same triangulation. They can thus
be treated as finite cellular diagrams. The derived inverse limit
is computed on these diagrams; the surjective stalk maps give zero
higher inverse limits. Compatible bases can be lifted successively,
so each limit stalk is \(B^r\).

For a local subanalytic Morse test, take a finite subanalytic refinement
compatible with its test hypersurface. The resulting Morse complexes
are finite cellular homotopy-limit constructions and commute with
this derived inverse limit. Each
\(F_n\) has singular support in \(\Lambda\cup0_N\), by extension
closure, so the limit does too. On \(\mu F=k_Y\), continuation
\(t\) is zero: it factors through a translate by \(0<\delta<1\),
whose Legendrian misses \(\Lambda\). Consequently \(\mu F_n\) has
cohomology \(k_Y\) in degrees \(-1,0\), and the transition maps
are zero on degree \(-1\) and the identity on degree zero.
Their derived limit is \(k_Y\). This proves
\(\mu\widehat F=k_Y\), with \(t\) acting by zero. Naturality
identifies geometric continuation on each \(F_n\) and on
\(\widehat F\) with the constructed \(t\)-action.

Flat localization commutes with the same finite Morse complexes,
so inverting \(t\) kills every nonzero microstalk. The resulting sheaf
has zero-section singular support and is therefore locally constant.
Its stalk is \(K^r\). The map from \(\widehat F\) into it is
injective since its \(B\)-stalks are free. At a regular front the
jump has cokernel \(k\), hence, after choosing bases, is
\(\operatorname{diag}(t,1,\ldots,1)\). ∎

Thus the finite-rank lattice form is available once an ambient
simple quantization exists. It does not require a separate
finite-generation hypothesis on the original \(F\). The ambient
local system can have spatial monodromy; it is not prescribed to
be the pullback of a rank-one local system on the circle. With the
deck-action convention it has scalar circle action \(t\); the
parallel-transport convention can replace this by \(t^{-1}\).

The word **derived** in (2) is essential. For example, let
\(T=k[t,t^{-1}]/k[t]\). Ordinary \(t\)-adic completion of \(T\)
is zero because \(tT=T\), whereas the derived completion of
\(T[-1]\) is \(k[[t]]\), in degree zero. Indeed its reductions
are \(\ker(t^n:T\to T)\simeq R_n\).

## 2. The direct construction through the first infinitesimal order

On one local Milnor window, write the ordinary cohomology subsheaf
as \(W\subset V\), with \(V\) a constant finite-dimensional
\(k\)-vector space, and put \(U=V/W\). The proposed lattice is

\[
\mathcal L=W\otimes_kB+t(V\otimes_kB)
\subset V\otimes_kK.
\tag{4}
\]

It equals \(V\otimes B\) in the lower collar and
\(t(V\otimes B)\) in the upper collar, so it periodizes.
There are canonical identifications of ordinary \(k\)-sheaves

\[
\mathcal L/t\mathcal L=W\oplus U,
\qquad
\mathcal L/t^2\mathcal L=W\oplus V\oplus U.
\tag{5}
\]

Writing \(\iota:W\hookrightarrow V\) and \(\pi:V\to U\),
the second object has action

\[
t(w,v,u)=(0,\iota w,\pi v).
\tag{6}
\]

The original integral Milnor model
\(\mathcal P=W_{\mathbf Z_2}+2V_{\mathbf Z_2}\) has the same
special fibre \(W\oplus U\). The inclusions of
\(W_{\mathbf Z_2}\) and \(2V_{\mathbf Z_2}\) give this splitting.
Thus these local reductions identify with \(Q\), including the
period identifications. Formula (6) provides explicit local first
thickenings of that given sheaf.

To glue them requires a global extension

\[
0\longrightarrow Q\xrightarrow{j}E_2
\xrightarrow{r}Q\longrightarrow0
\tag{7}
\]

whose geometric period is \(t_{E_2}=jr\). This makes every stalk
free of rank \(r\) over \(k[t]/(t^2)\).

The obstruction is already the square-root class. Indeed, write

\[
k_Y[1]\xrightarrow{i}\mu Q\xrightarrow{p}k_Y
\xrightarrow{\alpha}k_Y[2],\qquad
\alpha=c_1(\omega_{Y/X})\bmod2.
\]

Adjunction and the long exact Hom sequence give

\[
0\longrightarrow H^1(Y,k)
\longrightarrow\operatorname{Ext}^1_{\mathcal C}(Q,Q)
\xrightarrow{e}H^0(Y,k)
\xrightarrow{\alpha\cdot}H^2(Y,k),
\tag{8}
\]

where \(e(\beta)=p[1]\,\mu(\beta)\,i\). At an ordinary front,
multiplication by \(t\) on \(k[t]/(t^2)\) is the matrix

\[
\begin{pmatrix}0&1\\0&0\end{pmatrix}.
\]

Its upper-right entry is precisely \(e(\beta)\); the required
normalization is therefore \(e(\beta)=1\) on each component of
\(Y\). Conversely an extension class with \(e=1\) has (7) and
the required period: naturality factors its period uniquely as
\(j d r\), with \(d\in\operatorname{End}(Q)=H^0(Y,k)\), and
the same local calculation identifies \(d=e(\beta)\).

Consequently the normalized first thickening exists **if and only
if \(\alpha=0\)**. In terms of the local microlocal comparison
homotopies, its correction equation is

\[
\delta b=a,\qquad [a]=\alpha.
\tag{9}
\]

Higher powers of \(t\) require compatible further extensions;
equation (8) alone does not construct them.

## 3. What the gluing must retain

Even comparison maps acting trivially on one residue space can
become visible after changing the time cut. For example, set

\[
\Lambda_0=\mathbf Z_2e_1\oplus\mathbf Z_2e_2,\quad
M=2\mathbf Z_2e_1\oplus\mathbf Z_2e_2,\quad
g=I+2E_{12}.
\]

The matrix \(g\) acts trivially on \(\Lambda_0/2\Lambda_0\).
On \(M/2M\), in the basis \((2e_1,e_2)\), it acts as
\(\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\).
The corresponding characteristic-two comparison needs
\(I+tE_{12}\). Merely extending a single residue comparison
along \(k\hookrightarrow B\) loses this information.

This attempt therefore provides the explicit local lattices,
their first thickenings, and the precise first global equation.
It has not supplied a geometric solution of (9), or a compatible
tower, directly from the phase and local Milnor models. Completion
of a Floer quantization does give the global lattice, but retains
Floer theory as the existence input.

For comparison, the general sheaf-only construction of
[Ike–Kuwagaki, Theorem 6.40](https://arxiv.org/html/2307.01561v3#S6.SS9)
starts with a sheaf-theoretic bounding cochain, namely a choice of
correction making the square of the proposed differential zero.
That theorem does not by itself supply this correction for the
holomorphic spectral surface considered here.
