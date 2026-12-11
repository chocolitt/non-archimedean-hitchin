# Positive gradings can be made conformally symplectic

September 4, 2026. This is a new argument, independent of the
positive-spectrum vector-field construction in
`normal_lagrangian_conformal_grading.md`.

## Statement

Let `(Y,0)` be a normal surface germ minimally embedded in
`(C^4,0)`, and suppose its smooth locus is Lagrangian for a holomorphic
symplectic form `Omega`. Suppose the abstract germ admits a holomorphic
`C*` action whose weights on `m_Y/m_Y^2` are strictly positive.

**Theorem.** There is a positive holomorphic `C*` action on the ambient
germ preserving `Y` and satisfying

\[
\sigma_t^*\Omega=t^k\Omega
\]

for a positive integer `k`. After equivariant holomorphic Darboux
coordinates, `Y` is defined by weighted homogeneous polynomials and
the ambient symplectic form is constant and homogeneous.

Thus an abstract positive grading suffices for the theorem in
`weighted_normal_lagrangian_rationality.md`. In particular, using
that theorem and `normal_rational_lagrangian_surfaces.md`, a singular
normal Lagrangian surface germ with an abstract positive grading is
holomorphically symplectomorphic, for its original symplectic form, to
the twisted-cubic cone.

The theorem does not construct a positive grading on an arbitrary
normal Lagrangian germ. It removes the additional requirement that
an already existing positive grading respect the ambient symplectic
form.

## 1. Two function germs of differential rank one

**Lemma.** Let `R=O_(Y,0)` be a normal surface local analytic ring,
and let `f,g in m_R`. If `df wedge dg=0` on `Y_reg`, then their
classes in `m_R/m_R^2` span a vector space of dimension at most one.

**Proof.** The assertion is immediate if both functions are constant.
After interchanging them if necessary, assume `f` is nonconstant.
Choose a function `h in m_R` which is nonzero on every component of
the divisor of `f`. Then `(f,h)` is a system of parameters, and the
analytic map

\[
(f,h):(Y,0)\longrightarrow(\mathbf C^2,0)
\]

is finite. Normality in dimension two gives Cohen--Macaulayness, so
`R` is finite free over `A=C{f,h}`. Write the characteristic polynomial
of multiplication by `g` on this free module as

\[
P(T)=T^n+A_1(f,h)T^{n-1}+\cdots+A_n(f,h).
\tag{1}
\]

On a sufficiently small unramified open set of the finite map, the
values of `g` on its sheets are holomorphic functions `g_i(f,h)`.
The equality `df wedge dg_i=0` says `partial g_i/partial h=0`.
The coefficients in (1) are their elementary symmetric functions;
hence `partial A_j/partial h=0` on a dense open set. Holomorphic
continuation gives that equality identically. Therefore

\[
A_j\in\mathbf C\{f\},\qquad P(g)=0.
\tag{2}
\]

This gives an analytic plane curve containing the image of `(f,g)`.
Choose the irreducible factor defining that image germ, and call its
local ring `A_C`. The map `A_C -> R` is injective: an additional
prime relation on the irreducible curve would make `f` constant.
The normalization of `A_C` is `C{t}`, finite over `A_C` and contained
in its fraction field. It therefore embeds in `Frac R`. The element
`t` is integral over `A_C`, hence integral over `R`; normality gives
`t in R`. It lies in `m_R`, since it lies over the origin of the
curve. The coordinate functions have the form

\[
f=F(t),\qquad g=G(t),\qquad F,G\in\mathbf C\{t\},
\quad F(0)=G(0)=0.
\]

Consequently

\[
[f]=F'(0)[t],\qquad [g]=G'(0)[t]
\quad\text{in }\mathfrak m_R/\mathfrak m_R^2.
\]

This proves the lemma.

The existence of an analytic curve image can alternatively be seen
from the constant fiber dimension theorem. The generic fiber of
`(f,g)` has dimension one. Upper semicontinuity makes every local
fiber have dimension at least one; dimension two would force local
constancy on an irreducible normal surface. Remmert's theorem then
gives the analytic curve image. A precise statement is recalled in
[Joita--Tibar, *Images of analytic map germs, and singular fibrations*,
Lemmas 3.4--3.5, p.5](https://imar.ro/~cjoita/Papers/Joita,Tibar_EJM.pdf),
with attribution to Narasimhan, Chapter VII, Proposition 3. The
finite-map proof above avoids needing an image theorem.

## 2. A rank-two closed form cannot annihilate a minimal normal surface

**Lemma.** Suppose `Y` is a normal surface minimally embedded in
`C^4`. There is no ambient holomorphic two-form `alpha` satisfying

\[
d\alpha=0,\qquad \alpha\wedge\alpha=0,
\qquad \operatorname{rank}\alpha(0)=2,
\qquad \alpha|_{Y_{\rm reg}}=0.
\tag{3}
\]

**Proof.** The first two rank conditions make `alpha` have constant
rank two in a neighborhood of the origin. Its kernel is an integrable
holomorphic distribution: for kernel vector fields `V,W`, closedness
gives `i_[V,W] alpha=0`. Holomorphic Frobenius coordinates identify
its leaves with the fibers of a submersion to a two-dimensional
smooth germ. Cartan's formula also gives `L_V alpha=0` for every
kernel vector field, so `alpha` descends to a nonvanishing area form
on that quotient. After choosing coordinates there, we can write

\[
\alpha=df\wedge dg,
\qquad df(0),dg(0)\text{ linearly independent}.
\tag{4}
\]

Subtract constants so that `f(0)=g(0)=0`. Restricting (4) to `Y_reg`
and applying Section 1 makes `[f|Y]` and `[g|Y]` dependent in
`m_Y/m_Y^2`. Minimality of the embedding says that

\[
\mathfrak m_{\mathbf C^4}/\mathfrak m_{\mathbf C^4}^2
\longrightarrow\mathfrak m_Y/\mathfrak m_Y^2
\]

is an isomorphism. This contradicts the independence in (4).

The identity `alpha wedge alpha=0` is an ambient identity and is
essential to this proof. Merely knowing that `alpha(0)` has rank two
does not give a constant-rank distribution on a neighborhood. No
assertion about every arbitrary degenerate two-form is being made.

## 3. Extracting the middle-weight symplectic form

First suppose the given action is diagonal in ambient coordinates
`z_1,...,z_4`, with positive integer weights `w_1,...,w_4`, and
preserves `Y`. Put

\[
W=\sum_i w_i,\qquad E=\sum_i w_i z_i\partial_{z_i}.
\]

Decompose the analytic form by weight:

\[
\Omega=\sum_{j>0}\Omega_j,\qquad
\mathcal L_E\Omega_j=j\Omega_j.
\tag{5}
\]

Each component is a polynomial two-form. Exterior differentiation
preserves weights, so each component is closed. Restriction to the
invariant smooth locus of `Y` commutes with the weight projections,
so each `Omega_j` vanishes there. These assertions can also be obtained
by Fourier projection under the compact circle action on a small
invariant polydisc.

For `2j<W`, write

\[
\Omega_j\wedge\Omega_j
   =q_j(z)\,dz_1\wedge\cdots\wedge dz_4.
\]

The function `q_j` has weight `2j-W<0`. All coordinate weights are
positive, so `q_j=0`. If `Omega_j(0)` were nonzero, it would have
rank two, contradicting Section 2. Therefore

\[
\Omega_j(0)=0\qquad (j<W/2).
\tag{6}
\]

A wedge of constant two-forms of weights `j,l` can be nonzero only
when `j+l=W`. By (6), the nonzero Pfaffian of `Omega(0)` must come
entirely from `j=l=W/2`. In particular, `W` is even, and with
`k=W/2` we have

\[
\Omega_k(0)\wedge\Omega_k(0)
  =\Omega(0)\wedge\Omega(0)\ne0.
\tag{7}
\]

Thus `Omega_k` is a homogeneous holomorphic symplectic form for
which `Y` is Lagrangian. Its top exterior power has coefficient
weight zero, hence constant, so it is nondegenerate as a polynomial
form as well.

## 4. Relative Moser transport preserves the surface

It is possible to keep the original symplectic form, by conjugating
the action. Set

\[
\beta=\Omega-\Omega_k,\qquad
\eta=\sum_{j\ne k}\frac1j\,\iota_E\Omega_j.
\tag{8}
\]

The series converges holomorphically: all weights are positive, and
dividing the weighted Taylor coefficients by `j` preserves local
convergence. Equivalently, it is the weighted radial homotopy
primitive. Cartan's formula and (5) give

\[
d\eta=\beta,\qquad \eta(0)=0,
\qquad \eta|_{T Y_{\rm reg}}=0.
\tag{9}
\]

The last equality uses both that `E` is tangent to `Y` and that every
`Omega_j` vanishes on its tangent planes.

Consider `Omega_s=Omega_k+s beta`, for `0<=s<=1`. At the origin all
nonzero constant weight components have weight at least `k`. The
only pair contributing to the top exterior power has both weights
equal to `k`. Consequently

\[
\Omega_s(0)^2=\Omega_k(0)^2\ne0
\qquad\text{for every }s.
\]

After a uniform shrinking, all `Omega_s` are symplectic throughout
the same neighborhood. They all make `Y_reg` Lagrangian. Define
the time-dependent holomorphic vector field `V_s` by

\[
\iota_{V_s}\Omega_s=-\eta.
\tag{10}
\]

Equation (9) implies `V_s(0)=0` and `V_s|Y_reg` is tangent to `Y_reg`.
Because the ideal of `Y` is radical, the vector field preserves that
ideal. Its local time-dependent flow `Phi_s`, defined through time
one after shrinking, therefore preserves `Y` and fixes the origin.
The Moser identity gives

\[
\frac{d}{ds}\Phi_s^*\Omega_s
 =\Phi_s^*(\beta+d\iota_{V_s}\Omega_s)=0.
\]

Hence

\[
\Phi_1^*\Omega=\Omega_k,
\qquad \Phi_1(Y)=Y.
\tag{11}
\]

If `rho_t` denotes the original weighted action, define

\[
\sigma_t=\Phi_1\circ\rho_t\circ\Phi_1^{-1}.
\]

Then `sigma_t` preserves `Y`, remains a positive action on the germ,
and satisfies `sigma_t^*Omega=t^k Omega`. This proves the main
homogenization assertion without replacing the original symplectic
structure.

## 5. Abstract actions and constant Darboux coordinates

An abstract positive holomorphic action on the germ admits an
equivariant minimal ambient embedding. To see this directly, choose
an eigenbasis of `m_Y/m_Y^2`. Lift its vectors to holomorphic function
germs on `Y` and project each lift to the specified weight by averaging
over `S^1`. The resulting eigenfunctions still represent that basis.
Lift them to ambient holomorphic functions. Their differentials are
independent by minimality of the original embedding, so they form an
ambient coordinate system. In these coordinates the action is
diagonal and the ideal of `Y` is invariant.

This usual local equivariant-embedding argument is also explained in
[Lawson--Yau, *Holomorphic symmetries*, Proposition 2.2 and Remark 2.6](https://www.numdam.org/item/10.24033/asens.1544.pdf).
Positive weights make every homogeneous function a polynomial. An
invariant analytic ideal is generated by homogeneous polynomial
components: all those components lie in the ideal by circle
averaging, finitely many generate their polynomial ideal, and
closure of ideals in the maximal-ideal topology gives the converse
inclusion in the analytic local ring. Thus this is an algebraic
weighted cone germ, without increasing the embedding dimension.

Finally, the homogeneous form `Omega_k` in Section 3 can be made
constant equivariantly. Let `omega_0=Omega_k(0)` and apply Moser to

\[
\omega_s=\omega_0+s(\Omega_k-\omega_0),\qquad
\eta_0=\frac1k\iota_E(\Omega_k-\omega_0).
\]

Both forms have weight `k`. The Moser vector field has weight zero
and vanishes to ordinary order at least two. Its flow commutes with
the weighted action and is tangent to the identity. At time one it
satisfies `Psi^*Omega_k=omega_0`. The image `Psi^{-1}(Y)` is still
weighted homogeneous and is Lagrangian for the constant form
`omega_0`. This last coordinate change need not fix `Y`; its
equivariance is what preserves homogeneity of the transformed germ.

The resulting positive weighted cone is normal and smooth away from
its vertex: these properties hold near the origin and propagate to
every point by positive scaling. It therefore satisfies precisely
the hypotheses of `weighted_normal_lagrangian_rationality.md`.

## Scope of the conclusion

For a singular normal Lagrangian surface, minimal embedding dimension
four follows from the complete-intersection exclusion in
`normal_lagrangian_complete_intersection_exclusion.md`: embedding
dimension at most three would make the surface a complete
intersection. Thus minimality does not add a new restriction in the
surface case under study.

The genuine input left here is an **abstract positive action**. No
arithmetic local system, microlocal coefficient lift, or numerical
defect computation is used in this argument. Claims that every normal
Lagrangian surface germ admits such an action require a separate
theorem.

