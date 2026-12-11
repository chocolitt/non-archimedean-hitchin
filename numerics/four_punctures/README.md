# Harmonic differentials on a four-punctured sphere

This prototype computes concrete examples of the harmonic-map differential for
rational matrices in `SL_2(Q_p)`, on `X = P^1 - {0,1,t,infinity}`. It uses an
exact certificate from the tree action and numerical elliptic periods. It does
not assume that integral spectral periods suffice to realize the input
representation, and it does not yet implement a general tree-valued PDE solver.

The command-line solver uses only the Python standard library. No packages or
network connection are required. `demo.py` additionally uses Pillow if available
to save a PNG; its SVG and numerical output require no packages.

## Run

From the repository root:

```sh
python3 numerics/four_punctures/hopf.py
python3 numerics/four_punctures/hopf.py --t 2+0.6j --width 2
python3 numerics/four_punctures/hopf.py --mode diagonal-log
python3 -m unittest discover -s numerics/four_punctures -v
python3 numerics/four_punctures/demo.py
```

`--input path.json` accepts `p`, `t`, and `matrices`. Supply matrices in the order
`M0, M1, Mt, Minfinity`, with determinant exactly one and ordered product exactly
`I`. Entries should be integers or rational strings such as `"1/2"`. Ready-to-run
input files are in `results/nonabelian_input.json`, `results/searched_input.json`,
and `results/diagonal_log_input.json`. `t` can be a complex string or an object
`{"real":2,"imag":0.6}`. The current period marking is defined on
`C - (-infinity,1]`, by continuation from real `t>1`.

For example, save this as an input file:

```json
{
  "p": 2,
  "t": 2,
  "matrices": [
    [[0,-1],[1,-1]],
    [[-1,1],[-1,0]],
    [[0,-2],["1/2",-1]],
    [[-1,2],["-1/2",0]]
  ]
}
```

The matrices are exact rational numbers embedded in `Q_p`, not truncated p-adic
expansions. Extending this to arbitrary finite-precision p-adic inputs would
require tracking uncertainty when a trace is known only modulo `p^N`.

## Normalization and punctures

Building edges have length one. The Hopf convention is

\[
q=4(\partial u)^2,
\qquad u=\operatorname{Re}\int\sqrt q
\]

on an apartment chart. Thus

\[
\ell(M)=\max(0,-2v_p(\operatorname{tr}M)).
\]

If every peripheral monodromy is elliptic in the tree, use the finite-energy
harmonic map. Its differential is integrable and has at most simple poles:

\[
q=C\frac{dz^2}{z(z-1)(z-t)}.
\]

If a peripheral is hyperbolic, finite energy is impossible. One must specify
infinite-energy end asymptotics. The local model in a coordinate `w` is

\[
u=a\log|w|+\frac{L}{2\pi}\arg w,
\qquad
\sqrt q=\left(a-\frac{iL}{2\pi}\right)\frac{dw}{w},
\]

where `L` is a signed apartment translation. Monodromy fixes `L`, but does not
fix the radial parameter `a`. With zero radial drift the double-pole coefficient
is `-ell(M)^2/(4*pi^2)`. The distinction is material: a noncompact local system
alone does not specify all possible infinite-energy harmonic maps.

The broader theory of prescribed double-pole residues and infinite-energy maps
is discussed by [Gupta--Wolf](https://arxiv.org/abs/1607.06931). Their foliation
convention is horizontal; this implementation uses the vertical convention.

## Exact tree certificate in the finite-energy mode

Write the current peripheral tuple as `(A,B,C,D)`. The solver looks for

\[
\ell(AB)=\ell(CD)=0,
\qquad
\ell(AC)=\ell(AD)=\ell(BC)=\ell(BD)=2d>0.
\]

For elliptic tree isometries `g,h`, a positive product length is twice the distance
between their fixed subtrees. A zero product length means the fixed subtrees
intersect. Consequently the displayed conditions say that `Fix(A),Fix(B)` lie
on one side of a common gap, `Fix(C),Fix(D)` lie on the other, and the gap has
length `d`. Each peripheral moves the incident gap direction at its endpoint.

Cut the sphere along arcs joining `0` to `1` and `t` to `infinity`. Their complement
is a cylinder. Collapse the arcs to the gap endpoints, and map the cylinder
across the gap with transverse width `d`. Extend equivariantly to all lifts.
The direction-moving condition ensures that this is locally harmonic across
the cut arcs: adjacent sides map to distinct tree directions. At punctures
the resulting simple-pole model has finite energy. This constructs the desired
equivariant harmonic map and identifies its differential. This is a sufficient
certificate for the actual representation, not just a test on candidate periods.

The search uses Hurwitz moves `(A,B)->(B,B^-1 A B)` on the first three
peripherals, including inverses. It keeps track of the resulting curve on the
elliptic double cover. A seven-trace integrality check first detects a globally
bounded representation and returns `q=0`. Exhausting the configurable search
budget returns `search_exhausted`, never a claim of nonexistence. This prototype
does not provide a uniform search bound.

## Numerical step and marking

On `E_t: y^2=z(z-1)(z-t)`, put `eta=dz/y`. With `t>1` real, choose

\[
\Omega_A=2\int_0^1\eta=\frac4{\sqrt t}K(1/t),
\qquad
\Omega_B=\frac{4i}{\sqrt t}K(1-1/t).
\]

Here `K(m)` uses the **parameter**, not the modulus. At real `t>1`, `Omega_A`
is positive real and `Omega_B` is positive imaginary. The cycle `A` covers the
curve separating `{0,1}` from `{t,infinity}`. The Hurwitz moves on peripherals
`(0,1)` and `(1,t)` act on cycle columns by, respectively,

\[
S_1=\begin{pmatrix}1&-1\\0&1\end{pmatrix},
\qquad S_2=\begin{pmatrix}1&0\\1&1\end{pmatrix}.
\]

These formulas specify the peripheral/period marking convention; changing a
geometric basis without changing these matrices changes the reported slope.

If the certified separating curve lifts to `r*A+s*B`, solve the two real linear
equations

\[
\operatorname{Re}(c\Omega_A)=-2ds,
\qquad \operatorname{Re}(c\Omega_B)=2dr,
\qquad C=c^2.
\]

The core has zero real period; a primitive transverse elliptic cycle has real
period `2d`, since it crosses the base cylinder twice. Complex AGM computes the
periods; an independent Simpson quadrature is reported as a numerical check.
The calculation uses floating-point complex arithmetic, not certified interval
bounds. The certificate from matrix valuations is exact.

## Default nonabelian result

Take `p=2`, `t=2`, and

\[
R=\begin{pmatrix}0&-1\\1&-1\end{pmatrix},
\quad G=\begin{pmatrix}2&0\\0&1\end{pmatrix},
\quad S=GRG^{-1},
\quad (M_0,M_1,M_t,M_\infty)=(R,R^{-1},S,S^{-1}).
\]

All four peripherals have order three; the representation is nonabelian and
unbounded. The fixed vertices of `R` and `S` are adjacent, the certificate gives
`d=1`, and

\[
q\simeq-0.1454506142043355\frac{dz^2}{z(z-1)(z-2)}.
\]

The coefficient is `-1/(2*K(1/2)^2)`. Replacing `G` by `diag(2^d,1)` multiplies
`q` by `d^2`. Changing the complex cross-ratio changes the elliptic periods.

## Diagonal logarithmic mode

For `M_j=diag(p^n_j,p^-n_j)` and `sum(n_j)=0`, the implementation returns

\[
q=\left[\sum_{j\in\{0,1,t\}}
\frac{a_j-i n_j/\pi}{z-j}\right]^2dz^2.
\]

The three optional `radial_residues` in the input JSON are `a_0,a_1,a_t`; the
residue at infinity is minus their sum. Their default is zero. The map is the
real part of the corresponding logarithmic primitive, so its signed monodromy
translations are exactly `2n_j`.

For general nondiagonal representations with hyperbolic peripherals, the program
reports the translation lengths and requests end data; it does not output a
purported accessory parameter. A future general solver would discretize the
renormalized equivariant energy on a puncture-truncated, cut domain and recover
the remaining complex accessory parameter from the Hopf tensor. Relevant
numerical groundwork is [Hesse--Rumpf--Sturm, Discretization and Convergence for
harmonic maps into trees](https://www.iam.uni-bonn.de/fileadmin/WT/Inhalt/people/Karl-Theodor_Sturm/papers/paper40.pdf).
