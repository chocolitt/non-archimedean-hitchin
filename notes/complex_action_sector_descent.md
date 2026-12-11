# Complex action, auxiliary angles, and descent to the original circle

September 1, 2026.

This investigates a specific constructible approach to the sheaf in
`spectral_square_root_idea.tex`. Let \(Y\subset T^*X\) be a compact smooth
holomorphic Lagrangian, finite over \(X\), and put

\[
\eta=\lambda|_Y,\qquad
\alpha=\operatorname{Re}\eta,\qquad
\beta=\operatorname{Im}\eta,\qquad
d\phi=\alpha,\quad \phi:Y\longrightarrow\mathbb R/\mathbb Z.
\]

Thus \(\eta\) is closed. The desired object is an actual
\(k=\mathbb F_2\)-sheaf on \(X_{\mathbb R}\times\mathbb R/\mathbb Z\)
with the prescribed positive singular support and normalized microstalk
\(k_Y\). A complex-action cover or a category of microsheaves is an
intermediate construction, rather than this final object.

The useful positive result below is that a generic angle can be used only
to choose Morse data, while keeping the original real action and its
integral circle coordinate. Passing instead to a completion defined by
the rotated action introduces an explicit obstruction to specialization.
The complete complex period cover also fails the separation hypothesis
of the available noncompact sheaf-quantization theorem.

## 1. Rotated gradients preserve the original real filtration

Let \(h=u+iv\) be holomorphic on a Hermitian manifold, and let
\(|\theta|<\pi/2\). Define

\[
V_\theta=\nabla\operatorname{Re}(e^{-i\theta}h)
=\cos\theta\,\nabla u+\sin\theta\,\nabla v.
\]

The Cauchy--Riemann equations and the Hermitian property imply

\[
\langle\nabla u,\nabla v\rangle=0,
\qquad |\nabla u|=|\nabla v|.
\]

Consequently

\[
du(V_\theta)=\cos\theta\,|\nabla u|^2>0
\quad\text{away from }dh=0,
\tag{1}
\]

and

\[
d\operatorname{Im}(e^{-i\theta}h)(V_\theta)=0.
\tag{2}
\]

Thus \(-V_\theta\) is a descending pseudogradient for the **original**
function \(u\). Here pseudogradient means a vector field along which
\(u\) strictly decreases outside its critical locus. Its trajectories
have constant \(\operatorname{Im}(e^{-i\theta}h)\), so their complex
action differences lie on the ray \(e^{i\theta}\mathbb R_{>0}\), after
orienting them in the increasing direction. The sublevel sets remain
\(\{u<s\}\); they have not been replaced by sublevel sets of the rotated
function.

This calculation applies fiberwise to a holomorphic generating function,
and to differences of local holomorphic primitives on two spectral
sheets. Additive constants do not change the vector fields. In
particular, the angle can be auxiliary: the variable \(t\) can continue
to record the original integral real periods.

For a finite oriented network of such trajectories whose lifted sheet
boundaries join to a closed cycle \(\gamma\) in \(Y\), cancellation at
the vertices gives

\[
\int_\gamma\eta=e^{i\theta}\sum_e a_e,
\qquad a_e>0.
\tag{3}
\]

Since the period group is countable, an angle outside its nonzero period
directions excludes all networks satisfying these conditions. This is
an elementary action calculation. It does not identify the entire
obstruction theory of gluing filtered sheaves with such networks; that
identification, together with convergence, is additional work.

The analogous holomorphic-disc action argument for general allowable
pairs of symplectic forms is recorded in
[Kontsevich--Soibelman, §4.6](https://arxiv.org/html/2402.07343#S4.SS6).
Equations (1)--(2) explain how to retain its useful choice of direction
in finite-dimensional Morse calculations without rotating the circle
primitive.

## 2. The full complex period group has two independent directions

Write

\[
\Gamma=\left\{\int_\gamma\eta:\gamma\in H_1(Y;\mathbb Z)\right\}
\subset\mathbb C.
\]

Work on a connected component with \(\eta\ne0\). Then:

1. \(\operatorname{Re}\Gamma\subset\mathbb Z\) is nonzero.
2. \(\Gamma\) contains a nonzero purely imaginary element \(\gamma_0\).
3. Hence \(\Gamma\) contains a rank-two lattice
   \(\Delta=\mathbb Z\gamma_0+\mathbb Z\gamma_1\subset\mathbb C\),
   where \(\operatorname{Re}\gamma_1\ne0\).

For the first assertion, if \(\alpha\) has zero periods, it is the
differential of a globally defined real pluriharmonic function on the
compact complex manifold \(Y\). The maximum principle makes that
function constant, and then holomorphicity gives \(\eta=0\).

For the second, suppose \(\beta\) vanishes on the integral kernel of
the integral period homomorphism of \(\alpha\). That kernel spans the
real kernel, so \([\beta]=c[\alpha]\) for a real number \(c\). The
imaginary part of \((1-ic)\eta\) then has zero periods. It is again the
differential of a global pluriharmonic function and therefore vanishes.
A holomorphic one-form whose imaginary part is zero is zero, giving
the same contradiction. The third assertion follows because
\(\gamma_0,\gamma_1\) are real-linearly independent.

The whole group \(\Gamma\) need not be discrete: its subgroup of purely
imaginary periods can be dense in the imaginary axis. Keeping it as an
abstract deck group does not make its image in the action plane
discrete.

## 3. No exact return is weaker than the required separation

The cover of \(Y\) associated to the kernel of the complex period
homomorphism has a holomorphic primitive \(H\), with deck rule

\[
H(g\widetilde y)=H(\widetilde y)+\gamma(g).
\]

At a fixed point of \(Y\), its action values are the full translate
\(H(\widetilde y)+\Gamma\). If \(\Gamma\) is nondiscrete, this already
prevents the map recording the point and its complex action from being
a proper embedded lift: distinct lifts with period differences tending
to zero accumulate at the same ambient point.

Even when \(\Gamma\) is discrete, choosing a direction \(v\) with
\(\Gamma\cap\mathbb Rv=\{0\}\) does not give separation from all
positive translates. Translation by \(sv\) on the compact torus
\(\mathbb C/\Delta\) is recurrent. There are \(s_j\to+\infty\) and
\(\delta_j\in\Delta\) such that

\[
\delta_j+s_jv\longrightarrow0.
\tag{4}
\]

For example, with \(\Delta=\mathbb Z+i\mathbb Z\) and
\(v=1+ia\), irrational approximation gives integers \(q_j,p_j\)
with \(q_ja-p_j\to0\). Take
\(s_j=q_j\) and \(\delta_j=-q_j-ip_j\).

Fixing the spectral point and a covector in a sector where translation
in direction \(v\) is positive, (4) shows that forward translates of
the full action lift accumulate at the original lift. Thus there is
**no open neighborhood** of the full lift disjoint from all sufficiently
long forward translates. This is stronger than the failure of a
uniform Euclidean distance estimate; changing the metric does not
remove this accumulation.

Likewise every open angular sector of positive width contains a nonzero
element of the lattice \(\Delta\). A generic ray can avoid exact
periods, but no sector of positive width around it avoids all periods.

These observations prevent a direct application of the following
theorems to this full action lift:

- [Li, *Sheaf quantization of geometrically bounded exact Lagrangians*,
  Theorems 1.2--1.3 and Proposition 2.6](https://wenyuanli1995-math.github.io/Geometrically%20bounded%20Lagrangians.pdf)
  constructs ambient quantizations under geometric neighborhood
  hypotheses. Its separation step requires a neighborhood of the lift
  disjoint from all sufficiently long forward Reeb translates. Exact
  avoidance of each individual translate is insufficient.
- [Asano--Ike--Kuo--Li, Definition 4.4, Theorem 4.6, and Remark
  4.9](https://arxiv.org/html/2510.01746#S4.SS2)
  requires a separating Reeb flow, including a tube and eventual
  separation by a level hypersurface. Remark 4.9 explicitly distinguishes
  this condition from the absence of Reeb chords for noncompact lifts.

This rules out the proposed application of these separation arguments,
not the existence of the desired sheaf by another construction.
For example, take \(X=(\mathbb C/(\mathbb Z+i\mathbb Z))\times\mathbb P^1\)
and \(Y\) the graph of \(dz\). Its period group is already
\(\mathbb Z+i\mathbb Z\), but the desired circle sheaf is simply the
pullback of the circle sheaf \(E_B\) defined in §5 by
\((x,s)\mapsto s-\operatorname{Re}z\). Thus the
failure above is visible even in a case with an explicit quantization.

## 4. Rotated Novikov completion cannot simply forget imaginary periods

For a nonzero angle in the above half-circle put

\[
\ell_\theta(\gamma)=\operatorname{Re}(e^{-i\theta}\gamma).
\]

Let \(R_\theta\) be the completion of the abstract group algebra
\(k[\Gamma]\) in which a series \(\sum a_\gamma T^\gamma\) is allowed
when only finitely many nonzero terms have
\(\ell_\theta(\gamma)\le C\), for every real \(C\).

Choose the sign of the nonzero purely imaginary period \(\gamma_0\)
so that \(\ell_\theta(\gamma_0)>0\). Then

\[
(1-T^{\gamma_0})^{-1}=\sum_{n\ge0}T^{n\gamma_0}
\quad\text{exists in }R_\theta.
\]

The proposed specialization

\[
T^\gamma\longmapsto t^{\operatorname{Re}\gamma}
\tag{5}
\]

sends \(1-T^{\gamma_0}\) to zero. It therefore cannot extend to a
unital ring homomorphism \(R_\theta\to k((t))\), even if continuity
is not required. Over \(\mathbb F_2\) the same calculation uses
\(1+T^{\gamma_0}\).

This is an obstruction to the specific coefficient specialization (5).
It does not prohibit a different equivariant descent that retains
additional monodromy data.

There is a useful alternative. Restrict series to a closed acute cone
\(C\) strictly inside \(\{\operatorname{Re}z>0\}\), and require that
only finitely many terms have real part below each bound. For such
series, (5) is well-defined: each coefficient of \(t^n\) is a finite
sum. The purely imaginary geometric series is excluded. But this
algebraic repair does not make the cone free of geometric returns,
by §3. In particular it does not justify the missing sheaf gluing.
Restricting the geometric action cover to a sector also loses its full
deck equivariance and introduces a boundary; descending such a
restriction requires boundary and comparison data.

Using the angle only for the pseudogradients in §1 avoids the need to
make specialization (5) in the first place.

## 5. What a global generating family would give

There is an actual sheaf-theoretic construction once global
finite-dimensional generating data are present.

In the real-valued setting,
[Shende, *Generating families and constructible sheaves*, Definition 1
and Theorem 2](https://arxiv.org/pdf/1504.01336v2), associates to a
generating family \(X\leftarrow Z\xrightarrow{h}\mathbb R\) its
relative sublevel-set cohomology sheaf. His tameness assumptions ensure
control at infinity, and the theorem identifies its nonzero singular
support with the generated Legendrian. A nondegenerate generating
family gives a rank-one local Morse group. This construction uses
ordinary sheaf operations and finite-dimensional Morse theory.

Here is a proper circle-valued version, with no issue at infinity.
Suppose that:

- \(q:Z\to X\) is a smooth proper holomorphic map of relative complex
  dimension \(m\);
- \(\widetilde\eta\) is a closed holomorphic one-form on \(Z\) with
  integral real periods, with circle primitive
  \(\psi:Z\to\mathbb R/\mathbb Z\);
- the vertical one-form \(\widetilde\eta_{Z/X}\) vanishes regularly,
  its zero locus is \(Y\), and its critical covector map embeds this
  \(Y\) as the given Lagrangian in \(T^*X\);
- \(\psi|_Y=\phi\).

Let \(E_B\) be the circle sheaf with stalk \(B=k[[t]]\) on the point
\(0\) and on its complement, with restriction maps \(1\) and \(t\),
using the positive-conormal convention of the other notes. Set

\[
a(z,s)=s-\psi(z),\qquad
F=R(q\times1)_*a^{-1}E_B[m].
\tag{6}
\]

Then (6), viewed as a \(k\)-complex, has singular support only on the
prescribed positive cone and the zero section, with normalized
microstalk \(k_Y\).

Indeed the only nonzero covectors of the source sheaf are positive
multiples of \(ds-d\psi\). The proper-pushforward cotangent condition
is precisely that \(d\psi\) vanish on the vertical tangent of \(q\).
Because \(q\) is a submersion, it introduces no nonzero covectors from
the source zero section. Thus the stationary set is exactly the
generated Legendrian. At a regular front its local Morse group is that
of the real part of a holomorphic Morse function in \(m\) variables,
concentrated in degree \(m\) and of rank one. The nondegenerate
generating-family condition propagates this simple microstalk across
the projection's caustics. The shift in (6) gives degree zero. Over
\(k=\mathbb F_2\), its rank-one local system is trivial.

These global data are a substantial input. For example, regularity and
adjunction already give

\[
\omega_{Y/X}\simeq
\left(\omega_{Z/X}|_Y\right)^{\otimes2},
\]

since the normal bundle is \(\Omega^1_{Z/X}|_Y\). Consequently one
cannot insert the global generating-family hypothesis as though it
followed formally from local generating families of \(Y\).

## 6. Precise remaining step for the general surface

Local holomorphic generating functions and (1)--(2) give filtered
cohomology models that keep the original circle phase. What is still
needed is a construction of their comparison maps on overlapping
charts, compatible on triple and higher overlaps and convergent in the
original real-action completion. Establishing that their obstruction
terms are exactly the finite networks excluded by (3) would address
this point. The action calculation by itself does not establish that
identification or convergence.

The canonical objects in
[Gunningham--Safronov, Theorems B/E and the introduction's discussion
of contactification](https://arxiv.org/html/2312.07595)
live in categories built from an adapted complex contactification and
perverse microsheaves. That is useful microlocal input, but it does not
by itself supply an ambient sheaf on the specified real circle base.
Their arbitrary-ring formulation of the category should also be
distinguished from the vanishing-cycle comparison, proved there over
\(\mathbb C\).

The finite-dimensional construction is proved in an important
one-dimensional setting by
[Kuwagaki, Theorems 1.3 and 1.7](https://arxiv.org/html/2408.05399v2#S1):
spectral-network wall matrices glue sheaf quantizations at generic
angles for strongly GMN meromorphic spectral curves. This does not
provide the needed higher-dimensional overlap construction for a
compact spectral surface.

In the present integral-lattice setting, any such successful global
construction must in particular solve the first extension equation
recorded in `periodic_lattice_completion_and_gluing.md`. The auxiliary
angle is compatible with that equation's original parameter \(t\);
the full-period-cover separation argument and the rotated completion
do not solve it.
