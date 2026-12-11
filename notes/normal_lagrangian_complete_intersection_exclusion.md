# Normal isolated Lagrangian complete intersections are smooth

## Statement and historical scope

**Proposition.** Let `(Y,0)` be a normal complex surface germ embedded as
a Lagrangian subvariety of a smooth holomorphic symplectic fourfold.
If `Y` is a complete intersection, then `Y` is smooth.

Consequently, a singular normal Lagrangian surface germ in a
holomorphic symplectic fourfold has embedding dimension four and is
not Gorenstein.

The argument below is a local argument for the ambient Liouville
one-form. It does not invoke the general Lipman--Zariski conjecture.
Its relation to the historical literature deserves care: Sevenheck
and van Straten, *Rigid and Complete Intersection Lagrangian
Singularities*, Manuscripta Math. **114** (2004), 197--209,
[DOI 10.1007/s00229-004-0456-y](https://doi.org/10.1007/s00229-004-0456-y),
prove the relevant torsion-freeness and tangent-module statements in
Theorem 17, but their final paragraph explicitly leaves the
nonquasihomogeneous isolated Gorenstein surface case open through its
connection with Lipman--Zariski. Thus the proposition here should not
be attributed to that paper. The proof is included in full so that
the extra exactness step can be checked. A primary copy of their
27 November 2003 manuscript is available
[here](https://www-user.tu-chemnitz.de/~sevc/Rigid.pdf), with Theorem 17
on printed page 10 and the historical discussion on printed page 11.

## 1. A primitive of the ambient Liouville form

Use Darboux coordinates on the ambient germ and write its constant
symplectic form as `omega`. Set

\[
E=\frac12\sum_{i=1}^4 z_i\partial_{z_i},\qquad
\lambda=\iota_E\omega,\qquad d\lambda=\omega.
\]

**Lemma.** There is a holomorphic function `F_Y` on `(Y,0)` such that
`F_Y(0)=0` and `dF_Y=lambda` on `Y_reg`.

**Proof.** If `Y` is smooth, this is the holomorphic Poincare lemma.
Otherwise normality lets us shrink until its unique singular point
is `0`. Take a good
resolution `mu:Z -> Y`, and put `g=i mu`, where `i` is the ambient
embedding. Its exceptional fiber `D` is a connected SNC divisor.
The form `beta=g^*lambda` is holomorphic. Since `Y` is Lagrangian,
`d beta=g^*omega` vanishes off `D`, hence vanishes everywhere. The
restriction of `beta` to each component of `D` is zero, because `g`
is constant on that component.

A sufficiently small regular plumbing neighborhood `N` of `D`
deformation retracts onto `D`. Every one-cycle in `D` can be
represented by piecewise smooth paths in its components, including
cycles that pass through several components. All integrals of `beta`
on those paths vanish. Therefore all periods of `beta` in `N` vanish.
Path integration gives a single-valued holomorphic primitive `F_N`.
It is constant on the connected exceptional fiber.

Properness allows us to shrink the target neighborhood `B` so that
`mu^{-1}(B)` lies in `N`. Normality gives `mu_*O_Z=O_Y`, and hence
`F_N` descends to a holomorphic function on `B`. Subtract its value
at `0`. This proves the lemma. No vanishing of the first cohomology
of the link is required.

## 2. Torsion-freeness for an isolated complete intersection

Let `A=O_{Y,0}` and let `I=(f_1,f_2)` be a regular-sequence ideal
defining `Y` in the ambient regular local ring `S=O_{C^4,0}`. The
conormal sequence is

\[
0\longrightarrow A^2
 \xrightarrow{(df_1,df_2)} A^4
 \longrightarrow \Omega_A^1\longrightarrow0.
\]

The first map is injective: its kernel is zero at the generic point,
and a submodule of the free module `A^2` cannot be torsion over the
domain `A`. Since `A` is Cohen--Macaulay of dimension two, the depth
lemma gives

\[
\operatorname{depth}_A\Omega_A^1\ge1.
\]

The torsion of `Omega_A^1` is supported at the isolated singular
point, where the module is the only place it can fail to be locally
free. Such torsion has finite length. Depth at least one rules out
a nonzero finite-length submodule. Thus `Omega_A^1` is torsion-free.

In particular, the equality in Section 1 holds in the actual module
`Omega_A^1`, not just after restriction to the smooth locus:

\[
dF_Y=\lambda\quad\text{in }\Omega_A^1.
\]

## 3. A conformally symplectic vector field vanishing on the germ

Choose an ambient lift `F` of `F_Y`. The conormal equality gives
elements `a_1,a_2` of `A` satisfying

\[
dF-\lambda=a_1df_1+a_2df_2
       \quad\text{in }\Omega_S^1\otimes_S A.
\]

Lift the `a_i` to `S` and replace `F` by

\[
F'=F-a_1f_1-a_2f_2.
\]

Then `dF'-lambda` is zero in `Omega_S^1 tensor A`: all its ambient
coefficients belong to `I`. Define the Hamiltonian vector field by
`i_{X_{F'}}omega=dF'` and put

\[
V=E-X_{F'}.
\]

The coefficients of `V` belong to `I`. Thus `V` vanishes along `Y`
as an ambient vector field, a stronger statement than tangency.
It satisfies

\[
\mathcal L_V\omega=d(\lambda-dF')=\omega.
\]

Let `L=dV_0`. Since `V` vanishes along `Y`, every linear part of
its coefficients annihilates the Zariski tangent space, so
`T_0Y subset ker L`. Evaluating the displayed Lie-derivative
identity at `0` yields

\[
\omega(v,w)=\omega(Lv,w)+\omega(v,Lw).
\]

It follows that `ker L` is isotropic. Its dimension is at most two,
and therefore

\[
2=\dim Y\le\dim T_0Y\le\dim\ker L\le2.
\]

The embedding dimension equals the dimension, so the local ring is
regular and `Y` is smooth. This proves the proposition.

## 4. Consequences and the remaining algebraic question

If the embedding dimension of a normal surface germ is at most
three, its minimal embedding is a hypersurface or a smooth surface.
Its given embedding in dimension four is therefore also a complete
intersection. The proposition excludes the singular case. Hence a
singular normal Lagrangian surface in a symplectic fourfold has
embedding dimension four.

A normal surface local ring is Cohen--Macaulay. A height-two
Gorenstein ideal in a regular local ring is a complete intersection,
by the Hilbert--Burch structure theorem. Thus the singular germ is
not Gorenstein.

For a non-complete-intersection normal surface, the primitive still
exists, but `lambda-dF_Y` can be a nonzero torsion element of
`Omega_A^1`. The proof above does not control that torsion or the
ordinary tangent-cone scheme. In particular, it does not establish
that every normal Lagrangian surface has a reduced tangent cone,
nor that every such singular germ is a twisted-cubic cone.
