# Direct constructions of the ambient simple sheaf

August 29, 2026. This records the KPS-free constructions and obstructions checked after `kps_localization_audit.md`. It does **not** establish the general smooth dyadic theorem.

## Status and notation

Let `A = Z_2`, `k = F_2`, `N = X_R × R/Z`, and let `Λ ≃ S` be the prescribed positive Legendrian of the full smooth reduced embedded spectral surface. Set

\[
\mathcal C=\operatorname{Sh}_{\Lambda}(N;k),\qquad
\mu:\mathcal C\longrightarrow\operatorname{Loc}(S;k),\qquad G=\mu^r.
\]

The integral lattice sheaf is `P`, with full-period continuation multiplication by two. The already checked formal package is

\[
Q=P/2P\simeq G(k_S),\qquad
k_S[1]\xrightarrow{i}\mu Q\xrightarrow{p}k_S
\xrightarrow{\alpha}k_S[2],\qquad
\alpha=c_1(\omega_{S/X})\bmod2.
\]

The desired object is an **actual** `k`-linear ambient complex `F` with `μF ≃ k_S`. A microlocal object, an `A`-linear complex with this microlocalization, and a sheaf with additional translated microsupport are not substitutes.

The direct constructions below succeed for an étale cover and under an additional global generating-family hypothesis. No construction from a general ramified smooth spectral cover or from its lattice sheaf alone has been established.

## 1. A direct circle sheaf, and the étale case

We use the manuscript's normalized microstalk

\[
\mu E=\operatorname{Cone}(V_{\mathrm{future}}\longrightarrow
V_{\mathrm{past}}).
\]

On a circle stratified by the point `0`, put `V = k[z]` at the point and on its complementary interval. Take the restriction toward the future to be the identity, and the restriction toward the past to be multiplication by `z`. This defines a sheaf `E` with only the positive conormal at `0`, and

\[
\mu E=\operatorname{Cone}(z:k[z]\longrightarrow k[z])=k.
\]

The ordinary stalks are infinite-dimensional; this is permitted and important. The alternative Prüfer-module model has stalk `k[z,z^{-1}]/k[z]` and must be shifted by `[-1]` in this normalization.

Suppose `π:S→X` is finite étale. Write `φ:S→R/Z` for the prescribed phase, so `dφ=Re(λ|_S)`, and define

\[
a:S\times\mathbb R/\mathbb Z\longrightarrow\mathbb R/\mathbb Z,
\quad a(s,t)=t-\phi(s),\qquad q=\pi\times\mathrm{id}.
\]

Then the explicit sheaf

\[
F=q_*a^{-1}E
\]

has nonzero singular support precisely in the prescribed cone and has normalized microstalk `k` on each sheet. This follows locally from the circle computation, since `q` is a finite local diffeomorphism. Over `F_2`, a rank-one ordinary local system has no nontrivial monodromy, so `μF≃k_S` globally.

## 2. Why the same pushforward does not handle ramification

Consider the local smooth spectral fold

\[
\pi(u,y)=(u^2,y),\qquad \xi=u\,dx,
\qquad \lambda|_S=2u^2\,du,
\qquad \phi=\operatorname{Re}(2u^3/3).
\]

Away from the front `t=φ(s)`, the pullback of `E` is a locally constant sheaf with nonzero stalk `V`. Pushing it along `u↦u^2` is not locally constant at the branch divisor: a small loop exchanges the two summands `V⊕V`, whereas a neighborhood of the branch point has restriction map `V→V⊕V` given by the diagonal. This is not an isomorphism, even when `V` is infinite-dimensional. Thus the pushforward has unwanted singular support with zero time covector.

The stationary cotangent equation also loses uniqueness at a ramification point:

\[
d\pi_s^*(\xi+\tau\operatorname{Re}\xi_s)=0.
\]

When `dπ_s` is not invertible, this equation permits covectors beyond the intended one. It is not enough to invoke the upper bound for proper pushforward and assert that only the desired cone occurs. A positivity projection, without a further calculation, does not settle the behavior where the front meets the branch locus.

## 3. The coefficient Prüfer formula almost works, but over the wrong ring

There is an especially simple integral complex:

\[
F_A=(P[1/2]/P)[-1].
\]

Since `P[1/2]` is locally constant, `μ_A(P[1/2])=0`; the quotient triangle gives `μ_A F_A ≃ μ_A P`, the rank-one residue object. But `F_A` is not `k`-linear: its ordinary cohomology stalks are copies of `Q_2/Z_2`, on which multiplication by two is nonzero.

Writing `R=P[1/2]/P`, one has

\[
\ker(2:R\to R)\simeq Q,\qquad R/2R=0,\qquad
R\otimes_A^L k=Q[1],\qquad
F_A\otimes_A^L k=Q.
\]

Thus derived reduction recovers exactly the original two-term microlocal object; it does not produce `F`.

More generally, an additive exact coefficient functor from `D(A)` to `D(k)` sends the local map `2:A→A` to zero. Its local cone is then `T(A)[1]⊕T(A)`, not a single nonzero copy of `k`. This excludes a coefficientwise additive replacement; it does not exclude a construction using additional geometry.

## 4. The first characteristic-two period extension has obstruction alpha

Adjunction identifies

\[
\operatorname{Ext}^1_{\mathcal C}(Q,Q)
=\operatorname{Hom}_{\operatorname{Loc}(S;k)}(\mu Q,k_S[1]).
\]

Apply `Hom(-,k_S[1])` to the displayed triangle for `μQ`. Negative cohomology of `S` vanishes, giving the exact sequence

\[
0\longrightarrow H^1(S;k)
\longrightarrow\operatorname{Ext}^1_{\mathcal C}(Q,Q)
\xrightarrow{e}H^0(S;k)
\xrightarrow{\alpha\cdot}H^2(S;k).
\]

For an extension class `β:Q→Q[1]`, the edge map is

\[
e(\beta)=p[1]\circ\mu(\beta)\circ i.
\]

It has a concrete interpretation. At a regular front, the active summand of `Q` has restriction `0:k→k`. After splitting the stalk sequences of an ordinary extension `0→Q→E_2→Q→0` and eliminating the locally constant summands, its active restriction matrix is

\[
\begin{pmatrix}0&c\\0&0\end{pmatrix}.
\]

The connecting map between the corresponding cone complexes is multiplication by `c`; this is `e(β)`. Thus `e(β)=1` is precisely the first local period-Jordan model, represented on a circle by `k[z]/z^2`.

A global extension with these local models exists if and only if `α=0` (componentwise). Since `Q` is an ordinary sheaf, an extension class is represented by an ordinary middle sheaf; closure of singular support under extensions keeps that sheaf in `C`.

This also controls the full-period operator, not merely an active front summand. In an extension `0→Q --j→E_2 --r→Q→0`, naturality and `z_Q=0` uniquely factor

\[
z_{E_2}=j\,d\,r,\qquad d\in\operatorname{End}_{\mathcal C}(Q).
\]

Adjunction and the Postnikov triangle identify `End_C(Q)` with `H^0(S;k)` via `G`. Under this identification `d=e(β)`. Indeed, apply `G` to the formula for the edge map and use the natural period triangle of Section 6: the resulting map is the snake-lemma connecting map for multiplication by the period on the short exact sequence, which is precisely `d`. Hence `e(β)=1` gives `z_{E_2}=jr`; every stalk of `E_2` is free over `k[z]/z^2`, with reduction `Q`. This is the normalized first period deformation.

This is a first-step criterion; it does **not** establish that `α` vanishes in the present geometric situation, or that a first extension automatically extends to a compatible tower of all higher orders. In particular, `P/4P` is not an answer: it is not `k`-linear.

## 5. The actual lattice bands stop at the first return

On the real-time cover let `L(t)` be the lattice filtration, with

\[
L(t-1)=2^{-1}L(t),\qquad
B_u(t)=L(t-u)/L(t)\quad(u>0).
\]

For `u≤1`, the inclusion `L(t-u)⊂2^{-1}L(t)` shows that `2B_u=0`. For every `u>1`, the band is not globally killed by two. Indeed, if it were, then

\[
L(t-(u-1))=2L(t-u)\subseteq L(t).
\]

Monotonicity forces equality for every `t`. Iterating until `n(u-1)≥1` would imply

\[
L(t)=L(t-n(u-1))\supseteq2^{-1}L(t),
\]

which is impossible for a nonzero lattice. At integer width `n`, the band is isomorphic to `P/2^nP`.

Consequently, forming longer quotients of the existing integral filtration does not extend the characteristic-two doubled sheaves across the first full period.

## 6. Why a perverse truncation of Q is not a formal solution

The positive-gap and Sato comparisons yield, naturally in `J∈C`,

\[
\operatorname{Cone}(z_J:J\to J)\simeq G\mu J,
\]

where `z_J` is full-period continuation. To verify the maps, factor `z_J=ba` through `T_{1/2}J`. The square with horizontal maps `z_J,b` and vertical maps `a,id` gives a map of cones. Positive-gap comparison makes it an equivalence on `RHom(H,-)` for `H∈C`; negative Sato identifies the resulting complex with `RHom(μH,μJ)`. Yoneda gives the formula. The relevant large-category statements are [Kuo–Li, Propositions 3.10–3.11 and Theorem 3.15](https://arxiv.org/html/2408.04085v1), with compactness of `N` supplying their support condition.

The natural central transformation `z` commutes with every internal `t`-truncation, by naturality and the truncation adjunction. Since `z_Q=0`, a `t`-structure on all of `C` for which `μ` were `t`-exact would give `F=H_t^0(Q)` with `μF=k_S` and `z_F=0`. The formula would force

\[
Q\simeq F\oplus F[1],
\]

which is impossible because `Q` is a nonzero ordinary sheaf. This argument does not require `F` to be bounded.

Perverse structures on suitable complex microsheaf categories do not provide this missing ambient structure. [Côté–Kuo–Nadler–Shende, Theorems 1.5–1.6](https://arxiv.org/html/2209.12998v3) concern different contact/conic microsheaf categories. The weight-one action on `T*X` does satisfy the geometric hypothesis of Theorem 1.6, but its conclusion is not the required ambient `t`-structure or lifting comparison. Their introduction explicitly distinguishes these categories and the unresolved general comparisons.

## 7. A genuine direct construction with a global smooth-family presentation

Suppose additional data are available: a smooth proper holomorphic map `q:Y→X` of relative complex dimension `m`, a closed holomorphic one-form `η` with integral real periods, and a regular zero scheme

\[
S=Z(\eta_{Y/X})
\]

whose critical-covector map to `T*X` is the prescribed embedding. Let `φ_Y:Y→R/Z` have derivative `Re η`, with the prescribed phase on `S`. Using the circle sheaf of Section 1 gives

\[
F=R(q\times\mathrm{id})_*\bigl((t-\phi_Y)^*E\bigr)[m].
\]

Proper microlocal pushforward imposes precisely the stationary equation `η_{Y/X}=0`; smoothness of `q` excludes the extra branch conormals of Section 2. For a local holomorphic primitive `G` of `η`, testing against `t−Re h(x)` reduces the microstalk calculation to complex Morse theory for `G−h` on the total space. Transversality of the test graph to the smooth embedded critical-covector variety makes this function nondegenerate even at ramification. The uniform shift is `m`, and the rank-one orientation local system is trivial over `F_2`.

This hypothesis is substantial: adjunction already gives the elementary algebraic identity

\[
\omega_{S/X}\simeq(\omega_{Y/X}|_S)^{\otimes2}.
\]

It is the proper-family special case already studied in the geometric direct-image notes, not new coverage of arbitrary representations. No construction of such a `Y` from a general `S` or `ρ` has been verified.

## 8. Scope of the other sheaf-only references checked

- [Asano–Ike, Theorem 4.4 and §1.2](https://aif.centre-mersenne.org/item/10.5802/aif.3554.pdf) give a small doubled quantization, below the shortest positive Reeb-chord length. Here the first return occurs at length one. Their introduction explicitly distinguishes this from the limit-to-infinity construction in the exact case.
- Unwrapping the time circle does not remove the returns: the lifted Legendrian is invariant under translation by one. Thus the separation-from-all-large-positive-translates condition in [Li's exact construction, Proposition 2.6](https://wenyuanli1995-math.github.io/Geometrically%20bounded%20Lagrangians.pdf) is not met.
- [Kuwagaki, Theorem 1.7 and §6](https://arxiv.org/html/2408.05399v2) concern generic-angle, strongly GMN meromorphic spectral curves and a real-equivariant Tamarkin category. They do not give the fixed integral phase or the compact complex surface case. A generic rotation cannot be transported by a circle contact isotopy: its real period class varies, whereas a continuous family of integral classes must be constant.
- [Courte–Shende, Theorem A](https://arxiv.org/html/2606.00687v1) classify generating functions using an already existing global simple sheaf. Theorem 4.16 and Remark 4.19 concern the real-contactification, no-Reeb-chord situation, not this periodic lift. Their crossing analysis also retains nontrivial connecting-map obstructions over characteristic two.

These checks rule out specific shortcuts. They do not prove that a direct construction is impossible, and they are not counterexamples to the original arithmetic assertion.

## 9. The first extension does not formally supply all higher extensions

Here is an abstract countermodel to that further inference, retaining even an integral object of scalar-two period. It is **not** a category of sheaves on an actual spectral Legendrian.

Let

\[
R_A=A[[z]]\langle x^{\pm1},y^{\pm1},u^{\pm1},v^{\pm1}\rangle,
\qquad xy=(1+z(z-2))yx,
\]

with all other pairs of spatial generators commuting and `z` central. This is a quantum Laurent algebra, free over `A[[z]]` on Laurent monomials. In particular `z` is regular. Put `B_A=R_A/z=A[Z^4]`, and set

\[
\mu=B_A\otimes^L_{R_A}-,\qquad G=\text{restriction of scalars}.
\]

Then `D(B_A)` is the category of derived local systems on `T^4`. The two-term resolution by multiplication by `z` gives

\[
G\mu J\simeq\operatorname{Cone}(z:J\to J).
\]

There is an integral module `P=A`, on which `z` acts by `2` and all four spatial generators act by `1`. This satisfies the relation because `1+2(2−2)=1`. Evaluation of formal series at `z=2` is well-defined in the complete ring `A`. Thus

\[
\mu_A P=k,\qquad Q=P/2P=k=G(k).
\]

Modulo two, the relation is `xy=(1+z^2)yx`. The module `k[z]/z^2` with spatial generators acting by `1` is a first period thickening; its edge is `1`, so the corresponding Postnikov class is zero. But there can be no free rank-one thickening over `k[z]/z^3`: the units representing `x,y` commute on such a module, so the relation would force the nonzero element `z^2` to act as zero.

In fact there is no derived object `F` with `μF=k`, even allowing arbitrary unbounded objects. Such an object would give

\[
M_3=F\otimes^L_{k[[z]]}k[z]/z^3,\qquad
M_3\otimes^L_{k[z]/z^3}k\simeq k.
\]

Tensor the three-step filtration of `k[z]/z^3` with `M_3`. Its successive derived quotients are `k` in degree zero, so `M_3` is an ordinary module of length three. Its quotient by `z` has dimension one; nilpotent Nakayama makes it cyclic. A surjection `k[z]/z^3→M_3` between modules of equal finite length is an isomorphism, yielding the contradiction above.

This model shows why a splitting of the first Postnikov triangle cannot replace an all-orders geometric construction: the underlying complex of endomorphisms does not specify its multiplication and higher deformation data. It makes no claim that this quantum Laurent deformation occurs in the geometric problem.
