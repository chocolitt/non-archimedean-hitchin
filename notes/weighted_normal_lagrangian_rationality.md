# Positive symplectic weights force rationality for normal Lagrangian surfaces

September 4, 2026. This is a new argument. Its canonical-module,
Hilbert--Burch, bilinear, and tangent-space steps have passed two
independent audits.

## Statement and scope

**Theorem.** Let `S=C[z_1,z_2,z_3,z_4]` have positive integer
weights `w_i`, let `I` be a homogeneous prime ideal, and suppose
`R=S/I` is a normal surface ring, singular only at the vertex, with
embedding dimension four. Suppose a **constant nondegenerate**
symplectic form `omega` on the ambient four-space is homogeneous of
weight `k`, and `Spec R` is Lagrangian. Then `R` has a rational
singularity.

The essential extra hypothesis is a positive grading that is
conformal symplectic for the ambient form. The theorem does not show
that every normal Lagrangian germ possesses such a grading. Nor does
it apply automatically to an abstract quasihomogeneous singularity
embedded Lagrangian for a form with several different weights.

The proof below uses the already established exclusion of singular
normal Lagrangian complete intersections in dimension four, proved in
`normal_lagrangian_complete_intersection_exclusion.md`. A codimension
two Cohen--Macaulay Gorenstein ideal is a complete intersection, so
our ring is not Gorenstein. Normality in dimension two gives
Cohen--Macaulayness.

For an isolated normal positively graded surface, rationality is
equivalent to `a(R)<0`, by the Flenner--Watanabe criterion. A precise
source with the general positive grading is
[Kurano--Sato--Singh--Watanabe, *Multigraded rings, diagonal subalgebras,
and rational singularities*, Theorem 5.1](https://arxiv.org/pdf/0901.0687).
That paper attributes the criterion to Flenner, *Rationale
quasihomogene Singularitaeten*, Arch. Math. **36** (1981), 35--44, and
Watanabe, *Rational singularities with k*-action*, Lecture Notes in
Pure and Applied Mathematics **84** (1983), 339--351.

## 1. Weights, Hilbert--Burch, and the canonical module

The symplectic pairing identifies a coordinate space of weight `w`
with the dual of that of weight `k-w`. Thus

`sum_i w_i=2k`, and `w_min+w_max=k`.

Let `r` be the minimal number of generators of `I`. Since the ring
is not a complete intersection, `r>=3`. Write its minimal graded
Hilbert--Burch resolution as

```
0 -> direct_sum_(j=1)^(r-1) S(-b_j)
  -> direct_sum_(i=1)^r S(-d_i) -> S -> R -> 0.
```

Let `M` denote the `r` by `r-1` matrix in this resolution. Its entry
`M_ij` has degree `b_j-d_i`; a nonzero entry has positive degree by
minimality. The maximal minor omitting row `i` gives the generator
of degree `d_i`. In particular, `sum_i d_i=sum_j b_j`.

Put

```
s=min_i d_i,       b=max_j b_j,
u=#{i:d_i=s},      v=#{j:b_j=b}.
```

Dualizing the resolution against `S(-2k)` gives

`a:=a(R)=b-2k`, and `dim_C (omega_R)_(-a)=v`.

The last equality uses minimality: the generators of least degree in
the canonical module have no scalar relations. Also `dim_C I_s=u`.

## 2. A nondegenerate bilinear contraction

Let `E=sum_i w_i z_i partial_(z_i)` be the weighted Euler field.
It is tangent to the cone and nowhere zero on its punctured smooth
locus `U`. For `F in I_s`, define `X_F` by `i_(X_F)omega=dF`.
It has derivation weight `s-k` and is tangent to `U` because `U` is
Lagrangian.

If `F!=0`, the two vector fields `E,X_F` are generically independent
on `U`. Indeed, suppose `X_F=hE` on `U`. As `E` is nowhere zero, the
coefficient `h` is regular on `U`, hence extends to `R` by normality,
with weight `s-k`. Choose a homogeneous ambient representative
`h_tilde` (or zero if the weight is negative). Each coefficient of
`X_F-h_tilde E` has weight

`s-k+w_i=s-(k-w_i)<s`.

It vanishes on the cone, so minimality of `s` makes it identically
zero in `S`. But then weighted Euler's identity gives

`sF=dF(E)=omega(X_F,E)=h_tilde omega(E,E)=0`, a contradiction.

For a nonzero `kappa in (omega_R)_(-a)`, regard `kappa` as a regular
two-form on `U`. The contraction

`B(F,kappa)=kappa(E,X_F)`

is nonzero whenever both arguments are nonzero. It is regular on
`U`, extends normally to `R`, and has degree

`d=s-k-a`.

Thus we have a bilinear map with no zero divisors

`B:I_s times (omega_R)_(-a) -> R_d`.

It follows first that `d>=0`. Equality would make a nonzero
contraction a nonzero constant. Then `kappa` has no zeros on `U`,
and reflexive extension gives `omega_R` free of rank one. This
would make `R` Gorenstein, which was excluded. Consequently

`d>=w_min`.

We also use the elementary Hopf bound

`dim_C R_d >= u+v-1`.

For completeness, a bilinear map without zero divisors has a
projective kernel disjoint from the Segre variety
`P^(u-1) times P^(v-1)` in `P^(uv-1)`. The projective dimension
inequality forces its rank to be at least `u+v-1`.

## 3. Isolatedness forces the opposite degree bound

Every Hilbert--Burch entry has degree at most

`b-s=k-d`.

If a coordinate had weight greater than `k-d`, no matrix entry could
involve that coordinate. Along its nonzero coordinate axis every
entry of `M` would vanish. Because `r>=3`, the maximal minors have
size at least two, so both the minors and all their first derivatives
vanish wherever `M=0`. That whole axis would lie in the singular
locus of `Spec R`, contradicting isolatedness. Thus

`w_max<=k-d`, or `d<=w_min`.

Combining this with Section 2 gives

`d=w_min`, equivalently `a=s-k-w_min`.

In particular, `dim R_d` is the number `m` of coordinates of minimal
weight. Symplectic duality makes this equal to the number of
coordinates of maximal weight. The Hopf bound now reads

`u+v-1<=m`.

On the maximal-weight coordinate subspace `H`, all matrix entries
vanish except possibly the `u` by `v` corner whose rows have
`d_i=s` and whose columns have `b_j=b`. Its entries are linear forms
in the maximal-weight coordinates. Indeed, an entry involving any
such coordinate must have degree exactly `w_max=b-s`.

At a matrix of rank at most `r-3`, all maximal minors and their first
derivatives vanish. Since `H` contains nonzero points, isolatedness
therefore forces

`u>=r-2`, and `v>=r-2`.

## 4. Equal weights

If all four weights equal `w`, then `k=2w` and every nonzero matrix
entry has degree at most `w`. Minimality makes every such entry
linear in the coordinates. Consequently all maximal minors have
degree `(r-1)w`, all syzygies degree `rw`, and

`u=r`, `v=r-1`, `a=(r-4)w`.

The Hopf bound gives `2r-2<=4`. Since `r>=3`, we get `r=3` and
`a=-w<0`.

This equal-weight argument does not need the separate classification
of projectively normal Legendrian curves.

## 5. Unequal weights reduce to a three-by-two matrix

If not all weights coincide, the multiplicity `m` of the minimum
(and maximum) weight is at most two. Therefore

`2r-5 <= u+v-1 <= m <=2`,

which gives `r<=3`. Hence `r=3`.

The restriction of the matrix to `H` must not vanish at any nonzero
point of `H`, for such a point would be singular. Its `u v` linear
entries must therefore define an injective map from `H`; hence

`m<=u v`.

When `m=1`, the inequalities give `u=v=1`. When `m=2`, they give
exactly `(u,v)=(1,2)` or `(2,1)`.

## 6. Unique minimum and maximum weights

Assume `m=1`. Order rows so that `d_1=s<d_2,d_3`, and columns so
that `b_1<b_2=b`. Put

`delta=b-b_1>0`, and `alpha_i=b_1-d_i`.

The two entries in row `i` have degrees `alpha_i,alpha_i+delta`.
We have

`alpha_1+delta=w_max`, and `alpha_2,alpha_3<alpha_1`.

Write `z` for the unique maximal-weight coordinate. The only matrix
entry containing it is the top-right entry, and its linear
coefficient is nonzero by isolatedness. Rescale it to `z`; terms in
the other variables do not affect the following tangent calculation.
At a nonzero point of the `z`-axis, the conormal space of the surface
is spanned by the ordinary linear parts of the lower two entries in
the first column. Smoothness there forces these linear parts to be
independent.

Write `x` for the unique minimal-weight coordinate, of weight
`w=w_min`. The symplectic form pairs the `z`-direction with the
`x`-direction. The `z`-axis lies in the surface, so the Lagrangian
condition on its tangent plane makes `dx` belong to the conormal
space. Homogeneity and uniqueness of the minimal weight imply that
one of `alpha_2,alpha_3` equals `w`; assume `alpha_2=w`.

The Hilbert--Burch shift identity gives

`b=alpha_1+alpha_2+alpha_3+2delta`.

Using `k=w+alpha_1+delta`, we conclude

`a=b-2k=alpha_2+alpha_3-alpha_1-2w
             =alpha_3-alpha_1-w<0`.

## 7. Two minimum and two maximum weights

The weights are now `(w,w,W,W)` with `w<W` and `k=w+W`.

First take `(u,v)=(1,2)`. The two syzygy degrees agree, and after
ordering the rows the entry degrees are

```
W        W
alpha_2  alpha_2
alpha_3  alpha_3
```

with `alpha_2,alpha_3<W`. The top row restricts to two independent
linear forms on `H=C^2`, since the restricted matrix must not vanish
off the origin. At a nonzero point of `H`, the two lower rows must
each have a nonzero ordinary linear part to give a conormal space
of dimension two. Since their entries have weights less than `W`,
they involve only the two weight-`w` coordinates. Their linear parts
can be nonzero only if `alpha_2=alpha_3=w`. Thus the minimal minor
degree is `s=2w`, and

`a=s-k-w=-W<0`.

Finally take `(u,v)=(2,1)`. The two minimal rows have entry degrees

```
alpha    W
alpha    W
beta     beta+delta
```

where `delta>0`, `alpha=W-delta`, and `beta<alpha`. The top two
entries of the right column restrict to independent linear forms
on `H`. At a nonzero point of `H`, the linearized minors have span
generated by the differential of the bottom-left entry together
with a linear combination of the differentials of the top two
left entries. Smoothness requires both contributions to be
nonzero. Because all these entries have weight below `W`, the first
requirement forces `beta=w`, and the second forces `alpha=w`.
This contradicts `beta<alpha`. This case cannot occur for a normal
surface smooth off the vertex.

All cases give `a(R)<0`. The Flenner--Watanabe criterion proves the
theorem.

**Corollary.** Every singular normal Lagrangian surface germ with a
positive conformal-symplectic grading as above is holomorphically
symplectomorphic to the twisted-cubic cone.

Indeed, the theorem gives rationality, and the classification in
[the rational-surface note](normal_rational_lagrangian_surfaces.md)
then applies. If the surface germ is smooth instead, holomorphic
Lagrangian Darboux coordinates identify it with a linear Lagrangian
plane. The corollary concerns the germ and its ambient symplectic
form; it does not assert that its given weighted action becomes
ordinary scalar multiplication under this equivalence.

## Application to arbitrary normal germs

The proof in this note assumes a positive grading compatible with the
symplectic form. The separate argument in
[the conformal-grading note](normal_lagrangian_conformal_grading.md)
now supplies such a grading for every isolated normal Lagrangian
surface germ which is not already a cyclic quotient singularity.
It uses exactness of the ambient Liouville form, normal surface
automorphism groups, and convergent Poincare--Dulac normalization.
The cyclic quotient case is rational directly. Consequently the
two arguments together prove rationality for arbitrary normal
Lagrangian surface germs in symplectic dimension four.

Normality, Cohen--Macaulayness, or Q-Gorensteinness alone do not imply
this conclusion. The conformal derivation supplied by the
Lagrangian embedding is essential in that further reduction.
