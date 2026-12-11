# Normalization, conductor corrections, and arbitrary spectral surfaces

September 4, 2026.

This is a bounded research note on extending the normal spectral-surface
argument. It does not prove that every arithmetic spectral cycle is
realized by a complex local system. The conclusions below separate
elementary algebraic reductions, genuine sufficient conditions, and
the remaining arithmetic input.

## 1. What the normal note actually assumes

The theorem in `normal_spectral_surfaces.tex` assumes an embedded normal
reduced spectral surface and generic spectral multiplicity one. Its
local theorem computes the point corrections for a rank-one coherent
module after choosing the square-root-compatible normalization of a
rank-one finite-field coefficient local system. The note expressly
does not replace the global construction of that module, its half-Chern
condition, or the nonabelian-Hodge hypotheses.

For an arbitrary spectral cycle there are three independent changes:

1. The reduced support can be reducible or nonnormal along curves.
2. The normalization need not map immersively into the cotangent bundle.
3. A component of generic multiplicity `m` carries a rank-`m` finite-field
   microstalk, rather than a multiplicative character.

None is removed merely by replacing the support with its normalization.

## 2. Normalization always produces Higgs bundles with the desired cycle

Let `X` be a smooth complex algebraic surface and let

\[
Y=\bigcup_aY_a\subset T^*X
\]

be a reduced pure surface, finite and dominant componentwise over `X`.
Assume its smooth locus is Lagrangian. Let

\[
\nu:N=\coprod_aN_a\longrightarrow Y,
\qquad f=\pi\nu:N\longrightarrow X
\]

be its finite normalization. The normalization is finite because the
schemes have finite type over a field. Each `N_a` is a normal surface,
hence Cohen--Macaulay. Consequently `f` is finite flat. These standard
facts can also be checked using the
[normalization theorem](https://stacks.math.columbia.edu/tag/035E)
and [miracle flatness](https://stacks.math.columbia.edu/tag/00R4).

**Proposition.** If `M_a` is a rank-one reflexive coherent sheaf on `N_a`,
then `E_a=f_*M_a` is a vector bundle. It carries a canonical Higgs field
whose generic spectral cycle is `[Y_a]`.

**Proof.** A rank-one reflexive module on a normal surface has depth two
at closed points. The two parameters of a smooth local ring of `X` are
a system of parameters at each point above it and hence are regular on
the module. Thus the finite direct image has depth two over the regular
local ring of `X`, so it is free. This is the same module-theoretic
argument underlying the fact that
[reflexive sheaves on a regular surface are locally free](https://stacks.math.columbia.edu/tag/0B3N).

The finite map to `T^*X` gives an algebra action

\[
\operatorname{Sym}_{\mathcal O_X}T_X\longrightarrow
f_*\mathcal O_N\longrightarrow\operatorname{End}(f_*M_a).
\]

Its commuting degree-one operators are precisely an integrable Higgs
field. Over the generic point they act by multiplication in the field
`C(Y_a)`, on a one-dimensional module over that field. This has the
required spectral cycle. Repeating `E_a` exactly `m_a` times realizes
the cycle `sum m_a[Y_a]` by a Higgs bundle. No nilpotent thickening of
the support is needed when only the spectral **cycle** is prescribed.

When `Y_a` is integral, this Higgs bundle has no invariant subsheaf of
intermediate positive rank: such a generic subspace would be a submodule
of a one-dimensional vector space over `C(Y_a)`. In particular it is
Higgs stable for every polarization. The missing condition is its Chern
classes, not generic stability.

This gives a useful reformulation of the target: find appropriate
reflexive modules on the normalizations whose finite pushforwards have
vanishing rational Chern classes. It does not show that such modules
exist. The readily available choice `M_a=O_(N_a)` generally has the
wrong first and second Chern classes.

### Relation with known spectral-data results

Chen--Ngo construct finite Cohen--Macaulay spectral surfaces and describe
the corresponding Higgs-stack fibers by rank-one Cohen--Macaulay sheaves
([Theorem 7.4 in the available manuscript](https://www.math.uchicago.edu/~ngo/Chen-Ngo.pdf)).
Song--Sun prove that every surface spectral datum decomposes into
generically multiplicity-free data, and deduce surjectivity for the
unrestricted Higgs stack ([Theorems 3.8 and 4.3](https://arxiv.org/pdf/2107.01679)).
Neither result says that the realizing Higgs bundle has the Hilbert
polynomial of a flat bundle. Song--Sun explicitly distinguish that
moduli problem in the questions following their introduction.

For the arithmetic argument there is a further issue: the multiplicity-free
pieces in the Song--Sun decomposition are spectral data, but have not
thereby been exhibited as spectra of new `p`-adic local systems.

## 3. The normalization need not be an embedded Lagrangian surface

Write `g:N->T^*X` for the normalized map. Its pullback of the symplectic
form is zero on the smooth locus: this holds on a dense open and extends.
But `g` need not be an immersion, even when `N` is smooth.

**Explicit local example.** In cotangent coordinates
`(x,z;xi,eta)` on `T^*C^2`, take

\[
Y=\{\xi^2=x^3,\ \eta=0\}.
\]

This is a reduced irreducible Lagrangian surface, finite of degree two
over the base, and nonnormal along the curve `x=xi=eta=0`. Its
normalization is smooth:

\[
g(t,z)=(t^2,z;t^3,0).
\]

However `dg(partial_t)=0` at `t=0`. Neither an ambient symplectic
coordinate change nor a contactification repairs this rank loss. The
conductor on the normalization is `(t^2)`.

This example refutes the proposed purely geometric implication
“normalizing a finite Lagrangian surface gives an embedded normal
Lagrangian germ.” It is not being asserted here that this particular
germ has been produced by a global projective `p`-adic representation.

There is a separate, milder issue at ordinary crossings. For instance

\[
\{\eta=0,\ \xi(\xi-x)=0\}
\]

is the union of two smooth Lagrangian graphs. Its normalization is
immersive but not injective over their intersection. At a shared
cotangent point the full microlocal category need not split into the
categories of the two branches. Thus a coefficient local system on a
branch away from the double curve need not extend over that curve just
because the branch normalization is smooth.

The derivative complex used in the normal note therefore changes its
nature: on a resolution of `N`, its failure of exactness can be supported
on curves where `dg` drops rank, in addition to exceptional curves over
isolated singularities. The old sum of intrinsic point defects does not
account for this additional support.

### Generic codimension-one nonnormality need not be planar

There is also no automatic reduction to a plane-curve singularity times
a smooth curve. In contact coordinates `(a,b,c)`, consider

\[
a=t^4,\qquad b=t^5+t^7,\qquad
c=\frac49t^9+\frac4{11}t^{11}.
\]

Then `dc-b da=0`. Introduce `s` near `1` and the holomorphic symplectic
form

\[
\Omega=d\bigl(s(dc-b\,da)\bigr)
=ds\wedge dc-b\,ds\wedge da-s\,db\wedge da.
\]

It is nondegenerate for `s!=0`. The surface parametrized by `(s,t)`
is Lagrangian. In Darboux coordinates with base `(s,a)` and momenta
`(-c,-sb)`, the projection is `(s,t)->(s,t^4)`, hence finite of
degree four. The normalization differential has rank one at `t=0`.

The curve in `(a,b,c)` has embedding dimension three, so the surface
has embedding dimension four along its entire singular curve. To
check this without a semigroup theorem, note

\[
c-\frac49ab=-\frac8{99}t^{11}.
\]

Modulo `t^12`, the only products of positive-degree generators that
can occur are `a^2=t^8`, `ab=t^9+t^11`, and `b^2=t^10`. The order-nine
and order-eleven coefficients of `c` cannot be matched simultaneously
by a multiple of `ab`. Products involving `c` have order at least
thirteen. Thus the classes of `a,b,c` are independent in the cotangent
space of the curve ring. There is no ambient equation with a nonzero
linear term along the singular curve.

This supplies a second purely geometric obstruction to a simple
normalization reduction. It is again not claimed to be an arithmetic
spectral example.

## 4. An exact conductor correction for Chern classes

For this section assume `X` projective. Let `M` be a coherent sheaf on
the reduced surface `Y`, of generic rank one on each component and
torsion-free relative to its total quotient ring. Put

\[
\overline M=(\nu^*M/\text{torsion})^{**}
\]

on `N`. There is a canonical exact sequence

\[
0\longrightarrow M\longrightarrow\nu_*\overline M
\longrightarrow Q\longrightarrow0,
\tag{4.1}
\]

where `Q` is supported on the nonnormal locus and possibly finitely
many additional points. The injection follows because it is an
isomorphism at every generic point and `M` is torsion-free. Thus

\[
\chi(Y,M)=\chi(N,\overline M)-\chi(Y,Q).
\tag{4.2}
\]

Set `E=pi_*M`, `bar E=f_*bar M`, and `q=pi_*Q`. The latter is an
ordinary finite pushforward, so `chi(q)=chi(Q)`. Define the divisor
cycle

\[
D=\operatorname{ch}_1(q).
\]

Its coefficients are the generic lengths of `q` on its one-dimensional
support. From the exact sequence and surface Riemann--Roch one obtains

\[
c_1(E)=c_1(\overline E)-D,
\tag{4.3}
\]

\[
\deg c_2(E)=\deg c_2(\overline E)
-c_1(\overline E)\cdot D+\frac12D^2
+\chi(Q)+\frac12K_X\cdot D.
\tag{4.4}
\]

**Derivation.** Additivity gives `ch(E)=ch(bar E)-ch(q)`. Since `q`
has rank zero,

\[
\chi(q)=\deg\operatorname{ch}_2(q)-\tfrac12K_XD.
\]

Substitute this and `ch_2(E)=c_1(E)^2/2-c_2(E)` to obtain (4.4).
If `c_1(E)=0`, then `c_1(bar E)=D` and it simplifies to

\[
\deg c_2(E)=\deg c_2(\overline E)
-\tfrac12D^2+\tfrac12K_XD+\chi(Q).
\tag{4.5}
\]

These formulas are exact, including zero-dimensional parts of `Q`.
They show why replacing a curve-supported conductor quotient by a sum
of lengths at singular points loses information: its Euler
characteristic includes degrees of line bundles on the conductor and
the genus of its curves, as well as point corrections.

If `E` is not locally free, its double dual is a vector bundle on the
smooth surface. The Higgs field extends uniquely to it, since its
coefficients extend across a codimension-two subset. Its spectral cycle
is unchanged and

\[
c_1(E^{**})=c_1(E),\qquad
\deg c_2(E^{**})=\deg c_2(E)-\operatorname{length}(E^{**}/E).
\]

Thus one can separate the codimension-two sheaf defect from the genuine
curve-supported conductor problem.

### The canonical sheaf also changes by the conductor

Suppose additionally that `Y` is Gorenstein. Finite duality identifies

\[
\nu_*\omega_N=\mathcal Hom_Y(\nu_*O_N,\omega_Y).
\]

As `omega_Y` is invertible, the right side is the conductor ideal
`c=Hom_Y(nu_*O_N,O_Y)` tensored with `omega_Y`. If the associated
divisor on the normal surface is `C`, this gives, as rank-one
reflexive sheaves,

\[
\omega_N\simeq\nu^*\omega_Y\otimes O_N(-C),
\qquad \nu^*\omega_Y\simeq\omega_N(C).
\tag{4.6}
\]

The identity follows directly from finite duality; its familiar curve
version is also explained from duality in the
[TIFR lectures on adjoint systems, Chapter 2](https://mathweb.tifr.res.in/sites/default/files/publications/ln/tifr62.pdf).
In the cusp cylinder, `C=2(t=0)`: the residue generator of the
dualizing sheaf pulls back to `t^{-2}dt wedge dz`. Thus a half-form
on the nonnormal surface and a half-form on the normalization differ
by half the conductor divisor. They cannot be interchanged without
recording that change.

For general non-Gorenstein `Y`, (4.1)--(4.5) remain valid, but the
line-bundle formulation of (4.6) must be replaced by the dualizing
module itself.

## 5. Two genuine sufficient conditions

### 5.1. Etale normalization

**Proposition.** If every `N_a->X` is finite etale, any Lagrangian
spectral cycle `sum m_a[Y_a]` is realized by a complex local system.

**Proof.** Etaleness identifies `f^*Omega_X^1` with `Omega_N^1`.
The pulled-back tautological covector is therefore a global holomorphic
one-form `alpha` on the smooth projective `N_a`. It is closed, either
by the Lagrangian condition or by the Kahler property. The Higgs line
`(O_(N_a),alpha)` has a harmonic metric and flat connection

\[
\nabla=d+\alpha+\overline\alpha
\]

on the trivial smooth line. Its finite-etale direct image is a flat
complex bundle on `X`. Locally over `X` this is a direct sum over the
etale sheets, so its associated Higgs field has the prescribed
tautological eigenforms. Direct sums and repetitions give the cycle.

This includes arbitrary self-intersections of the image and arbitrary
generic multiplicities. The arithmetic local system is not needed in
this case.

### 5.2. Smooth immersed normalization with a global half-form

There is a further useful conditional statement. Suppose `N` is smooth,
`f:N->X` is finite, and `g:N->T^*X` is a Lagrangian immersion (allowing
distinct points of `N` to have the same image). Suppose a line bundle
`M` exists with

\[
c_1(M)=\tfrac12(K_N-f^*K_X)\quad\text{in rational cohomology}.
\tag{5.1}
\]

Then `E=f_*M` has `ch(E)=deg(f)` and hence zero rational first and
second Chern classes. For an integral spectral component it is Higgs
stable by Section 2, so nonabelian Hodge theory gives a complex local
system. Treat components separately and take direct sums.

Here is the Chern calculation, which does not require global
injectivity of the immersion. The derivative and symplectic form give
an exact sequence

\[
0\longrightarrow T_N\longrightarrow g^*T(T^*X)
\longrightarrow T_N^*\longrightarrow0.
\]

Consequently

\[
K_N^2-2c_2(N)=f^*(K_X^2-2c_2(X)).
\tag{5.2}
\]

Put `B=f^*K_X`. Through degree four, (5.1) gives

\[
\operatorname{ch}(M)\operatorname{td}(N)
=1-\tfrac12B+\tfrac18B^2
-\tfrac1{24}\bigl(K_N^2-2c_2(N)\bigr)
=f^*\operatorname{td}(X).
\]

Grothendieck--Riemann--Roch and the projection formula give
`ch(f_*M)=deg(f)`.

The gaps in applying this criterion to arbitrary arithmetic spectra are
precisely that `g` can fail to be immersive, and that a suitable global
line `M` on the normalization has not been constructed from a
finite-field microlocal object at its double and ramification loci.

### 5.3. The exact GRR criterion when the normalized map has critical points

Continue to assume `N` smooth projective, `f:N->X` finite, and
`g:N->T^*X` Lagrangian and generically immersive. Let `L` be any
line bundle, and put

\[
a=c_1(L)-\frac12(K_N-f^*K_X),\qquad
\Delta=p_1(T_N)-f^*p_1(T_X),
\quad p_1(T_N)=K_N^2-2c_2(N).
\]

Then, with cohomology graded by real degree,

\[
\boxed{\operatorname{ch}_1(f_*L)=f_*a,\qquad
\operatorname{ch}_2(f_*L)=
f_*\left(\frac12a^2-\frac1{24}\Delta\right).}
\tag{5.3}
\]

**Check of every term.** Put `B=f^*K_X`. Multiplying the line-bundle
Chern character by the Todd class gives

\[
\operatorname{ch}(L)\operatorname{td}(N)
=1+(a-B/2)
+\left(\frac12a^2-\frac12aB+\frac18B^2
-\frac1{24}p_1(T_N)\right).
\]

Subtract `f^*td(X)` and apply `f_*`. In the identity
`ch(f_*L) td(X)=f_*(ch(L)td(N))`, the degree-four cross term
`-K_X f_*a/2` cancels `-f_*(aB)/2` by the projection formula.
This gives exactly (5.3); there is no extra canonical-class term.

Let `H^1,H^2` denote the middle and last cohomology of

\[
T_N\xrightarrow{dg}g^*T(T^*X)
\xrightarrow{(dg)^t\Omega}\Omega_N^1.
\]

The first map has zero kernel as a sheaf map: it is generically
injective and its source is torsion-free. Therefore in `K_0(N)`

\[
[T_N]+[T_N^*]-[g^*T(T^*X)]=[H^2]-[H^1].
\tag{5.4}
\]

Both the rank and first Chern character on the left vanish, while its
second Chern character is `Delta`. Hence

\[
\operatorname{ch}_1(H^2-H^1)=0,\qquad
\Delta=\operatorname{ch}_2(H^2-H^1),\qquad
\int_N\Delta=\chi(H^2)-\chi(H^1).
\tag{5.5}
\]

The last equality is global surface Riemann--Roch and includes
curve-supported cohomology sheaves. In particular, if `a=0`, then

\[
\deg c_2(f_*L)=\frac1{24}\bigl(\chi(H^2)-\chi(H^1)\bigr).
\tag{5.6}
\]

If `g` is immersive, both cohomology sheaves vanish and Section 5.2 is
recovered. For a critical map this is an additional condition, even
when the normalization is smooth and a global half-Chern line exists.

#### An isolated open Whitney umbrella

Take local source coordinates `(s,t)`, target coordinates `(x,y,z,w)`,
and

\[
g(s,t)=(s^2,t,st,\tfrac23s^3),\qquad
\Omega=dx\wedge dz+dy\wedge dw.
\]

This is Lagrangian and its derivative loses rank only at the origin.
Write `R=C{s,t}`. Its derivative columns are

\[
g_s=(2s,0,t,2s^2),\qquad g_t=(0,1,s,0).
\]

Up to a simultaneous harmless sign convention, the second map sends
`(a,b,c,d)` to

\[
(2s c-t a-2s^2b,\ d-sa).
\]

Its cokernel is `R/(s,t)`: eliminate the second coordinate, and the
first image ideal is `(s,t)`. For its kernel, write `c'=c-sb`.
The equation `2s c'=ta` in the regular local ring has exactly the
solutions `a=2s h`, `c'=th`. The full vector is then
`h g_s+b g_t`. Thus

\[
H^1=0,\qquad H^2=\mathbf C_0.
\]

This critical point contributes `+1` to the last term of (5.5), hence
`+1/24` to (5.6). This is a local derivative-complex calculation, not
an asserted global arithmetic example.

#### A smooth curve of ordinary cusp points

For the ordinary cusp model

\[
g(t,z)=(t^2,z;t^3,0),\qquad D=(t=0),
\]

the saturated derivative image is generated by

\[
e=(1,0,\tfrac32t,0),\qquad h=(0,1,0,0),
\]

and the actual image is generated by `2t e,h`. Locally both `H^1`
and `H^2` are `O_D`. Their global line bundles must not be inferred
from this local trivialization. If the critical locus is a smooth
curve `D` with this uniform ordinary-cusp type, and `N_D=O_D(D)` is
its normal bundle in `N`, the intrinsic identifications are

\[
H^1\simeq i_*N_D^{\otimes2},\qquad
H^2\simeq i_*N_D^{-1}.
\tag{5.7}
\]

Indeed, the kernel of `dg|_D` is a line transverse to `T_D`, hence is
canonically `N_D`. The cokernel of the dual derivative is its dual,
giving `H^2`. The first nonzero normal derivative of `g` has order
two; its quadratic term identifies `N_D^2` with the quotient of the
saturated tangent image by `dg(T_D)`, giving `H^1`. Equivalently,
under `t'=u t`, the class of `dg(partial_t)/t` changes by `u^{-2}`
modulo the tangent image, the square of the normal-frame transition.

Consequently

\[
\chi(H^2)-\chi(H^1)=-3\deg N_D=-3D^2.
\tag{5.8}
\]

This gives a correction `-D^2/8` to (5.6). The formula assumes an
everywhere ordinary cusp along smooth `D`; special points on the
critical curve can add zero-dimensional corrections to (5.7).
In particular the curve's normal bundle, not only its generic
transverse cusp type, enters the answer. For a product family with
`D^2=0`, this contribution vanishes.

## 6. What covers and alterations can and cannot do

**Finite etale base changes do not repair the local geometry.** In
complex analytic coordinates such a base change is a local
biholomorphism. A cusp cylinder, or any other nonnormal spectral germ,
has exactly the same local analytic type after that base change.

**Birational changes do not remove a generic divisorial obstruction.**
A proper birational map between smooth surfaces is an isomorphism near
the generic point of every divisor on the target. A nonnormal
codimension-one spectral germ over such a divisor persists there.

**Generically finite ramified alterations split all eigenforms, but do
not solve descent.** Take a finite normal Galois cover of `X` whose
function field splits the generic spectral fields, and then an
equivariant resolution `Z`. Every generic spectral embedding gives a
morphism from the normal cover to the relevant normalization `N_a`.
Pulling its tautological covector to `Z` and applying the differential
of `Z->X` gives a global holomorphic closed one-form `alpha_j` on `Z`.
Thus the pulled-back spectral cycle is a sum of graphs of global
one-forms, and is realized on `Z` by the sum of the Higgs lines
`(O_Z,alpha_j)`.

The problem is descent through ramification. The natural Galois action
permutes these summands. Stabilizers of branch points need not act
trivially on their fibers, whereas a local system descending to the
ordinary manifold `X` must have trivial such stabilizer action.
Already for `t^e=x`, the pushforward of a constant line on the
punctured cover has an `e`-cycle as local monodromy around `x=0`.
For `e>1` it cannot extend as an ordinary local system across that
point. Tensoring by a rank-one character on the cover merely changes
the scalar in this cyclic matrix; it does not make all its eigenvalues
equal to one.

Thus “split after alteration, then push forward flat lines” proves only
a ramified/orbifold statement. The half-form and conductor modifications
are exactly the kinds of coherent changes not present in that naive
pushforward construction.

## 7. Multiplicity and the missing arithmetic theorem

The finite-field construction for a generic multiplicity-`m` block gives
a representation into `GL_m(k)`. Applying a character `k^*->C^*` to
matrix entries is meaningless, and finite-field representations of
fixed small dimension need not lift to complex representations of that
same dimension. The existing rank-one argument therefore cannot be
repeated verbatim.

At a normal cubic germ the known relation `1+T+T^2=0` has a useful
rank-`m` consequence: for `p>3`, its local monodromy has no eigenvalue
one and is semisimple of order dividing three. Locally, this cyclic
representation can be lifted eigenvalue by eigenvalue. That observation
does not construct a rank-`m` complex local system on an arbitrary
punctured normalization, nor control its conductor gluing globally.

For a practical generalization one needs an arithmetic theorem supplying
coherent spectral modules, with control along divisors, that satisfies
either of the following equivalent numerical targets:

* directly, `c_1(E)=0` and `chi(Y,M)=r chi(O_X)`;
* after normalization, the Chern and conductor identities
  (4.3)--(4.5), including the full Euler characteristic of `Q`.

The existence of a full singular finite-field microsheaf is richer than
the normalization line, but no functor performing this conversion with
the required numerical control has been established here.

## 8. Conclusion of this reduction

Normalization and Cohen--Macaulayfication solve the **existence of a
Higgs bundle with the given cycle**. They do not solve the flat Chern
class condition. The normal embedded result extends immediately to the
smooth immersed situation only after a global half-Chern line has been
supplied; ramified normalizations introduce a genuinely new divisor
calculation. The exact coherent correction is (4.4), not a sum of the
old point invariants. The etale-normalization proposition is an
unconditional positive case, and the alteration construction identifies
ramification descent as the next obstruction rather than removing it.
