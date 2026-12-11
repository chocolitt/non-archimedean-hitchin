# Adversarial audit: positive grading, symplectic homogenization, and rationality

Date: September 4, 2026.

This audit re-derives the arguments in
`weighted_normal_lagrangian_rationality.md` and
`positive_grading_symplectic_homogenization.md` without relying on their
statements that earlier audits passed. It does **not** certify the separate
assertion that an arbitrary normal Lagrangian germ admits a positive action,
the classification of rational Lagrangian surfaces, or the microlocal
vanishing calculation.

## Finding

I found no mathematical gap in either of the two assigned arguments under
its stated hypotheses. In particular, the weighted Hilbert--Burch argument
does prove rationality for an isolated normal surface minimally embedded in
symplectic four-space with positive conformal symplectic weights. The
homogenization argument does reduce an abstract positive action to those
hypotheses. These are conditional statements; the input of a positive
action remains essential.

Two useful improvements are recorded below:

* The weighted proof can exclude the Gorenstein case internally, without
  using the general unweighted Liouville-exactness argument.
* The unequal-weight case with two maximal-weight coordinates can be
  excluded immediately by irreducibility. The longer tangent calculations
  in the original note are valid but unnecessary for rationality.

## A. Weighted commutative algebra

### A.1. Gorenstein exclusion can be proved inside the weighted setting

Normality of a surface ring implies Cohen--Macaulayness. A height-two
Gorenstein ideal in a regular ring is a complete intersection. Suppose
therefore that the weighted surface were a complete intersection.

Its module of Kähler differentials is torsion-free: the conormal resolution
has the form

\[
0\longrightarrow R^2\longrightarrow R^4
 \longrightarrow\Omega_R^1\longrightarrow0.
\]

The first map is injective by generic smoothness and the fact that its
source is torsion-free. The depth lemma gives depth at least one for the
cokernel. Any torsion is supported at the isolated singular point and hence
has finite length, which is impossible at positive depth.

Let \(E\) be the weighted Euler field, and let the symplectic form have
weight \(k>0\). Then

\[
\lambda=k^{-1}\iota_E\omega,\qquad d\lambda=\omega.
\]

Because \(E\) is tangent to the Lagrangian surface, \(\lambda\) vanishes
on its smooth locus. Torsion-freeness makes its class zero in
\(\Omega_R^1\). Thus, modulo the ideal, \(\lambda\) is a linear combination
\(\sum a_i df_i\). For \(F=\sum\widetilde a_i f_i\), the vector field

\[
V=k^{-1}E-X_F
\]

vanishes on the surface and satisfies \(\mathcal L_V\omega=\omega\).
Consequently its linear part \(A\) annihilates the Zariski tangent space,
and

\[
\omega(v,w)=\omega(Av,w)+\omega(v,Aw).
\]

Hence \(\ker A\) is isotropic and has dimension at most two. This forces
the surface to be smooth. Thus the singular weighted case is not
Gorenstein. No resolution or general exactness lemma is needed for this
part of the weighted proof.

### A.2. Hilbert--Burch shifts and the canonical module

Write the minimal resolution as

\[
0\to\bigoplus_{j=1}^{r-1}S(-b_j)
\xrightarrow{M}\bigoplus_{i=1}^{r}S(-d_i)
\to S\to R\to0.
\]

All nonzero entries have strictly positive degree \(b_j-d_i\). Each
generator is a nonzero maximal minor, so comparison of its degree gives
\(\sum d_i=\sum b_j\). Each row has a nonzero entry; otherwise the
maximal minors would not be a minimal list of nonzero generators. Thus
every \(d_i<b:=\max b_j\).

The ambient canonical module is \(S(-\sum w_i)=S(-2k)\). Dualization
presents \(\omega_R\) with generators of degrees \(2k-b_j\). Its least
degree is \(2k-b\); none of the source summands can contribute a relation
in that degree, since their generator degrees \(2k-d_i\) are strictly
larger. It follows that

\[
a(R)=b-2k,
\qquad \dim(\omega_R)_{-a(R)}=\#\{j:b_j=b\}.
\]

This explicitly verifies the sign and the dimension assertion at original
lines 68--73. Minimality similarly gives \(\dim I_s=u\), where
\(s=\min d_i\) and \(u=\#\{i:d_i=s\}\).

### A.3. The contraction map

For \(F\in I_s\), \(X_F\) is tangent on the smooth locus, because its
symplectic pairing with every tangent vector is \(dF\), which vanishes.
Its derivation weight is \(s-k\).

If \(X_F\) and \(E\) were generically dependent, their ratio would be a
regular function on the whole punctured surface: \(E\) has no zeros there,
and a local nonzero component gives the ratio. Normality extends this
ratio to a homogeneous element \(h\in R_{s-k}\). After lifting \(h\),
each coefficient of \(X_F-\widetilde hE\) has degree

\[
s-k+w_i<s,
\]

because the symplectic partner weight \(k-w_i\) is positive. A polynomial
in the ideal of degree less than its least generator degree is zero.
Therefore this vector field vanishes identically in the ambient space.
Weighted Euler's identity then gives \(sF=0\), a contradiction. Negative
or zero possible weights for \(h\) introduce no exception to this argument.

On the smooth surface, every nonzero canonical section is nonzero at the
generic point. Therefore

\[
(F,\kappa)\longmapsto\kappa(E,X_F)
\]

has no zero divisors. Its weight is
\(d=s-k-a(R)\), with the indicated canonical grading (the ordinary
equivariant grading of top forms). Normality extends the contraction to
\(R_d\).

If \(d=0\), a nonzero contraction is a nonzero constant, so \(\kappa\)
never vanishes on the punctured surface. Reflexive extension would
trivialize the canonical module. The already excluded Gorenstein case
therefore rules this out. Consequently \(d\ge w_{\min}\).

The Hopf inequality is applicable over \(\mathbf C\): the kernel of the
linearized bilinear map is disjoint from the Segre variety. The projective
dimension inequality gives image dimension at least \(u+v-1\), hence
\(\dim R_d\ge u+v-1\). Surjectivity of the bilinear map is not used.

### A.4. Isolatedness and the maximal-weight subspace

Every matrix entry has degree at most \(b-s=k-d\). A coordinate of larger
weight could occur in no entry. On its axis all entries would be zero,
so all maximal minors and their first derivatives would vanish, since
their size is at least two. This really does produce singular points of
the surface: the minors define its ideal and all differentials vanish.

Therefore \(w_{\max}\le k-d\). Using
\(w_{\max}+w_{\min}=k\), one gets \(d\le w_{\min}\), hence equality.
The least-weight part of the coordinate ring consists exactly of the
minimal-weight coordinates; minimality of the embedding excludes linear
relations among them.

Let \(H\) be the maximal-weight coordinate space. On \(H\), only the
\(u\)-by-\(v\) corner can survive, and its entries are linear forms. If
either \(u\) or \(v\) is at most \(r-3\), the matrix has rank at most
\(r-3\) at every point of \(H\), and the differentials of all
\((r-1)\)-minors vanish there. This verifies
\(u,v\ge r-2\). This step needs only a necessary singularity condition,
not any converse rank criterion.

### A.5. The cases of the weight multiplicities

With all weights equal to \(w\), all nonzero entries are ordinary linear
forms. Every nonzero maximal minor consequently has degree \((r-1)w\),
and every column degree is \(rw\). Thus \(u=r,v=r-1\). The Hopf bound
forces \(2r-2\le4\), so \(r=3\) and \(a=-w<0\).

With unequal weights, the multiplicity \(m\) of both the smallest and
largest weights is at most two. The bounds give \(r=3\). The corner must
not be zero at a nonzero point of \(H\); its linear entries therefore
give an injective linear map from \(H\), so \(m\le uv\). Combining this
with \(u+v-1\le m\) gives exactly the three cases in the note.

For \(m=1\), write the matrix as

\[
\begin{pmatrix}A&Z\\B&C\\D&F\end{pmatrix}.
\]

At a nonzero point of the maximal-weight axis, only \(Z\) is nonzero.
The differentials of the minors span precisely \(dB,dD\). Because
\(B,D\) have degree less than the weight of that axis, their differentials
there are their ordinary linear parts at the origin. Isolatedness makes
these independent. The tangent vector to the axis has symplectic dual a
nonzero multiple of the unique minimum-weight coordinate differential
\(dx\). The Lagrangian condition puts \(dx\) in that conormal span.
Homogeneity therefore forces one of the two lower-left entry degrees to
be \(w_{\min}\).

With \(\delta=b-b_1\) and \(\alpha_i=b_1-d_i\), the shift identity gives

\[
b=\alpha_1+\alpha_2+\alpha_3+2\delta,
\qquad k=w_{\min}+\alpha_1+\delta.
\]

After labeling \(\alpha_2=w_{\min}\), this is
\(a=\alpha_3-\alpha_1-w_{\min}<0\). All signs and indices check.

For \(m=2\), the allowed corners are \(1\)-by-\(2\) or
\(2\)-by-\(1\), so the matrix has rank at most one on the entire
two-dimensional plane \(H\). Thus \(H\subset Y\). Since \(Y\) is
irreducible of dimension two, this forces \(Y=H\), contrary to minimal
embedding dimension four. This gives a shorter exclusion of both cases.

I also checked the original longer calculations. In the first case,
the two lower rows must each supply a nonzero linearized minor and hence
both have degree \(w\). In the second, the conormal span is generated by
the bottom-left differential and a combination of the top-left
differentials. These force \(\beta=w=\alpha\), contradicting
\(\beta<\alpha\). Thus the written calculations are consistent even
though the irreducibility observation supersedes them.

### A.6. Rationality criterion

I opened the primary source
[Kurano--Sato--Singh--Watanabe, Theorem 5.1, printed p.12](https://arxiv.org/pdf/0901.0687).
Its precise hypotheses are a normal finitely generated
\(\mathbf N\)-graded ring over a characteristic-zero field; the criterion
requires Cohen--Macaulayness, negative \(a\)-invariant, and rational
singularities away from the graded maximal ideal. All hold here: the
punctured surface is smooth. There is no hidden standard-grading
assumption. The cited theorem supports exactly the needed implication.

## B. Analytic homogenization

### B.1. Differential dependence of two functions

For a nonconstant \(f\) on a normal surface germ, one can choose \(h\)
so that \((f,h)\) is a parameter ideal. The associated finite map to a
smooth surface makes \(R\) finite free over \(\mathbf C\{f,h\}\), by
Cohen--Macaulayness and the regularity of the base.

Over the unramified locus, the characteristic polynomial of multiplication
by \(g\) is the product over the sheets. The identity
\(df\wedge dg=0\) makes each sheet value independent of \(h\) locally.
Consequently all characteristic coefficients have zero \(h\)-derivative
on a dense open set and hence everywhere. This proves that \(g\) is
integral over \(\mathbf C\{f\}\).

The kernel of \(\mathbf C\{x,y\}\to R\), with \(x\mapsto f,y\mapsto g\),
is then a height-one prime: it contains the nonzero characteristic
relation, and cannot have height two because \(f\) is nonconstant. It
defines an irreducible analytic curve. Its finite normalization
\(\mathbf C\{t\}\) embeds in \(\operatorname{Frac}R\); every one of its
elements is integral over \(R\), so normality puts it in \(R\).
The parameter \(t\) lies in the maximal ideal. Thus \(f=F(t),g=G(t)\),
and their cotangent classes are dependent. This proves the lemma without
using the optional analytic-image theorem cited in the note.

### B.2. Rank-two closed forms

The hypotheses \(\alpha^2=0\) and \(\operatorname{rank}\alpha(0)=2\)
make the rank constantly two near the origin. Closedness makes the
kernel distribution integrable and the form basic for its local
quotient. On that smooth two-dimensional quotient, holomorphic Darboux
coordinates give \(\alpha=df\wedge dg\), with independent ambient
cotangent classes. Restriction to the normal surface and B.1 contradict
minimality of the embedding. The proof uses the ambient identity
\(\alpha^2=0\), not just degeneracy of its constant term.

### B.3. The middle weight

After diagonalizing the positive action, every weight component
\(\Omega_j\) is polynomial, closed, and zero on tangent planes to
\(Y_{\rm reg}\). The latter assertion follows by circle averaging the
pullbacks, using invariance of \(Y\).

Put \(W=\sum w_i\). If \(2j<W\), the coefficient of
\(\Omega_j^2\) has negative weight and is zero. B.2 therefore forces
\(\Omega_j(0)=0\). A wedge of two constant components can contribute to
the ambient volume only when their weights sum to \(W\). It follows that
the nonzero Pfaffian of \(\Omega(0)\) comes entirely from weight
\(k=W/2\). In particular, \(W\) is even and \(\Omega_k\) is symplectic.
There is no assumption that a randomly selected weight component remains
nondegenerate; this Pfaffian argument proves it for the specified one.

### B.4. The two Moser arguments

The primitive
\(\eta=\sum_{j\ne k}j^{-1}\iota_E\Omega_j\) converges because all
weights are positive. It has zero restriction to \(TY_{\rm reg}\),
satisfies \(d\eta=\Omega-\Omega_k\), and vanishes at the origin.
The interpolating forms have constant nonzero Pfaffian at the origin:
all constant weight components below \(k\) are absent, so only the two
weight-\(k\) factors can contribute. A uniform neighborhood exists for
the compact parameter interval.

The resulting holomorphic time-dependent Moser vector field is tangent
to \(Y_{\rm reg}\), hence preserves the radical ideal of \(Y\), and
fixes the origin. Its flow through time one exists after shrinking. The
identity is \(\Phi_1^*\Omega=\Omega_k\), and the conjugated action
\(\Phi_1\rho_t\Phi_1^{-1}\) has the required conformal property.
The order and direction of this conjugation check.

The second Moser argument, from \(\Omega_k\) to its constant term,
has a weight-zero vector field vanishing to ordinary order at least two.
Its flow commutes with the weighted action, so the transformed surface
remains weighted homogeneous. This flow need not preserve the original
surface; the note correctly uses the transformed surface here.

### B.5. Analytic versus polynomial actions

Circle averaging lifts an eigenbasis of the intrinsic cotangent space to
holomorphic eigenfunctions. Minimality makes their ambient lifts a
coordinate system. The precise supporting primary reference is
[Lawson--Yau, Proposition 2.2 and Remark 2.6, printed pp.564--566](https://www.numdam.org/item/10.24033/asens.1544.pdf),
which I opened and checked. These statements give the required minimal
equivariant embedding and ambient coordinate change.

An invariant analytic ideal has each weight component in the ideal.
Positive weights make those components polynomials. Their polynomial
ideal is finitely generated, and weighted partial sums converge in the
maximal-ideal topology. Ideals in the analytic local ring are closed in
that topology by the Krull intersection theorem, proving equality with
the extended polynomial ideal. No assertion of analytic completeness is
needed. Normality and smoothness off the origin propagate to the entire
polynomial cone by positive scaling.

## Scope of this audit's conclusion

The following implication has survived the checks above:

\[
\text{normal Lagrangian surface germ in }\mathbf C^4
\ +\ \text{abstract positive action}
\quad\Longrightarrow\quad
\text{rational surface singularity}.
\]

The statement is for a minimal singular embedding. Supplying minimality
in the general situation and, especially, supplying the positive action
are separate inputs. Nothing in this audit makes the latter automatic.
Likewise, passing from rationality to the cubic-cone classification and
from that classification to arithmetic microlocal vanishing requires the
other proof components to pass their own audits.
