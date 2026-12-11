# Closed two-form obstructions for rational triple points

**Correction, September 4, 2026.** The original quotient-reduction
routine was incorrect, and the original first-order exclusions of
`B_{0,4}` and `D_0` were false. The corrected routine and an independent
full-matrix computation agree: `B_{0,4}` requires the weighted argument
in Section 4, while `D_0` is excluded at second order. Section 5 gives
an additional direct proof for `D_0`. The other 28 finite exclusions
survive. See [the audit](audit_rational_classification_2026_09_04.md)
and [independent full-matrix checker](audit_rational_triple_full_matrix.py).

This note excludes the non-A families in Tyurina's rational-triple
classification, apart from `C_{m,0}` and the odd family `B_{0,2k-1}`,
which require the separate weighted calculation. The even family
`B_{0,2k}` is treated uniformly in Section 4 below. The finite
calculations here are exhaustive finite jet calculations with rational
arithmetic, not checks of finitely many members of an unbounded family.

The source for the normal forms and their parameter ranges is
Shibata--Tam, *Characterization of 2-dimensional normal
Mather--Jacobian log canonical singularities*, Tohoku Math. J.
**71** (2019), 123--136, Proposition 2.3, which reproduces Tyurina's
classification. A primary copy is
[available here](https://www.jstage.jst.go.jp/article/tmj/71/1/71_1552100445/_pdf/-char/ja).
The same paper recalls Artin's formula `embedding dimension =
multiplicity + 1` for rational surface singularities in the proof of
Proposition 2.2. Thus a singular normal rational Lagrangian surface
in a symplectic fourfold must be a rational triple point, after the
complete-intersection exclusion.

## 1. The finite linear obstruction

Let `I=(f_1,f_2,f_3)` be one of these normal prime ideals in
`S=C{x,y,z,w}`, and let `m=(x,y,z,w)`. All its equations have order
at least two. Write an ambient holomorphic two-form as

\[
\Omega=\sum_{i<j}a_{ij}(x,y,z,w)\,dz_i\wedge dz_j,
\qquad (z_1,z_2,z_3,z_4)=(x,y,z,w).
\]

If `Omega` is closed and vanishes on the smooth surface, then

\[
d\Omega=0,\qquad
\Omega\wedge df_1\wedge df_2\in I\,dx\wedge dy\wedge dz\wedge dw.
\tag{1}
\]

The second assertion follows by restriction to the smooth locus and
the radicality of `I`. It is only used as a necessary condition.

Fix `D>=1`, and retain the coefficient terms of `Omega` of ordinary
degree at most `D`, calling the resulting form `Omega_{<=D}`. Because
`df_i` have coefficient order at least one, (1) implies

\[
d\Omega_{\le D}=0,\qquad
\Omega_{\le D}\wedge df_1\wedge df_2
 \in I+\mathfrak m^{D+3}.
\tag{2}
\]

Here the first equality means the polynomial three-form of coefficient
degree at most `D-1`; all higher terms of `dOmega` start in degree
`D`. Conditions (2) are a finite homogeneous linear system in the
coefficients of `Omega_{<=D}` and in the coefficients of multipliers
of the `f_i`. Only the image of `I` modulo `m^{D+3}` enters it.

The script `rational_triple_two_form_jet_check.py` builds this system
directly. It allows every coefficient monomial of degree at most `D`,
adds every needed monomial multiple of each `f_i`, and performs exact
Gaussian elimination over the rational numbers. Its six constant
coordinates are ordered

\[
(a_{xy},a_{xz},a_{xw},a_{yz},a_{yw},a_{zw}).
\]

For a constant value `a`, nondegeneracy is equivalent to

\[
q(a)=a_{xy}a_{zw}-a_{xz}a_{yw}+a_{xw}a_{yz}\ne0.
\tag{3}
\]

The script checks that the polarization of `q` vanishes on every
pair of basis vectors of the permitted constant subspace. This
certifies that all its elements are degenerate over `C`. A positive
control recovers the symplectic line
`dx wedge dw - 3 dy wedge dz` for the twisted cubic.

## 2. Results of the finite systems

The following are upper bounds on the constant subspace allowed by
(2). Every displayed subspace consists of degenerate two-forms.

| Family and parameters | D | Allowed constant values |
| --- | ---: | --- |
| `C_{m,n}`, `m>=3,n>=1` | 1 | `span(dx wedge dz, dx wedge dw)` |
| `B_{n,2k-1}`, `n>=1,k>=2` | 1 | `dx wedge span(dy,dz,dw)` |
| `F_0` | 2 | `C(dx wedge dz)` |
| `F_n`, `n>=1` | 2 | `span(dx wedge dz, dx wedge dw)` |
| `B_{n,2k}`, `n>=1,k>=2` | 1 | `dx wedge span(dy,dz,dw)` |
| `D_0` | 2 | `C(dx wedge dz)` |
| `D_1` | 2 | `span(dx wedge dz, dx wedge dw)` |
| `D_n`, `n>=2` | 2 | `dx wedge span(dy,dz,dw)` |
| `E_{6,0}`, `E_{0,7}` | 1 | `C(dy wedge dz)` |
| `E_{7,0}` | 1 | `dy wedge span(dz,dw)` |
| `H_{3k-1}`, `H_{3k}`, `H_{3k+1}`, `k>=2` | 1 | `C(dy wedge dz)` |

The normal-form equations are entered verbatim in the script. For
example the `D_n` family is

\[
\bigl(x(y^2+z)-y^{n+1}w^2,\quad
w^3-z(y^2+z),\quad xw-y^{n+1}z\bigr).
\]

The three `H` families are respectively

\[
\begin{aligned}
H_{3k-1}:&\quad ((xw+x^k)z-y^2,\;yw-z^2,\;(xw+x^k)w-yz),\\
H_{3k}:&\quad (xwz-(y+x^k)y,\;yw-z^2,\;xw^2-(y+x^k)z),\\
H_{3k+1}:&\quad (xw(z+x^k)-y^2,\;yw-(z+x^k)z,\;xw^2-yz).
\end{aligned}
\]

## 3. Why the finite list covers every parameter

For `D=1`, only the equations modulo `m^4` matter; for `D=2`, only
their images modulo `m^5` matter. Therefore the parameter ranges
reduce to the following finite representatives:

* `C`, with `n>=1`: `m=3` or `m>=4`, and `n=1` or `n>=2`.
* Both `B` families, with `n>=1`: `k=2` or `k>=3`, and `n=1` or
  `n>=2`.
* `F`: `n=0,1,2`, or `n>=3`.
* `D`: `n=0,1,2`, or `n>=3`.
* Each `H` family: `k=2` or `k>=3`.

For instance, in `H_{3k-1}` the terms involving `x^k` have degree
`k+1` in the equations, so they disappear modulo `m^4` for every
`k>=3`. In `D_n`, the term `y^{n+1}z` disappears modulo `m^5` for
every `n>=3`, and its other parameter-dependent term disappears even
earlier. The corrected script checks 29 obstruction patterns, as well
as the positive cubic control. It also asserts that the first-order
systems for `B_{0,4}` and `D_0` retain a symplectic constant value;
these regression controls detect the error in the original reducer.

This proves the exclusions in the table for arbitrary holomorphic
symplectic forms in the displayed coordinates. It is not restricted
to constant symplectic forms or to equivariant forms.

## 4. The remaining even B family

Consider `B_{0,2k}`, `k>=2`, with ideal

\[
I=\bigl(x(z+y^k)-y^2w,\quad yw^2-z(z+y^k),\quad xw-yz\bigr).
\tag{4}
\]

Its positive weights are

\[
\operatorname{wt}(x,y,z,w)=(3,2,2k,2k-1).
\]

For `k=2` and for the common first-order truncation with `k>=3`, the
corrected first-jet calculation gives

\[
\Omega_0\in\operatorname{span}
\{dx\wedge dy,\;dx\wedge dz,\;
  -\tfrac23 dx\wedge dw+dy\wedge dz\}.
\tag{5}
\]

Thus a nondegenerate constant value would require nonzero paired
coefficients of `dx wedge dw` and `dy wedge dz`. Both have weight
`2k+2`. Decompose a hypothetical holomorphic form into weighted
homogeneous parts. Since (4) is weighted homogeneous, closedness and
vanishing on the smooth locus hold for each part. Its weight-`2k+2`
part necessarily has the form

\[
\Omega^{(2k+2)}=
A\,dx\wedge dw+B\,dy\wedge dz+P(x,y)\,dx\wedge dy,
\qquad \operatorname{wt}P=2k-3.
\tag{6}
\]

Indeed, the other possible coefficient weights are negative or one;
the latter cannot occur because every coordinate weight is at least
two. The coefficient of `dx wedge dy` has weight `2k-3`, smaller
than the weights of `z,w`, so it only depends on `x,y`. Every form
in (6) is closed. When `k=2`, the required weight of `P` is one,
so `P=0`; the same restriction argument still applies.

On a dense rational chart of (4), put `Delta=y^3-x^2`. The equations
give

\[
w=\frac{x y^{k+1}}\Delta,\qquad
z=\frac{x^2 y^k}\Delta.
\]

The restriction of (6), multiplied by `Delta^2`, has coefficient

\[
x y^k\bigl([A(k-2)-2B]y^3-A(k+1)x^2\bigr)
 +P(x,y)\Delta^2
\tag{7}
\]

in front of `dx wedge dy`. Since `gcd(Delta,xy)=1`, equation (7)
can vanish only if `Delta^2` divides the expression in parentheses.
That expression has weight six, whereas `Delta^2` has weight twelve.
It must therefore vanish identically. Its two coefficients give

\[
A(k+1)=0,\qquad A(k-2)-2B=0,
\]

so `A=B=0`. This removes the only potentially nondegenerate pair in
(5), and excludes every member of the even B family.

## 5. An independent weighted exclusion of D_0

For this case the equations are

\[
x(y^2+z)-yw^2=0,\qquad w^3-z(y^2+z)=0,\qquad xw-yz=0,
\]

with weights `(x,y,z,w)=(5,3,6,4)`. The weight-seven component of an
ambient two-form can only be a constant multiple of `dy wedge dw`;
its restriction is nonzero. The weight-eight component can only be
a constant multiple of `dx wedge dy`, whose restriction is also
nonzero. Thus those two constant coefficients vanish. A nonzero
Pfaffian at the origin can then come only from the constant terms
`A dx wedge dw+B dy wedge dz`. These make up the entire weight-nine
component: coefficient weights one and two are unavailable.

On the dense chart `x=yz/w`, `w^3=z(z+y^2)`, the restriction of that
component, multiplied by `w(2z+y^2)`, is

\[
A z(2z-y^2)+3B w^3
 =(2A+3B)z^2+(-A+3B)y^2z.
\]

The functions `y,z` are algebraically independent, so both coefficients
vanish and `A=B=0`. Hence no ambient two-form vanishing on this surface
can be nondegenerate at the origin. This independently verifies the
corrected second-order exclusion, without requiring closedness.

## Status

The finite calculations plus Section 4 uniformly exclude `B_even`,
`D`, `E`, `F`, and `H`, as well as the positive-secondary-parameter
members of `B_odd` and `C`. The `A` family is handled by the reduced
tangent-cone argument. Completing the rational case therefore only
requires the two weighted calculations for `B_{0,2k-1}` and
`C_{m,0}`. No statement about a nonrational normal Lagrangian surface
is proved by these calculations.
