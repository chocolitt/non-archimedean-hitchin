# A multiplicative-reflection reduction for six involutions

5 September 2026.

This is an algebraic reduction of the rank-four, six-involution
central-class problem to an explicit rank-two character variety.
It does not assert that middle convolution preserves building
differentials or any Hitchin coefficient.

## 1. Normalized matrices and the central class

Work over a characteristic-zero field \(K\), enlarged by a finite
extension when necessary. Consider an absolutely irreducible tuple
of rank-four projective involutions, each of projective type
\((3,1)\), with product one. Choose the unique scalar normalization
\(A_i\) having eigenvalues \((1,1,1,-1)\). Then
\[
 A_i^2=I,\qquad \operatorname{rank}(A_i-I)=1,
 \qquad A_1\cdots A_6=\lambda I,\qquad \lambda^4=1.
 \tag{1}
\]

Use the orbicurve notation \(2D_i=F\), \(D=\sum_iD_i\).
The two projective lifting classes with odd local restrictions are
\(c_-=D\) and \(c_+=D+F\) in \(\operatorname{Pic}(\mathcal C)/4\);
here \(2F=0\). With these conventions,
\[
 \lambda=\pm i\ \Longleftrightarrow\ c_-,\qquad
 \lambda=\pm1\ \Longleftrightarrow\ c_+.
 \tag{2}
\]
One way to check the coarse component is to fix
\(\zeta_8^2=i\) and set \(B_i=\zeta_8A_i\in\mathrm{SL}_4\).
Each local lift has square \(iI\), while their product is
\(-i\lambda I=i^bI\). The presentation cocycle has class
\(D-bF\). Since \(F\) has order two, its parity gives (2).
The same parity conclusion holds with the opposite convention
for the presentation relation.

## 2. The star-quiver calculation

Take the star with central dimension four and six one-dimensional
leaves, with arrows from the leaves to the center. Factor
\[
 A_i=I+x_i y_i,\qquad y_i x_i=-2.
 \tag{3}
\]
The multiplicative-preprojective parameters are
\[
 \alpha=(4;1,1,1,1,1,1),\qquad
 q=(\lambda;-1,-1,-1,-1,-1,-1).
 \tag{4}
\]
Indeed the central ordered product is (1), and the leaf relation
is \((1+y_ix_i)^{-1}=-1\).

For \(\lambda=\pm i\), reflect at the central vertex. The
equivalence of [Crawley-Boevey--Shaw, Theorem 1.7 and
Section 4](https://arxiv.org/pdf/math/0404186) changes dimensions
and parameters to
\[
 \alpha'=(2;1,1,1,1,1,1),\qquad
 q'=(\lambda^{-1};-\lambda,-\lambda,-\lambda,
                         -\lambda,-\lambda,-\lambda).
 \tag{5}
\]
The reflected central matrices \(A_i'=I+x_i'y_i'\) consequently
have eigenvalues \(1,-\lambda^{-1}\) and product
\(\lambda^{-1}I\). Choose \(\kappa^2=-\lambda\) and put
\(T_i=\kappa A_i'\). Direct calculation gives
\[
 \det T_i=1,\qquad
 \operatorname{tr}T_i=t:=\kappa(1-\lambda^{-1}),\quad t^2=2,
 \qquad T_1\cdots T_6=I.
 \tag{6}
\]
For the last equality, \(\kappa^6=\lambda\). The eigenvalues
of each \(T_i\) are \(\kappa,\kappa^{-1}\), so its projective
order is four and \(T_i^4=-I\).

Conversely every absolutely irreducible tuple satisfying (6),
with the chosen value of \(t\), gives (5) after dividing by
\(\kappa\), and the inverse reflection reconstructs (1) with
the chosen \(\lambda\). Thus this is an equivalence on the
specified absolutely irreducible loci, not just a dimension count.

To check the irreducibility assertion directly, in both stars
the scalar \(y_ix_i\) is nonzero. Thus \(x_i\) is injective
and \(y_i\) is surjective. A simultaneous invariant central
subspace \(W\) defines the subrepresentation with leaf spaces
\(y_i(W)\). Conversely any subrepresentation has invariant
central space; zero or full central space forces respectively
zero or full leaf spaces. Hence central irreducibility is exactly
simplicity of the star representation, which the equivalence
preserves. The same argument after algebraic closure proves the
absolute assertion.

## 3. What this reduction establishes

The dimension-vector form is
\[
 (\alpha,\alpha)=2(4^2+6-6\cdot4)=-4.
\]
For an absolutely simple object, the self-extension formula of
[Crawley-Boevey--Shaw, Theorem 1.6](https://arxiv.org/pdf/math/0404186)
therefore gives \(\dim_K\operatorname{Ext}^1=6\). These are
not rigid local systems merely by virtue of their six local
conjugacy classes. Also their Lemma 5.1 rules out \(\lambda=1\)
in (1): it would require
\((\alpha,\epsilon_0)=8-6\le0\).

In particular the class \(c_-\) has a concrete characteristic-zero
rank-two reduction with six finite-order local monodromies. There
is no rank or Scott-inequality obstruction to this class. To turn
the reduction into a restriction on the rank-four building
coefficient \(q_3\), one still needs a separate theorem or a
direct calculation comparing the harmonic data before and after
the reflection. The algebraic equivalence above supplies neither.

The distinct complex fixed-class obstruction is recorded in
[the six-involution Higgs note](six_involution_rank_four_fixed_class_obstruction.md).
No conclusion about the arithmetic occurrence of its excluded
spectra is drawn here.
