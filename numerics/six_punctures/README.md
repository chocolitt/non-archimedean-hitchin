# A compact genus-two Hitchin-image experiment

The compact curve is

\[
X:\quad y^2=D(z)=z(z^2-3)(z^2-1/3).
\]

Its hyperelliptic branch points are
`-sqrt(3), -1/sqrt(3), 0, 1/sqrt(3), sqrt(3), infinity`.
The **full** Hitchin base is three-dimensional over the complex numbers:

\[
H^0(X,K_X^2)=
\left\{(az^2+bz+c)\frac{dz^2}{y^2}:a,b,c\in\mathbf C\right\}.
\]

This program constructs a family of actual `SL_2(Q_p)` representations on this
compact curve, and computes their holomorphic Hopf differentials. It explores
a real coefficient slice with three independently varying integral parameters,
not the full complex image. Unlike the four-punctured example, changing their
ratios moves the zeros and changes the projective differential.

## Run

Python's standard library is sufficient:

```sh
python3 numerics/six_punctures/tripod.py
python3 numerics/six_punctures/tripod.py --depths 5 4 3
python3 -m unittest discover -s numerics/six_punctures -v
python3 numerics/six_punctures/demo.py
python3 numerics/six_punctures/abelian.py --character 1 1 0 0
```

The demo generates sample coefficients, zero locations, a CSV of image points,
and an SVG. If Pillow is installed it also generates a PNG. Exact matrix
arithmetic is reused from `../four_punctures/hopf.py`.

To graph the saved points directly in the Hitchin-base coordinates, install
NumPy and Matplotlib and run:

```sh
python3 numerics/six_punctures/plot_base.py
```

This writes `results/hitchin_base_points.{png,pdf,svg}`, showing the real
coefficient triples and their projective coordinates `(b/a,c/a)`. Orange stars
mark the five tabulated examples. It merges the scan with those examples by
tree-depth triple, giving 65 actual points and 61 distinct projective directions.
The separate `hitchin_base_complex_point` figure displays the real and imaginary
coefficients of the diagonal example. These graphs show the computed sample,
without interpolating a purported full Hitchin image.

## Actual representations, not just candidate integral periods

Give three positive integer depths `d0,d1,d2`. Let

\[
W=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
H=\begin{pmatrix}1&0\\1&1\end{pmatrix},
\]
\[
G_0=\operatorname{diag}(p^{d_0},1),\quad
G_1=\operatorname{diag}(1,p^{d_1}),\quad
G_2=H\operatorname{diag}(1,p^{d_2}).
\]

Set `R_i=G_i W G_i^-1`. The six sphere peripheral matrices, in the order of the
six branch points above, are

\[
(R_0,R_0^{-1},R_1,R_1^{-1},R_2,R_2^{-1}).
\]

Their product is exactly `I`, and `R_i^2=-I`. Projectively they are involutions.
Their fixed points in the tree lie at the three ends of a tripod with branch
lengths `d0,d1,d2`, starting in link directions `0,infinity,1`. The code verifies
the exact cross-product lengths `2(d_i+d_j)` for every pair of peripheral
elements from different inverse pairs. Each half-turn moves the incident tripod
direction at its leaf. The associated graph-of-groups development embeds in the
Bruhat--Tits tree; its even-word subgroup is a free Schottky group of rank two.

To get an actual `SL_2(Q_p)` representation on **compact** `X`, not merely its
punctured cover, use the following explicit lift. Label the six sphere meridians
`0,0,1,1,2,2`. Compact-cover loops are even words, with every meridian square
killed. In the free product of the three projective involutions, its even
subgroup is free on `s0*s1` and `s0*s2`. Lift these free generators to

\[
A=R_0R_1,\qquad B=R_0R_2\quad\text{in }SL_2(\mathbf Q_p).
\]

With `U0=I,U1=A,U2=B`, an even label word is sent to

\[
(i_1,\ldots,i_{2k})\longmapsto
\prod_{j=1}^{k}U_{i_{2j-1}}^{-1}U_{i_{2j}}.
\]

This respects cancellation, kills every branch-meridian square and the sphere
relation `001122`, and defines the compact representation. It has the same tree
action as restriction of the sphere representation: possible central signs
act trivially. `compact_word_holonomy` implements this marking explicitly.
The output includes the matrices `A,B`; they are free-quotient generators, not
an unspecified standard symplectic basis of the genus-two group.

## Why the differential is obtained by this calculation

Downstairs, seek a real differential in the chamber

\[
q=-s^2\frac{(z-u)^2+v^2}{D(z)}\,dz^2,
\qquad s,v>0.
\]

Its zeros are `u+iv,u-iv`. The three paired real arcs are vertical critical
arcs. In the chamber tested by the program, the two zeros are joined by three
vertical saddle connections, making a theta graph. The complement of these
four critical components consists of three cylinders, one for each puncture
pair. Collapse the theta graph to the central tripod vertex and each paired arc
to its corresponding leaf. Map the cylinders across the three branches with
their specified widths, and extend equivariantly. The three different central
directions, and the direction-moving half-turns at the leaves, ensure local
harmonicity. Thus these are sufficient geometric data for the actual tree
representation, not a realization conjecture based only on periods.

Writing `zeta=u+iv`, the three cylinder widths are the real parts, with signs
`+,-,+`, of the integrals of `sqrt(q)` from `zeta` to the first point of each
paired arc. A damped Newton solve adjusts `log(s),u,log(v)` to make the widths
equal `d0,d1,d2`. The substitution

\[
z=\zeta+(p_j-\zeta)\sin^2\theta
\]

cancels the endpoint square roots analytically. Composite Simpson quadrature
then integrates a smooth function. The code doubles the quadrature resolution
and independently integrates all three saddle trajectories by RK4, checking
that they connect the zeros. These are numerical checks, not interval proofs;
failure to converge or to verify the theta graph produces an error, not an
asserted image point. There is no claim of a global convergence bound or that
this solver works outside this chamber.

Pull back to `X`:

\[
q_X=-s^2[(z-u)^2+v^2]\frac{dz^2}{y^2}.
\]

Every downstairs simple pole becomes regular at the corresponding hyperelliptic
branch point. Each interior zero has two inverse images, so `q_X` has **four
simple zeros**. The equivariant map fills in upstairs and is harmonic on the
compact curve. There are no infinite-energy asymptotic choices.

## Spectral geometry and the period experiment

Write `P(z)=az^2+bz+c`. The compact spectral curve can be written

\[
S:\quad y^2=D(z),\quad w^2=P(z),\qquad
\lambda=\frac{w\,dz}{y}.
\]

Generically it is smooth of genus **five**: `S->X` branches at the four simple
zeros. Its Prym has dimension three, matching the Hitchin base. The genus-three
quotient

\[
Y^2=P(z)D(z),\qquad \lambda=\frac{P(z)\,dz}{Y}
\]

reduces period calculations to a hyperelliptic model. This is a useful setting
for testing integral real periods against actual representation images, while
tracking moving branch points and degeneration of the spectral curve.

## Two computed image points at p=2

For depths `(1,1,1)`, symmetry gives projected zeros `+i,-i` and

\[
q_X\simeq-0.8727036852260126(z^2+1)\frac{dz^2}{y^2}.
\]

For `(5,4,3)`, the program gives

\[
q_X\simeq(-11.85288988514344z^2+7.360019994335502z
-16.410547127534056)\frac{dz^2}{y^2},
\]

with projected zeros `0.31047365096847 +/- 1.13495584239067 i`.
These differentials are not scalar multiples. Common scaling of all three
depths multiplies `q` by the square of that factor; changing their ratios moves
the zeros. The demo varies those ratios and records the successfully checked
points. It samples this explicit family inside the Hitchin image, without
claiming to characterize the entire image.

## Complex coefficients from diagonal representations

There is also an unconditional family on the square locus. For every integral
class `n in H^1(X,Z)`, take the actual representation

\[
\rho_n(\gamma)=\operatorname{diag}(p^{n(\gamma)},p^{-n(\gamma)}).
\]

There is a unique holomorphic one-form `omega_n` with real periods `2n`.
The apartment-valued harmonic map is `Re integral omega_n`, so its quadratic
differential is `omega_n^2` in the same normalization as the tripod examples.
The program `abelian.py` computes the periods of `dz/y,z dz/y` on the four
cycles lifting consecutive finite branch intervals, and solves the resulting
four-by-four real linear system. Each interval is traversed on one sheet and
returned on the other. Orient the cycles so the `dz/y` periods are positive
real or positive imaginary, respectively. These cycles form an integral
homology basis: the alternating intersection matrix of their four-vertex
chain has determinant one.

For character `(1,1,0,0)`, the result is

\[
\omega\simeq[(0.142092095640372-0.388202824643433i)
+(-0.530294920283806+0.388202824643433i)z]\frac{dz}{y},
\]

and hence

\[
(a,b,c)\simeq(
0.130511269417668-0.411723971896475i,\quad
0.150701433061140+0.522045077670670i,\quad
-0.130511269417668-0.110321105774195i).
\]

The refined real periods are `(2,2,0,0)` to `1.4e-15` in double precision.
The exact differential is a square, so `b^2=4ac`; it has two double zeros,
whereas the tripod examples have four simple zeros. The representation and
period specification define an exact image point; the displayed coordinates
are numerical approximations. See `results/complex_square.json` for the full
period data and `results/representative_points.json` for small nonabelian
examples. These constructions work for every prime with unit tree-edge
normalization. They do not yet supply a complex-coefficient example with
four simple zeros.

## Why the grid looks almost regular

The smooth Hitchin base has local real affine coordinates obtained from real
periods of the tautological differential on the spectral curve. Integer tree
widths impose integral transverse-period data. In coefficient coordinates the
inverse period map is nonlinear, so the depth lattice becomes a smooth grid.
The derivative of a period in direction `delta q` is the integral of
`delta q/(2 sqrt(q))`. This is the real affine structure underlying special
Kähler geometry; it differs from the linear structure of the coefficient space.
See Hitchin, [Integrable systems and Special Kähler metrics](https://ems.press/content/serial-article-files/37021),
and the period-variation formula in Dumas, [Section 5.4](https://arxiv.org/html/1203.0273v2#S5.SS4).

There is an additional simplification for this particular curve. The maps

\[
z\longmapsto\frac{z+\sqrt3}{1-\sqrt3 z},\qquad z\longmapsto1/z
\]

lift to automorphisms of `X` and act by cyclic permutation and reflection on
the three cylinder widths. Put

\[
m=(d_0+d_1+d_2)/3,\quad
w=d_0+\zeta d_1+\zeta^2d_2,\quad \zeta=e^{2\pi i/3},
\qquad T=-(a+c),\quad B=b+i(a-c).
\]

For the cyclic permutation `(d0,d1,d2)->(d1,d2,d0)`, both `w` and `B` multiply
by `zeta^2`, while `m,T` stay fixed. Reflection conjugates `w,B`. Smoothness,
these symmetries, and degree-two homogeneity therefore force the local expansion

\[
T=\alpha m^2+\beta|w|^2+O(|w|^3/m),\qquad
B=\gamma mw+\delta\overline w^2+O(|w|^3/m).
\]

The local Taylor coefficients computed at equal widths are approximately

\[
(\alpha,\beta,\gamma,\delta)=
(1.74540737045,\ 0.11196793502,\ 1.25037485271,\ -0.08861754782).
\]

Using this local Taylor model on the whole 61-point scan gives relative RMS
coefficient error `0.00076634` (about `0.077%`). Fitting its four coefficients to
the scan gives relative RMS error `0.00046766` (about `0.047%`). Thus the observed
grid is very close to a quadratic image of the integer depth grid. The quadratic
image itself need not be an additive lattice. Symmetry explains the restricted
form of this approximation; the small remainder on this sample is numerical,
with no claimed global or interval bound. Run `perturbation_analysis.py`
(requires NumPy) to reproduce the coefficients, symmetry checks, and errors in
`results/perturbation_analysis.json`.
