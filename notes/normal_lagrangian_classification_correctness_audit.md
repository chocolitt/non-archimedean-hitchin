# Correctness audit of the normal Lagrangian surface classification

September 4, 2026.

## Verdict and scope

The original argument was **not correct as written**: its finite-jet
certificate had a false-exclusion bug, and two first-order claims were
false. The error has been corrected. Both affected singularities have
direct weighted exclusions, and an independently constructed full matrix
verifies the remaining finite exclusions. After those repairs, this audit
finds no remaining gap in the geometric proof of the following statement:

> A singular normal complex surface germ embedded as a Lagrangian
> subvariety of a smooth holomorphic symplectic fourfold is holomorphically
> symplectomorphic to the twisted-cubic cone.

This statement concerns the embedded germ, with no hypothesis on its
degree over a chosen cotangent base. The audit below concerns this
geometric classification. It does not independently reverify the separate
arithmetic microsheaf construction or the disk-count relation used to
deduce a statement about the local defect of an arithmetic spectral line.

The proof still uses published results on normal surface derivations,
rational singularities, and the classification of rational triple points.
Their relevant statements and hypotheses were checked against the cited
sources; their published proofs have not all been reproved here.

## 1. The error and exact witnesses

The original checker formed a quotient by the columns corresponding to
nonconstant coefficients and equation multiples. It reduced a column only
until its first nonpivot entry. Later pivot entries remained. Consequently
the purported quotient map was not linear, and its subsequent kernel could
be too small.

For instance, modulo the second coordinate axis, `(1,0)` and `(1,1)` have
the same class. The old algorithm left both unchanged and treated them as
independent. This is a substantive error in a certificate of nonexistence.

Two claimed first-order exclusions fail. Write the variables as
`(x,y,z,w)`, their maximal ideal as `m`, and the three equations in each
family as `f1,f2,f3`. Interpreting wedge coefficients relative to
`dx wedge dy wedge dz wedge dw`, the following identities hold:

* For `D_0`, with equations
  `x(y^2+z)-yw^2`, `w^3-z(y^2+z)`, `xw-yz`, the nondegenerate closed form
  
  \[
  \Omega=\tfrac12 dx\wedge dw-\tfrac13dy\wedge dz
  \]
  
  satisfies `Omega wedge df1 wedge df2 + y f1 = 0 mod m^4`.
* For `B_{0,4}`, with equations
  `x(z+y^2)-y^2w`, `yw^2-z(z+y^2)`, `xw-yz`, the nondegenerate closed form
  
  \[
  \Omega=dx\wedge dw-\tfrac32dy\wedge dz
  \]
  
  satisfies `Omega wedge df1 wedge df2 + 2y f1 + w f3 = 0 mod m^4`.

Thus these are explicit counterexamples to the asserted necessary
first-order obstructions. They are not forms making the full analytic
surfaces Lagrangian.

The repaired checker eliminates every pivot in increasing order. It keeps
the two first-order examples as regression controls. The independent
checker constructs the entire system in all form coefficients and ideal
multipliers and takes its kernel directly. It never computes quotient
representatives. The two methods now agree on the **entire permitted
constant subspace** in every tested system, not just the nondegeneracy
verdict.

Both scripts were run successfully:

```sh
python3 notes/rational_triple_two_form_jet_check.py
python3 notes/audit_rational_triple_full_matrix.py
```

There are now 29 valid finite obstruction patterns: the 28 unaffected
patterns and `D_0` at second order. The other erroneous first-order
exclusion is replaced by the even-B weighted argument. The twisted cubic
continues to pass as a positive control.

## 2. Direct repairs of the two exclusions

For `B_{0,2k}`, use weights `(3,2,2k,2k-1)`. The corrected first-order
calculation shows that a nonzero constant Pfaffian requires the paired
terms `A dx wedge dw+B dy wedge dz`. The component of weight `2k+2`
containing them is exactly

\[
 A\,dx\wedge dw+B\,dy\wedge dz+P(x,y)\,dx\wedge dy,
 \qquad \mathrm{wt}(P)=2k-3.
\]

The existing rational-chart calculation forces `A=B=0` for every
`k>=2`. At the previously omitted endpoint `k=2`, `P` has weight one
and is zero. Nothing else in the calculation requires `k>=3`. Details
are in [Section 4 of the corrected exclusion note](rational_triple_finite_jet_exclusions.md).

There is a separate elementary repair for `D_0`, which also explains why
its first-order survivor does not extend. Its weights are `(5,3,6,4)`.
The weight-seven and weight-eight components force the constant
coefficients of `dy wedge dw` and `dx wedge dy` to vanish. Nondegeneracy
then requires the weight-nine component

\[
 A\,dx\wedge dw+B\,dy\wedge dz.
\]

On the dense chart `x=yz/w`, `w^3=z(z+y^2)`, its restriction vanishes
only if

\[
 (2A+3B)z^2+(-A+3B)y^2z=0.
\]

Algebraic independence of `y,z` gives `A=B=0`. This is a direct
exclusion for an arbitrary analytic two-form, without assuming that the
whole form is homogeneous or closed. Weighted components restrict
separately. The corrected second-order computation gives the same
nonexistence independently.

## 3. Audit of the earlier geometric reductions

The shortest proof uses the following chain. The longer formal
semisimple-torus and Poincare--Dulac route is unnecessary for this chain,
although it was also checked separately.

### Exactness and a nonnilpotent derivation

Let `Omega` be the constant Darboux form and
`lambda=i_(Euler/2)Omega`. On a resolution of the normal Lagrangian
surface, the pullback of `lambda` is closed and restricts to zero on every
exceptional component. A small plumbing neighborhood retracts onto that
divisor; all periods, including cycles in its incidence graph, vanish.
The holomorphic primitive descends by normality. An ambient lift `F`
therefore yields

\[
 D=\tfrac12\operatorname{Euler}-X_F,
 \qquad D(I_Y)\subset I_Y,
 \qquad \mathcal L_D\Omega=\Omega.
\]

The germ is minimally embedded: a defining equation with a nonzero
linear part would give a nonvanishing tangent Hamiltonian field, whose
flow would move the isolated singular point. Thus its cotangent space
has dimension four and agrees with the ambient cotangent space. The
linear part of `D` has trace two, by its action on `Omega^2`, so the
induced derivation is not nilpotent.

[Wahl, Section 3.16, printed p.283](https://www.numdam.org/item/CM_1985__55_3_269_0.pdf)
states the Scheja--Wiebe theorem for a **complete normal domain of
dimension two** with a nonnilpotent derivation. No Gorenstein assumption
is imposed in that statement. Wahl's notation on printed p.272 identifies
a good action with an analytic weighted homogeneous presentation.
Consequently the abstract germ has a positive action.

### A positive action can be made conformally symplectic

This needs proof; arbitrary positive weights do not automatically pair
for the given form. The key local lemma is that on a normal surface,
`df wedge dg=0` forces the classes of `f,g` in `m/m^2` to be dependent.
One proof makes the surface finite over `C{f,h}`, uses characteristic
polynomials to make the image of `(f,g)` a curve, and then extends its
normalization parameter by normality.

It follows that an ambient closed two-form of constant rank two cannot
annihilate a minimally embedded normal surface. If the ambient weights
are `w_i`, with sum `W`, decompose `Omega=sum Omega_j`. For `2j<W`,
the identity `Omega_j^2=0` follows by weight. The rank-two lemma forces
`Omega_j(0)=0`. Nondegeneracy of `Omega(0)` then comes entirely from
`Omega_(W/2)`, which is symplectic. The weighted Moser argument and
equivariant Darboux coordinates give a positive conformal-symplectic
grading. The relative Moser field is tangent to the surface, so the
comparison preserves the embedded germ.

### Positive conformal weights force rationality

The weighted Hilbert--Burch argument was checked term by term. If `s`
is the least equation degree, `k` the symplectic weight, and `a` the
canonical a-invariant, contraction with the weighted Euler field and a
Hamiltonian field gives a bilinear map without zero divisors

\[
 I_s\times(\omega_R)_{-a}\longrightarrow R_{s-k-a}.
\]

The non-Gorenstein condition excludes a constant nonzero contraction.
Isolatedness along maximal-weight axes gives the opposite degree bound,
so `s-k-a=w_min`. The Hopf dimension bound then forces a three-by-two
Hilbert--Burch matrix. The individual weight cases give `a<0`.
The Flenner--Watanabe criterion applies because the positively graded
normal surface is Cohen--Macaulay and smooth away from its vertex.

Two useful simplifications were identified during the audit. In this
weighted setting the complete-intersection exclusion can be proved using
the weighted Liouville form directly. Also, if exactly two coordinates
have maximal weight, the matrix bounds would put their entire plane
inside the irreducible surface, contradicting minimality; this case is
impossible before the more detailed tangent calculation.

## 4. Audit of the rational-to-cubic reduction

Artin's embedding-dimension formula makes the singular rational surface
a rational triple point. The equations and every parameter bound were
compared with [Shibata--Tam, Proposition 2.3](https://www.jstage.jst.go.jp/article/tmj/71/1/71_1552100445/_pdf/-char/ja),
which reproduces Tyurina's complete list.

The corrected finite calculations and uniform weighted arguments exclude
all non-A families. The finite parameter thresholds were checked at the
level of the truncated equations and their differentiated wedge terms.
The A-family quadratic ideals are reduced, pure, Cohen--Macaulay, and
have multiplicity three. Their surjections to the associated graded
rings are isomorphisms: a nonzero kernel would remove a minimal component
and lower multiplicity.

Reducedness of the tangent cone lets the quadratic term of the Liouville
primitive be removed by a defining equation. The resulting conformal
field has linear part `Euler/2`; its contracting flow linearizes the germ
symplectically to its ordinary cone. This checks the embedded symplectic
equivalence, rather than merely an abstract analytic classification.

For the resulting normal ordinary cone, projective normality is essential.
The independent Hamiltonian-map proof in the cone note gives an injection
`I_s -> H^0(C,T_C tensor O_C(s-2))`. Riemann--Roch and dimension bounds
leave precisely a line or a twisted cubic; singularity excludes the line.
This proof does not use the withdrawn assertion about linearly normal
Legendrian curves.

## 5. Degree of projection remains separate

The multiplicity-three conclusion does not force a specified finite
Lagrangian projection to have degree three. On the cubic

\[
 (a,b,c,d)=(u^3,u^2v,uv^2,v^3),
 \qquad\Omega=da\wedge dd-3db\wedge dc,
\]

take base coordinates `x=a+d^2`, `y=b` and momenta `d,-3c`. These are
symplectic coordinates. The local map has degree five: its pullback to
`C^2` has local degree

\[
 \dim_{\mathbf C}\mathbf C\{u,v\}/(u^3+v^6,u^2v)=15,
\]

and the quotient map `C^2 -> Y` has degree three. Thus the classification
can apply to a local spectral projection of degree five without changing
the intrinsic cubic germ.

## Detailed records

* [Exactness, positive actions, and linearization](audit_exactness_grading_2026_09_04.md).
* [Positive symplectic weights and rationality](audit_weighted_rationality_2026_09_04.md).
* [Rational classification, explicit error witnesses, and repairs](audit_rational_classification_2026_09_04.md).
* [Corrected finite-jet certificate](rational_triple_two_form_jet_check.py).
* [Independent full-matrix verification](audit_rational_triple_full_matrix.py).

The earlier statements that the original certificate had already been
fully validated should not be relied on. The corrected arguments and
reproducible checks above replace that claim.
