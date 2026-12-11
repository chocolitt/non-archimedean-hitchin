# Independent audit of the local Riemann--Roch calculation

September 4, 2026.

This audits the local defect definition, its independence, the finite-cover
interpretation, and the cubic computation in
`finite_order_spectral_local_defects.tex`. It assumes a normal embedded
Lagrangian surface and a specified rank-one reflexive coherent module.
It makes no assertion about which module a p-adic local system supplies.

## Verdict

No error was found in these calculations. In particular the signs in

\[
 d_y(M)=-\frac12 A_y^2+\frac{C_y}{24}-\epsilon_y
\]

are consistent both with local changes of resolution and with global
Grothendieck--Riemann--Roch. On the cubic the values are exactly

\[
 d_y(M_0)=0,\qquad d_y(M_1)=0,\qquad d_y(M_2)=\frac13.
\]

## 1. Definitions and independence

Let `mu:Z -> Y` resolve the germ and let `mathcal L` extend `M|U`, where
`U` is the punctured surface germ. Set `g=i mu`. The complex

\[
 T_Z\xrightarrow{dg}g^*T(T^*X)
 \xrightarrow{(dg)^t\Omega}\Omega_Z^1
\]

is a complex because the pullback of the symplectic form is zero. Its
first map is injective as a sheaf map: it is generically injective and
its source is locally free on an integral surface. It is exact off the
exceptional curves. Put

\[
 C_y=\chi(\mathcal H^2_y)-\chi(\mathcal H^1_y),\qquad
 \epsilon_y=\ell(M/\mu_*\mathcal L)+\ell R^1\mu_*\mathcal L,
\]

and define the exceptional rational cycle by

\[
 A_y\cdot E_i=\deg(\mathcal L|E_i)-\tfrac12K_Z\cdot E_i.
\]

Restriction supplies `mu_*mathcal L -> j_*(M|U)=M`; it is injective
because a section vanishing on a dense open subset of the resolution is
zero. Both correction terms have finite length. Negative definiteness
gives existence and uniqueness of `A_y`.

Replacing the extension by `mathcal L(F)` for an exceptional divisor
changes the terms by

\[
 A'_y=A_y+F,\qquad
 \epsilon'_y-\epsilon_y=-A_yF-\tfrac12F^2.
\]

This follows from the relative Euler characteristic of the two line
bundles, including for a divisor with negative coefficients. The changes
in `-A_y^2/2-epsilon_y` cancel. Any two extensions with the specified
identification on `U` differ by an exceptional divisor.

For a blowup `beta:Z' -> Z` at a point of the exceptional fiber, take
`mathcal L'=beta^*mathcal L` and call the new exceptional curve `B`.
Then

\[
 A'_y=\beta^*A_y-B/2,
 \qquad (A'_y)^2=A_y^2-1/4,
 \qquad \epsilon'_y=\epsilon_y.
\]

The cotangent blowup sequence and its dual give the difference of the
derivative-complex classes as

\[
 [\mathcal O_B(-2)]-[\mathcal O_B(1)].
\]

Its Euler characteristic is `-1-2=-3`. Derived pullback preserves the
Euler characteristic of the old supported complex by the projection
formula and `R beta_*O=O`. Thus `C'_y=C_y-3`, and the change in the defect
is `1/8-3/24=0`. A common resolution completes the independence proof.

## 2. The global identity and its hypotheses

Here assume `X` is projective, the spectral map `pi:Y -> X` is finite,
and the line on the smooth part satisfies the rational half-Chern
condition in the original note. Write `f=pi mu` and

\[
 a=c_1(\mathcal L)-\tfrac12(K_Z-f^*K_X),\qquad
 \Delta=p_1(TZ)-f^*p_1(TX).
\]

The half-Chern condition puts `a` in the span of exceptional curves in
`H^2(Z,Q)`, by the support sequence. Its intersections identify it with
`sum A_y`. Reflexivity makes `M` maximal Cohen--Macaulay over the normal
surface; its finite pushforward is consequently locally free over the
regular surface `X`.

In degree at most four,

\[
 \frac{\operatorname{td}(TZ)}{f^*\operatorname{td}(TX)}
 =e^{-(K_Z-f^*K_X)/2}(1-\Delta/24).
\]

Also

\[
 [Rf_*\mathcal L]=[\pi_*M]-[\pi_*(M/\mu_*\mathcal L)]
                           -[\pi_*R^1\mu_*\mathcal L].
\]

Therefore `c1(pi_*M)=f_*a=0`, and the degree-four part of GRR gives

\[
 \deg c_2(\pi_*M)=-\tfrac12\int_Za^2
                +\tfrac1{24}\int_Z\Delta-\sum_y\epsilon_y.
\]

The class of the derivative complex is
`[TZ]+[Omega_Z^1]-g^*[T(T*X)]`. Its degree-four Chern character is
`Delta`. Its codimension-one class vanishes: at a generic point of an
exceptional curve, `dg` and its symplectic transpose have the same
elementary divisors, so the two cohomology sheaves have equal lengths
there. Hence `integral Delta=sum C_y`. This gives the claimed sum of
local defects. Surface Riemann--Roch with rationally zero first Chern
class gives `deg c2=r chi(O_X)-chi(Y,M)`.

This is a sufficient local criterion for that global identity. No
positivity of arbitrary local defects is inferred from it.

## 3. The finite-cover interpretation

If the entire specified line on `U` has finite monodromy, normalize `Y`
in its finite cyclic trivializing cover `W -> Y`. Normalize its pullback
to `Z`, obtaining a finite map `p:Z_W -> Z`. The normal surface `Z_W` is
Cohen--Macaulay, so its finite pushforward to smooth `Z` is locally free.
Character eigensummands are line bundles.

In the local Kummer model `s^m=t`, the eigenframe `s^i` has connection
`d+(i/m)dt/t`. Thus its horizontal monodromy is `exp(-2 pi i i/m)` and
its residue lies in `[0,1)`. This checks both the Deligne extension
convention and the sign

\[
 c_1(\mathcal D_\chi)=-\sum_i\alpha_i[E_i].
\]

The normalized cover above a simple normal crossing divisor has quotient
singularities. Resolving it does not change its derived structure-sheaf
pushforward. Finite pushforward and characteristic-zero eigenspace
projection then identify `R^1 mu_*mathcal D_chi` with the indicated
character component of the geometric genus of `W`. In particular, the
normalization cover need not be smooth; rationality of its intermediate
quotient singularities is the precise input.

## 4. Direct cubic calculation

For

\[
 (a,b,c,d)=(u^3,u^2v,uv^2,v^3),\qquad
 \Omega=da\wedge dd-3db\wedge dc,
\]

the resolution is `Z=Tot O_(P1)(-3)`. Its exceptional curve has square
`-3` and canonical intersection `1`. Write its chart as
`g(s,t)=s(1,t,t^2,t^3)=s v(t)`.

The actual derivative image is generated by `v,s v'`. Its symplectic
orthogonal kernel is generated by `v,v'`, since `s` is a non-zero-divisor.
The middle quotient is therefore the exceptional line
`T_(P1) tensor O_(P1)(-3)=O_E(-1)`. The last derivative map has image
generated by `ds,s dt`, and its cokernel is `Omega_E^1=O_E(-2)`.
This verifies `C_y=-1` directly.

Let `M_j` be the semi-invariant polynomial module of total degree
`j mod 3`, for `j=0,1,2`. Its resolution extension is the pullback of
`O_(P1)(j)`. The pushforward is `M_j`, and its first higher direct image
is zero: the cohomology summands are `H^1(P1,O(j+3n))=0` for `n>=0`.
Thus `epsilon_y=0`. Since `A_y E=j-1/2`,

\[
 A_y=-\frac{j-1/2}{3}E,\qquad
 d_y(M_j)=\frac{(j-1/2)^2}{6}-\frac1{24}
         =\frac{j(j-1)}6.
\]

Invariant canonical forms upstairs are `f(u,v) du wedge dv`, with `f`
of scalar weight one. Hence `omega_Y=M_1` and the square-compatible
half-form has type `M_2`. The trivial normalized coefficient line gives
`M_2`; the other two cubic characters give `M_0,M_1` in either order.

## 5. What is still needed for the arithmetic application

The calculation proves the following exact implication: if the actual
integrally normalized microline has nontrivial cubic monodromy, a faithful
complex multiplicative character gives a coherent module of defect zero.
It does not prove that this monodromy is nontrivial. That requires the full
singular microsheaf and the integral cubic relation audited separately.
There is no extension of scalars from a finite field to `C`; only the
multiplicative character is applied to the scalar monodromy.
