# Normal rational Lagrangian surface germs

September 4, 2026.

**Audit correction.** The original finite-jet checker had a quotient
reduction error, giving false first-order exclusions for `B_{0,4}`
and `D_0`. Those exclusions have been replaced by direct weighted
arguments; `D_0` is also excluded by the corrected second-order
checker. An independent full-matrix computation verifies the other
28 patterns. The theorem below survives these repairs. See the
[detailed audit](audit_rational_classification_2026_09_04.md).

**Theorem.** Let `(Y,0)` be a normal rational complex surface germ
embedded as a Lagrangian subvariety of a smooth holomorphic symplectic
fourfold. If it is singular, it is analytically symplectomorphic to

\[
\{(a,b,c,d)=(u^3,u^2v,uv^2,v^3)\}\subset\mathbf C^4,
\qquad \Omega=da\wedge dd-3\,db\wedge dc.
\]

This is a statement about embedded germs, allowing an arbitrary
holomorphic symplectic form in a chosen analytic normal form. It does
not assert that every normal Lagrangian surface singularity is rational.
The proof assembles the geometric arguments and exact finite
calculations in the companion notes listed below.

## Reduction to rational triple points

The [complete-intersection argument](normal_lagrangian_complete_intersection_exclusion.md)
shows that a normal Lagrangian surface germ which is a complete
intersection is smooth. In brief, the pullback of the ambient radial
Liouville form to a resolution has zero periods: it is closed and
vanishes on each exceptional component. Its primitive descends by
normality. For an isolated complete intersection the module of Kahler
differentials is torsion-free, so this primitive can be adjusted in the
ambient space to yield a conformally symplectic vector field vanishing
along the germ. The kernel of its linearization is isotropic and
contains the Zariski tangent space. Thus the embedding dimension is
two.

It follows that a singular germ in the theorem has embedding dimension
four. Artin's multiplicity formula for rational surface singularities
then gives multiplicity three. We use Tyurina's complete list of
rational triple points, as reproduced in Proposition 2.3 of
[Shibata--Tam, Tohoku Math. J. 71 (2019), 123--136](https://www.jstage.jst.go.jp/article/tmj/71/1/71_1552100445/_pdf/-char/ja).
That paper also recalls the embedding-dimension formula in the proof
of Proposition 2.2. We use every normal form in its list, including
both parities of `B`, all three `E` forms, and all three `H` subfamilies.

An analytic isomorphism between two minimal embeddings of the same
germ extends to an ambient local biholomorphism: lift the four minimal
generators, and use the invertible linear part. Consequently the
symplectic form transports to a closed nondegenerate holomorphic
two-form in the coordinates of Tyurina's normal form. It is essential
here to exclude such variable-coefficient forms, not only constant
ones.

## Exclusion of the non-A families

The [finite-jet calculation](rational_triple_finite_jet_exclusions.md)
and its [exact rational-arithmetic certificate](rational_triple_two_form_jet_check.py)
exclude all the following parameter ranges:

| Family | Range excluded by finite jets |
| --- | --- |
| `C_{m,n}` | `m>=3, n>=1` |
| `B_{n,2k-1}` | `n>=1, k>=2` |
| `B_{n,2k}` | `n>=1, k>=2` |
| `D_n`, `F_n` | all `n>=0` |
| `E_{6,0}`, `E_{0,7}`, `E_{7,0}` | all three forms |
| `H_{3k-1}`, `H_{3k}`, `H_{3k+1}` | all `k>=2` |

For completeness, the finite certificate takes a coefficient jet of
a putative two-form `Omega` through degree `D`, where `D=1` or `2`.
Writing `I=(f1,f2,f3)`, necessary linear conditions are

\[
d\Omega_{\le D}=0,\qquad
\Omega_{\le D}\wedge df_1\wedge df_2\in I+\mathfrak m^{D+3}.
\]

All coefficient monomials and all required equation multipliers are
included. Exact elimination gives a subspace of possible constant
values on which the Pfaffian vanishes identically. Thus no such form
can be symplectic. The normal-form equations modulo the indicated
power of the maximal ideal take only finitely many values as the
parameters vary. The certificate enumerates those values, with the
thresholds justified in the companion note. Its corrected 29 obstruction
patterns pass, with `D_0` tested at second order. The
[independent full-matrix checker](audit_rational_triple_full_matrix.py)
agrees. Regression controls retain the two previously discarded
first-order possibilities, and the twisted-cubic positive control
retains the expected symplectic form.

The exceptional parameter ranges are covered uniformly as follows:

* `B_{0,2k}`, `k>=2`: Section 4 of the finite-jet note uses weights
  `(3,2,2k,2k-1)` and the rational chart
  `w=x y^(k+1)/(y^3-x^2)`, `z=x^2 y^k/(y^3-x^2)`. The critical-weight
  part of the restriction forces both coefficients of the only
  potentially nondegenerate pair to vanish.
* `D_0`: Section 5 of that note gives an independent weighted
  exclusion with weights `(5,3,6,4)`, repairing the false original
  first-order claim without relying on the new second-order check.
* `C_{m,0}`, `m>=3`, and `B_{0,2k-1}`, `k>=2`: the
  [common weighted calculation](rational_triple_common_weight_exclusions.md)
  treats their presentation `xz=yf`, `z^2=wf`, `xw=yz`. Its displayed
  restriction table and critical-weight identities exclude every
  member. Those identities do not even require closedness of the form.

This exhausts the non-A families.

## The A family has reduced tangent cone

The remaining equations, with `k>=l>=m>=1`, are

\[
x(y+w^k)-yw^m,\qquad
yz-(y+w^k)w^l,\qquad xz-w^{l+m}.
\]

Their quadratic terms generate the following ideals `J`:

\[
\begin{array}{c|l}
m\ge2 & (xy,yz,xz),\\
m=1,\ l\ge2 & (y(x-w),yz,xz),\\
m=l=1,\ k\ge2 & (y(x-w),y(z-w),xz-w^2).
\end{array}
\]

Each `J` is reduced, pure of dimension two, Cohen--Macaulay, and has
multiplicity three. In the first row this is the union of three
coordinate planes. In the second row, use `w'=x-w`: the ideal becomes
the squarefree monomial ideal `(yw',yz,xz)`, the Stanley--Reisner ideal
of a connected path with three edges. In the third row one has

\[
J=(y,xz-w^2)\cap(x-w,z-w),
\]

the union of a quadratic cone and a plane. A Hilbert--Burch matrix is

\[
\begin{pmatrix}
z-w&z\\
-(x-w)&w\\
0&-y
\end{pmatrix}.
\]

There is a surjection `C[x,y,z,w]/J -> gr_m O_Y`. Both sides have
dimension two and multiplicity three. Any nonzero ideal in the
reduced pure source is nonzero at a minimal prime, and quotienting by
it lowers the top-dimensional multiplicity. Hence the surjection
has zero kernel. The ordinary tangent-cone scheme is reduced.

If `k=l=m=1`, the equations themselves are homogeneous and define a
normal cone, so its tangent cone is again reduced.

The [Liouville linearization argument](normal_lagrangian_exactness_and_tangent_cones.md)
identifies a normal Lagrangian surface germ with reduced ordinary
tangent-cone scheme symplectically with that cone. The
[projectively normal Legendrian curve classification](normal_legendrian_cone_classification.md)
then gives a plane or the twisted-cubic cone. The singular case is the
latter. This proves the theorem.

## Consequence for the defect

Let `Mj` denote the cubic semi-invariant module of total degree `j`
modulo three. The previously computed local defects are

\[
d_y(M_0)=d_y(M_1)=0,\qquad d_y(M_2)=\frac13.
\]

Thus for every normal rational Lagrangian surface singularity, the
local criterion is exactly the exclusion of the class `M2`. The
canonical module is `M1`; its unique square root is `M2`. In the
square-root-compatible microlocal normalization, the excluded class
corresponds to trivial coefficient monodromy on `pi_1(Y_reg)=mu_3`.
This last exclusion requires information about the full singular
microlocal object. It does not follow from rationality or from the
existence of a square root alone.
