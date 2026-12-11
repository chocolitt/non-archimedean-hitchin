# The arithmetic first truncation and the first integer obstruction

September 2, 2026.

For the original arithmetic spectral surface, the corrected first
truncation of the local characteristic-two Milnor lattices is canonically
the arithmetic sheaf \(Q\). Under the diagonal residue identification,
the first integer descent obstruction is therefore
\(c_1(\omega_{Y/X})\bmod2\). The comparison uses the **global** universal
property of \(Q\); its restriction to an open Milnor chart is false.

## 1. Setup and the inputs

Put \(k=\mathbf F_2\), \(B=k[[t]]\), and
\(N=X_{\mathbf R}\times S^1\). Use the original smooth, reduced,
embedded spectral surface \(Y\), its finite projection to the compact
base, and its prescribed circle phase. The arithmetic lattice sheaf
\(\mathcal P\) gives \(Q=\mathcal P/2\mathcal P\). We use the stated
global identities from [the short arithmetic note](spectral_square_root_idea.tex):

\[
\begin{gathered}
 k_Y[1]\longrightarrow\mu Q\xrightarrow{p}k_Y
      \xrightarrow{\alpha}k_Y[2],
 \qquad \alpha=c_1(\omega_{Y/X})\bmod2,\\
 \operatorname{Hom}_{N;k}(H,Q)
    \xrightarrow{\sim}\operatorname{Hom}_{Y;k}(\mu H,k_Y),
 \qquad g\longmapsto p\mu g .
\end{gathered}
\tag{1}
\]

The second identity is used only for sheaves on the full compact base.

Let \(F_i\) be the actual local periodic Milnor \(B\)-lattices, with
free ordinary stalks, period \((F_i)_{s+1}=t(F_i)_s\), and normalized
\(\mu_B F_i=k\) on the source germs. Suppose actual normalized
comparisons \(g_{ij}\) have triple defects in \(1+I_a\), for some
uniform \(a>0\). Here

\[
 I_c(F_i)=\{M:M(F_i)_s\subset(F_i)_{s+c}\text{ for every }s\}
\tag{2}
\]

is a sheaf of actual flat matrix germs, with its condition imposed
throughout a base neighborhood. In particular
\(I_cI_d\subset I_{c+d}\) and \(I_1=tI_0\).

We use the ordinary gain-band theorems, including the endpoint at
an integer, proved in
[the offinteger note](ordinary_gain_bands_away_from_integers.md) and
[the integer note](integer_diagonal_gain_layers.md).
Their coefficients are the full ordinary matrix quotients, with no
projection to alignment packets.

## 2. Reaching a genuine first truncation

Suppose the current defect is in \(1+I_a\) with \(0<a<1\), and set

\[
 b=\min(2a,1).
\tag{3}
\]

Since \(b-a\le a\), the actual comparisons descend the coefficient
sheaf \(\mathcal C_{a,b}=(I_a/I_b)_{\mathrm{desc}}\). The triple
defect defines an additive Čech two-cocycle in this sheaf: associativity
gives its cocycle identity, while products of two corrections have
gain at least \(2a\ge b\). The cited theorems give

\[
 R\Gamma(X,\mathcal C_{a,b})=0.
\tag{4}
\]

For \(b<1\) this is the offinteger theorem; for \(b=1\) it is the
preinteger endpoint theorem. Thus the defect is a coboundary after a
spatial cover refinement. Refine further to lift the finitely many
correction germs to actual sections of \(I_a\), and replace each
comparison by its product with \(1+\) that correction. Compactness
allows a finite refinement. Positive gain makes these factors actual
invertible maps: sufficiently high powers lie in arbitrarily high
\(t\)-powers. Their microlocal action is the identity.

The new triple defects lie in \(1+I_b\). Finitely many repetitions
of (3) reach \(I_1=tI_0\). Consequently the reductions

\[
 \overline g_{ij}:F_j/tF_j\xrightarrow{\sim}F_i/tF_i
\tag{5}
\]

form an honest cocycle and glue an ordinary constructible sheaf
\(F_1\) on \(N\). If the initial gain already satisfies \(a\ge1\),
this step is immediate. No obstruction at the integer itself has
been removed.

The two microlocal cohomology sheaves of \(F_1\) are \(k_Y\) in
degrees \(-1,0\); the normalized comparisons give their usual
identifications. Write the resulting truncation triangle as

\[
 k_Y[1]\longrightarrow\mu F_1\xrightarrow{p_1}k_Y
    \xrightarrow{\alpha_1}k_Y[2].
\tag{6}
\]

## 3. Global universality identifies the actual first truncation

**Proposition.** The unique map \(g:F_1\to Q\) corresponding under
(1) to \(p_1\) is an isomorphism. It identifies the two prescribed
microlocal cohomology sheaves and hence identifies (6) with the first
triangle in (1).

**Proof.** Since \(F_1,Q\) are ordinary sheaves, their degree-zero
derived map \(g\) is an ordinary sheaf map. On a generic unramified
base neighborhood, avoid the finitely many phase coincidences modulo
one. Both sheaves are then direct sums of rank-one one-jump circle
sheaves \(J_i\), labelled by the corresponding spectral sheets.

The elementary circle sheaf \(J_i\) is constant of rank one off its
front. At the front it also has stalk \(k\), with one generization
the identity and the other zero. The constant complementary arc and
the identity generization force every endomorphism of \(J_i\) to
have the same scalar on the point and arc stalks. Its action on

\[
 \mu J_i=[k\xrightarrow{0}k]
\tag{7}
\]

therefore has the same scalar in degrees \(-1\) and \(0\).
An off-diagonal map between different \(J_i\)'s contributes nothing
at either spectral component under microlocalization. The identity
\(p\mu g=p_1\) forces the diagonal scalar in degree zero to be one,
and (7) forces the scalar in degree \(-1\) to be one as well.

These cohomology maps are maps of local systems on the smooth \(Y\).
Every source component meets the generic locus just used, so they
are identities everywhere. Thus \(\mu g\) is an equivalence with
the stated cohomology identifications. In particular

\[
 \alpha_1=\alpha.
\tag{8}
\]

For the stronger assertion about the ordinary sheaves, the cone of
\(g\) now has no nonzero microsupport and is locally constant on
\(N\). At one of the generic base points, choose a circle cut away
from every front and order the fronts after that cut. A map
\(J_j\to J_i\), for \(i\ne j\), can be nonzero at the cut in only
one triangular direction: the generization relations force its
support to be the oriented arc from the target front to the source
front. Thus the stalk matrix of \(g\) at the cut is triangular with
diagonal entries one. It is invertible. The locally constant cone
vanishes there, hence on that connected component of \(N\). Apply
the same argument to every component. This proves the proposition.
\(\square\)

This argument requires neither a local right adjoint nor lifts of
the preassigned \(Q\)-overlap maps to the original \(B\)-models.
It identifies the first truncation after it has been globally glued.

## 4. The first integer class

After Section 2, write the actual triple defect as

\[
 g_{ij}g_{jk}g_{ik}^{-1}=1+t c_{ijk},
 \qquad c_{ijk}\in I_0.
\tag{9}
\]

Division by \(t\) is legitimate for actual sheaf maps because the
local lattices have free \(B\)-stalks and the defect vanishes on
their actual quotients modulo \(t\). For a sufficiently small
\(h>0\), the class of (9) lies in
\(H^2(X,\mathcal C_{1,1+h})\). The integer-band residue gives

\[
 R\Gamma(X,\mathcal C_{1,1+h})\xrightarrow{\sim}R\Gamma(Y,k),
 \qquad [t c]\longmapsto[\mu_B(c)].
\tag{10}
\]

The [one-order divided-defect identity](formal_microlocal_normalization_and_integer_obstructions.md)
identifies the image of (9) under (10) with the Postnikov class
\(\alpha_1\) of (6). Explicitly, resolve each local quotient by
\([F_i\xrightarrow{t}F_i]\). The failure \(t c_{ijk}\) of the
lifted cocycle is nullhomotopic by \(c_{ijk}\). After applying
\(\mu_B\), the differential becomes zero and that homotopy is
the scalar \(\mu_B(c_{ijk})\) between the two cohomology degrees.
The compatible local microlocal framings are the ones specified
in Section 1; this is the relative class with those framings fixed.

Combining (8)--(10) proves

\[
 \boxed{\quad
 [\text{first integer defect}]
   \longleftrightarrow c_1(\omega_{Y/X})\bmod2.
 \quad}
\tag{11}
\]

Thus reaching the first quotient uses only the acyclic bands before
the integer. Crossing the integer requires killing exactly the
original square-root extension. This calculation identifies that
obstruction; it does not prove its vanishing or produce later lifts.
Its arithmetic scope is essential: the global identities (1) are
inputs concerning the specified arithmetic \(Q\).

## 5. Why the local universal-property argument fails

There is a direct two-sheet test. On a small base chart choose
holomorphic graph phases with
\(0<h_1(x)-h_2(x)<1\) and distinct spectral covectors. In constant
phase frames write the split lattice as

\[
 F_s=t^{n_1(s,x)}B e_1\oplus t^{n_2(s,x)}B e_2,
 \qquad n_i(s,x)=\lfloor s-h_i(x)\rfloor+1.
\tag{12}
\]

The constant matrix \(E_{12}\) is an actual endomorphism of
positive gain \(h_1-h_2\), with zero microlocal action. It induces
a nonzero map \(F\to F/tF\): on an arc where \(n_1=n_2\) its
coefficient is one, whereas on the intervening arc it is divisible
by \(t\). Its composite on microlocalization with the top projection
is zero. Taking \(Q_U=F/tF\), the putative restricted map

\[
 \operatorname{Hom}_{U\times S^1}(F,Q_U)
 \longrightarrow\operatorname{Hom}_{Y_U}(\mu F,k)
\tag{13}
\]

is therefore not injective. Local lattice ambiguities cannot be
discarded by restricting the global adjunction in (1).

## 6. A separate local comparison by a common polynomial lattice

The local arithmetic and Milnor first quotients nevertheless are
isomorphic as actual sheaves on a whole small \(U\times S^1\).
This follows without (13). By the
[actual harmonic--Milnor comparison](actual_harmonic_milnor_local_comparison.tex),
write each arithmetic phase block as
\(\mathcal W_A+2L_A\), where \(A=\mathbf Z_2\),
\(\mathcal W_A\subset L_A\), and the stalks of \(\mathcal W_A\)
and \(L_A/\mathcal W_A\) are free. Form

\[
 \mathcal P_z=\mathcal W_A[z]+zL_A[z]\subset L_A[z].
\tag{14}
\]

Its stalks are free \(A[z]\)-modules: a temporary stalkwise
splitting gives \(W_A[z]\oplus zW'_A[z]\). Specializing \(z=2\)
gives the arithmetic block; specializing \(2=0,z=t\) gives the
characteristic-two Milnor block. Reducing either further gives
the same abstract sheaf

\[
 \mathcal P_z\otimes_{A[z]}k,
 \qquad 2=z=0.
\tag{15}
\]

The constant collar gluings and the period operator also specialize.
In particular multiplication by \(z\) is an isomorphism from a
polynomial lattice to its period-translated lattice; after (15) it
is still an isomorphism between their abstract quotients. It must
not be mistaken for the specialized inclusion into a single fixed
ambient module, which can be zero.

Taking the direct sum of the phase blocks proves an actual local
isomorphism \(F_i/tF_i\simeq Q|_{U_i\times S^1}\). The integral
comparison used to obtain (14) is not canonical. These local
isomorphisms alone do not identify the global descent cocycles;
Section 3 supplies that identification by a different, global
argument.
