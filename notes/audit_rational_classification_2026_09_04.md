# Audit of the rational-surface classification, 4 September 2026

This is a fresh audit of the rational part of the proposed classification,
not an endorsement of the separate assertion that every normal Lagrangian
surface is rational. The independent auditor preserved the original proof
files; the corrections described here were subsequently applied to them.

**Result:** the original finite-jet certificate has a real elimination bug
and two false entries in its table. Both gaps in the rational classification
can be repaired. An independent full-matrix calculation verifies the other
28 exclusions, and there are elementary weighted proofs for the two cases
whose asserted first-jet exclusions were false. No counterexample to the
rational classification was found.

## 1. A concrete defect in the original certificate

In the original `rational_triple_two_form_jet_check.py`,
`red(col, insert=False)` stopped
when it encounters the first coordinate not in the pivot dictionary. It
leaves any later pivot coordinates unreduced. The subsequent nullspace is
computed on these partially reduced vectors as ordinary vectors, rather
than on their images in the quotient. This can make the purported allowed
constant subspace too small.

For example, quotient a two-dimensional vector space by the second
coordinate axis. The vectors `(1,0)` and `(1,1)` are equal in the quotient.
The original reduction leaves both unchanged because their first coordinate
is a nonpivot. Their raw columns are linearly independent, although their
quotient images are equal. Thus this is a false-exclusion bug, not a harmless
conservative relaxation.

Correcting the reduction changes two asserted exclusions:

| Case | Original claim | Correct first-jet constant subspace |
| --- | --- | --- |
| `B_even(n=0,k=2)` | no symplectic value | span of `dx dy`, `dx dz`, `-(2/3) dx dw + dy dz` |
| `D_0` | no symplectic value | span of `dx dz`, `-(3/2) dx dw + dy dz`, `dz dw` |

Here adjacent differential symbols denote wedges. In particular, both
correct subspaces contain symplectic values.

There are very short exact witnesses. With the equations `f1,f2,f3` in
their original order and wedge coefficients interpreted relative to
`dx dy dz dw`, one has:

* For `D_0`, the constant closed form
  `Omega=(1/2) dx dw-(1/3) dy dz` satisfies
  `Omega wedge df1 wedge df2 + y f1 = 0 modulo m^4`.
* For `B_even(0,2)`, the constant closed form
  `Omega=dx dw-(3/2) dy dz` satisfies
  `Omega wedge df1 wedge df2 + 2 y f1 + w f3 = 0 modulo m^4`.

These are witnesses for the stated necessary first-jet conditions, not
actual symplectic forms making the full surfaces Lagrangian.

## 2. Independent computational verification

The new script
[`audit_rational_triple_full_matrix.py`](audit_rational_triple_full_matrix.py)
constructs every form-coefficient column and every equation-multiplier
column. It computes the kernel of the entire matrix using exact rational
RREF, and then projects that kernel to the six constant coefficients. It
does not use the original quotient-reduction routine. Only elementary
polynomial arithmetic is imported from the original script; that code was
also read directly.

Run:

```sh
python3 notes/audit_rational_triple_full_matrix.py
```

The calculation verifies:

* All 28 other claimed obstruction patterns still exclude a symplectic value.
* Both erroneous first-jet entries have the surviving forms above.
* `D_0` is excluded at coefficient degree `D=2` (the corrected quotient
  calculation leaves only `C(dx dz)`).
* The twisted-cubic positive control retains `dx dw-3 dy dz`.

The independent calculation checks its displayed survivor vectors by
substitution into the full matrix. It now also compares the entire allowed
constant subspace with that returned by the repaired quotient reducer;
all these subspaces agree. Both implementations are retained as
reproducible artifacts.

## 3. Repair of the even-B exceptional case

The existing weighted argument works for **every** `k>=2`, including the
previously omitted `k=2`. Give `(x,y,z,w)` weights `(3,2,2k,2k-1)`.
The weight-`2k+2` part containing the paired constants is

\[
 A\,dx\wedge dw+B\,dy\wedge dz+P(x,y)\,dx\wedge dy,
 \qquad \operatorname{wt}P=2k-3.
\]

For `k=2` this means `P=0`, since there are no weight-one monomials.
The corrected first-jet subspace above shows that nondegeneracy requires
the paired constants `A,B`. On the chart

\[
 \Delta=y^3-x^2,\qquad
 w=\frac{xy^{k+1}}\Delta,\qquad z=\frac{x^2y^k}\Delta,
\]

the restriction of the displayed component has numerator

\[
 xy^k\bigl([A(k-2)-2B]y^3-A(k+1)x^2\bigr)+P\Delta^2.
\]

Because `gcd(Delta,xy)=1`, the weight-six expression in brackets must be
divisible by `Delta^2`, of weight twelve. It is zero, so `A=B=0`.
Thus the required nondegenerate pair is impossible also for `k=2`.

## 4. An elementary replacement for the D0 certificate

This argument was supplied by the root agent and checked independently
here. The equations are

\[
 x(y^2+z)-yw^2=0,\qquad w^3-z(y^2+z)=0,\qquad xw-yz=0.
\]

Their positive weights are `(5,3,6,4)`. The weight-seven component of a
two-form can only be a constant multiple of `dy wedge dw`; the weight-eight
component can only be a constant multiple of `dx wedge dy`. Both have
nonzero restriction, so these two constants must vanish. The Pfaffian can
then be nonzero only through the coefficients of `dx wedge dw` and
`dy wedge dz`.

The weight-nine component is exactly

\[
 A\,dx\wedge dw+B\,dy\wedge dz.
\]

On the chart `x=yz/w`, `z^2+y^2z=w^3`, differentiation gives

\[
 z_y=-\frac{2yz}{2z+y^2},\qquad z_w=\frac{3w^2}{2z+y^2}.
\]

Multiplying the restricted coefficient relative to `dy wedge dw` by
`w(2z+y^2)` gives

\[
 A z(2z-y^2)+3B w^3
   =(2A+3B)z^2+(-A+3B)y^2z.
\]

The functions `y,z` are algebraically independent, so the two coefficients
are zero and `A=B=0`. This excludes a nondegenerate ambient form without
computer algebra and without assuming that it is homogeneous or closed.
Weighted components of any analytic form restrict separately because the
surface is weighted homogeneous.

## 5. Coverage of the list and the other weighted arguments

I compared the actual displayed equations and parameter ranges in
[Shibata--Tam, Proposition 2.3, printed pages 127--128](https://www.jstage.jst.go.jp/article/tmj/71/1/71_1552100445/_pdf/-char/ja)
with the script. They match, including both B parities, all three E forms,
all three H forms, and every lower parameter bound. This source explicitly
states that its nine types reproduce Tyurina's complete list of rational
triple points. This audit uses that published classification as an external
theorem; it does not reprove Tyurina's classification.

The finite truncation thresholds in the note are correct. If a term in an
equation has degree at least `D+3`, its derivative has degree at least
`D+2`; wedging it with another equation differential, whose coefficients
have order at least one, cannot affect the target modulo `m^(D+3)`.
Thus the finitely many representatives used by the script exhaust the
parameter dependence of the stated systems.

I differentiated the two rational charts in
`rational_triple_common_weight_exclusions.md` and checked the common
restriction table. The coefficient-weight enumerations are exhaustive,
including the special cases `C_(3,0)` and `B_odd(0,2)`. The relative-primality
and monomial-independence arguments correctly force the paired constants to
vanish. No gap was found in those two unbounded-family proofs.

## 6. The A-family tangent-cone argument

All three displayed quadratic ideals are indeed reduced, pure
two-dimensional and Cohen--Macaulay of multiplicity three. For the second,
the change `w'=x-w` gives the Stanley--Reisner ideal of a connected path.
For the third,

\[
 (y(x-w),y(z-w),xz-w^2)
   =(y,xz-w^2)\cap(x-w,z-w),
\]

and the displayed Hilbert--Burch matrix has exactly these minors.
The union is a quadric cone and a plane meeting in a line.

The multiplicity argument establishing that these quadratic ideals are the
whole initial ideal is valid. A nonzero ideal of a reduced pure-dimensional
ring is nonzero at some minimal prime: choose a nonzero element and use the
intersection of minimal primes being zero. Quotienting by that ideal removes
at least one top-dimensional component and strictly lowers multiplicity.
The surjection to the associated graded local ring, whose multiplicity is
also three, therefore has zero kernel.

The separate reduced-tangent-cone linearization proof was read. Its key
specialization uses smoothness of the flat deformation near a smooth point
of the reduced central fiber. That is valid. The quadratic primitive lies
in the initial ideal, can be removed by an actual equation, and the
nonresonant radial flow limit gives the claimed symplectic linearization.
No defect was found in this argument.

## 7. The ordinary-cone classification

The independent proof in `normal_legendrian_cone_classification.md` checks.
In particular:

* Normality of the standard graded affine cone gives projective normality
  and smoothness of its projective curve; it is not replaced by mere linear
  normality.
* For the least equation degree `s`, the Hamiltonian map
  `I_s -> H^0(C,T_C tensor L^(s-2))` is injective. A radial coefficient
  extends by normality; after a homogeneous lift, the coefficient
  polynomials have degree `s-1`, below the minimum equation degree. The
  resulting ambient identity and Euler contraction force the equation to
  be zero.
* The Riemann--Roch calculation leaves `(s,d,g)=(2,3,0)`, `(3,6,3)`, or
  `(2,4,1)`. The latter two are excluded by the indicated dimension bounds.
* The final uniqueness of the constant alternating form on the twisted
  cubic gives the symplectic, rather than merely linear, normal form.

Thus the rational classification survives this audit after the two explicit
repairs above. The original claim that its existing thirty-pattern script
already certified everything was false. This audit gives no conclusion on
the earlier normal-to-rational reduction or on the arithmetic microlocal
monodromy relation; those are separate proof obligations.
