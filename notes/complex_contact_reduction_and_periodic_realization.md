# Complex contactification and the ordinary periodic realization problem

September 2, 2026.

The adapted complex contactification does have a geometric reduction to
the prescribed real circle contactification. Moreover, finite complex
Reeb translations can be made uniformly positive on a suitable real
cotangent sector. These are useful positive facts. The checked
complex-contact quantization theorems do not, however, turn these facts
into an ordinary periodic lattice: reduction restores the integer Reeb
returns, and an infinite translation limit requires specified weighted
continuation maps before completion.

Throughout, \(X\) is a smooth complex manifold, \(Y\hookrightarrow T^*X\)
is a smooth compact holomorphic Lagrangian with finite projection, and
\(\lambda\) is the restricted holomorphic Liouville form. We assume
\(\operatorname{Re}\lambda=df\) for
\(f:Y\to\mathbb R/\mathbb Z\). The desired coefficient ring is
\(B=\mathbb F_2[[t]]\), where \(t\) records the original real period.

## 1. What the complex microlocal theorems actually provide

[Côté--Kuo--Nadler--Shende, *Perverse microsheaves*, Theorem 1.1 and
Corollary 1.2](https://arxiv.org/html/2209.12998) construct the canonical
microlocal category on an exact complex symplectic manifold, for modules
over any discrete commutative ring. For a conic complex Lagrangian,
an \(R\)-spin structure identifies its microlocal category with local
systems. Over \(\mathbb F_2\), the sign twisting is trivial because
\(\mathbb F_2^\times=\{1\}\). Thus the smooth conification of a complex
Legendrian has a normalized rank-one microsheaf. This is a section of a
microlocal category, rather than an ordinary sheaf on a chosen global
base. The paper explicitly distinguishes contactification-supported
categories from the microlocal category of an arbitrary exact symplectic
manifold immediately after Theorem 1.5.

[Gunningham--Safronov, *Deformation quantization and perverse sheaves*,
Proposition 1.12 and the introduction's microlocal-sheaf discussion](https://arxiv.org/html/2312.07595)
give the adapted contactification near a Lagrangian and explain the
construction of its microlocal category over arbitrary coefficient
rings. The resulting enrichment by local systems on
\(\mathbb C^\times\) comes from the symplectization fiber. Its loop is
not the additive real period defining \(t\). Their canonical
deformation-quantization object in Theorem B uses orientation data, and
the proved comparison with microdifferential modules uses complex
coefficients. These statements do not specify a one-sided
\(\mathbb F_2[[t]]\)-lattice.

[Côté--Kuo--Nadler--Shende, *The microlocal Riemann--Hilbert
correspondence for complex contact manifolds*, Theorem 7.15](https://arxiv.org/html/2406.16222v2)
is an equivalence between perverse microsheaves and regular holonomic
modules over the canonical microdifferential algebroid, with complex
coefficients. It is a statement about stacks on the contact manifold.
It supplies neither a change of coefficients from \(\mathbb C\) to
\(\mathbb F_2\), nor an ordinary real-circle representative. The
arbitrary-ring microsheaf construction in the preceding paragraph is
the appropriate source of the characteristic-two microlocal object.

## 2. An explicit adapted contactification and its real quotient

Choose an open tubular neighborhood \(U\) of \(Y\) in \(T^*X\), small
enough that \(Y\hookrightarrow U\) is a homotopy equivalence. It is an
open complex manifold; the tubular retraction need not be holomorphic.
Use this equivalence to regard the period character as

\[
 P:\pi_1(U)\longrightarrow\mathbb C,
 \qquad P(\gamma)=\int_\gamma\lambda\quad\text{on }Y.
\]

On the universal cover \(\widetilde U\), form

\[
 V=(\widetilde U\times\mathbb C)/\pi_1(U),\qquad
 \gamma\cdot(u,z)=(\gamma u,z+P(\gamma)).
 \tag{1}
\]

The action is properly discontinuous because its action on the first
factor is. In particular, a possibly nondiscrete image of \(P\) causes
no failure of Hausdorffness in (1). The holomorphic contact form

\[
 \alpha=dz-\lambda
 \tag{2}
\]

descends to \(V\). Here \(\lambda\) in (2) is the canonical form on
\(U\), not a closed form on all of \(U\); its differential is the
ambient symplectic form.

On the lifted copy of \(Y\), choose a holomorphic primitive \(h\) of
\(\lambda\). It satisfies
\(h(\gamma y)=h(y)+P(\gamma)\). Its graph descends to a compact
complex Legendrian \(\Lambda\subset V\), mapping isomorphically to
\(Y\). Choose the additive constant so that
\(\operatorname{Re}h=f\bmod\mathbb Z\).

The additive translation \(z\mapsto z+1\) acts freely and properly on
\(V\). Since \(\operatorname{Re}P(\gamma)\in\mathbb Z\), there is a
well-defined map

\[
 r:V/\mathbb Z\longrightarrow U\times\mathbb R/\mathbb Z,
 \qquad [u,z]\longmapsto(u,[\operatorname{Re}z]).
 \tag{3}
\]

This is a principal real-line bundle, with fibers the imaginary Reeb
orbits \(z\mapsto z+iv\). Moreover,

\[
 \operatorname{Re}\alpha=r^*(ds-\operatorname{Re}\lambda).
 \tag{4}
\]

Consequently the quotient has exactly the desired real contact form,
and \(r(\Lambda)\) is the lift \((y,f(y))\). No replacement of the
original real phase by a rotated phase has occurred.

For precision, on the complex symplectization
\((V/\mathbb Z)\times\mathbb C^*_\tau\), the real Liouville form is
\(\operatorname{Re}(\tau\alpha)\). The moment map for imaginary
translation is \(-\operatorname{Im}\tau\). Reduction at
\(\operatorname{Im}\tau=0\), on the component \(\tau>0\), gives
the real symplectization of (3), with Liouville form
\(\tau(ds-\operatorname{Re}\lambda)\).

This is a geometric reduction. The microsheaf supplied by Section 1 is
not an ordinary sheaf on \(V/\mathbb Z\), so (3) is not already an
ordinary direct-image construction.

## 3. Finite positive motion upstairs really is available

Fix \(0<|\theta|<\pi/2\). Complex Reeb translation by
\(u e^{i\theta}\) lifts to the real contact manifold underlying the
complex symplectization. With \(|\tau|=1\), its contact Hamiltonian is

\[
 H_\theta(\tau)=\operatorname{Re}(\tau e^{i\theta}).
 \tag{5}
\]

It is not positive on the whole \(\tau\)-circle. On the closed sector
\(|\arg\tau|\leq\phi_0\), where
\(|\theta|+\phi_0<\pi/2\), it is bounded below by
\(\cos(|\theta|+\phi_0)>0\).

In \(V\), the lift \(\Lambda\) is one point in the additive fiber
over each point of \(Y\). It follows that

\[
 (\Lambda+c)\cap\Lambda=\varnothing\quad(c\ne0).
\]

In \(V/\mathbb Z\), intersection occurs precisely for \(c\in\mathbb Z\).
Thus the ray \(u e^{i\theta}\), \(u>0\), has no such intersections.
On any finite range \(\delta\leq u\leq T\), its fiberwise separation
from \(\Lambda\) in the cylinder \(\mathbb C/\mathbb Z\) is at
least \(\delta|\sin\theta|\). The complex period character has
already been absorbed into (1); it creates no additional collisions
of these translates of the single section \(\Lambda\).

The trace of \(Y\), this finite time interval, and the closed
\(\tau\)-sector is compact. A compactly supported contact Hamiltonian
equal to (5) near that trace therefore gives a complete contact isotopy
agreeing with the required motion there. One may take its cutoff
nonnegative. This establishes the finite geometric motion and its
uniform positive bound. It does not assert a doubling theorem on a
sector with unspecified boundary conditions or an ordinary ambient
representative after reduction.

## 4. Reduction restores the first integer return

Under (3), the same translation becomes

\[
 s\longmapsto s+u\cos\theta\pmod{\mathbb Z}.
 \tag{6}
\]

Its reduced Legendrian coincides with the original one at every time

\[
 u=\frac{n}{\cos\theta},\qquad n=1,2,\ldots.
 \tag{7}
\]

Embeddedness of \(Y\subset T^*X\) excludes additional intersections
between different spectral covectors; it does not remove (7). In the
symplectic reduction, (5) becomes the Hamiltonian
\(\tau\cos\theta\), as the same calculation predicts.

Thus separation and positivity upstairs do not put the reduced
Legendrian within the hypotheses of a no-return large-width doubling
argument. The checked small-double theorems and their precise return
restriction are recorded in
[the exact-period-cover audit](exact_period_cover_quantization_scope.md).
An actual construction might still reduce full finite-width
representatives across (7), assigning the relevant continuation maps
the appropriate powers \(t^n\). The assertions proved above do not
supply those representatives, assignments, or comparison maps.

## 5. Two elementary tests for the missing functor

### A complex microlocal germ does not determine its real closed caps

On the complex value plane put
\(J_c=j_!k_{\mathbb C\setminus\{c\}}\). The triangle

\[
 J_c\longrightarrow k_{\mathbb C}\longrightarrow k_{\{c\}}
 \tag{8}
\]

shows that \(R\Gamma(\mathbb C,J_c)=0\), and that

\[
 R\Gamma(\{\operatorname{Re}z\leq s\},J_c)
 =
 \begin{cases}
 k,&s<\operatorname{Re}c,\\
 0,&s\geq\operatorname{Re}c.
 \end{cases}
 \tag{9}
\]

Let \(h(x)\) be a local holomorphic phase and \(M\ne0\) real. The
objects \(J_{h(x)}\) and
\(J_{h(x)}\oplus J_{h(x)+iM}\) have the same complex microlocal germ
near the conormal of \(z=h(x)\): the second summand is locally constant
there. Both have zero total value cohomology. Nevertheless, (9) sends
them to one and two copies, respectively, of
\(k_{\{s<\operatorname{Re}h(x)\}}\).

Hence a real closed-cap construction does not factor through this
complex microlocal germ for arbitrary ambient extensions. A prescribed
full representative or controlled imaginary end is necessary. This
test does not rule out a functor which constructs and retains such
representatives.

### Imaginary escape alone does not justify an ordinary direct-image limit

Let \(q:\mathbb R\to\mathrm{pt}\), and let \(F_N\) be the locally
finite skyscraper sheaf supported on the integers \(n\geq N\), with
quotient transitions \(F_N\to F_{N+1}\). Stalkwise,

\[
 \mathop{\mathrm{colim}}_N F_N=0.
\]

In contrast,

\[
 \mathop{\mathrm{colim}}_N Rq_*F_N
 =\frac{\prod_{n\geq0}k}{\bigoplus_{n\geq0}k}\ne0.
 \tag{10}
\]

For the subsequence (7), the unwanted translate escapes to imaginary
height \(n\tan\theta\), while its reduced real phase is unchanged.
Equation (10) explains why an infinite translation limit cannot simply
be interchanged with ordinary imaginary-fiber direct image. A
compactly supported direct image imposes a different end condition;
choosing it is not a proof that it gives the required closed-cap model.

Uniform increasing \(t\)-weights can repair this particular failure:
if the escaping tail is zero modulo \(t^N\), it causes no problem at
that order. Such weights and their maps must be constructed first.
Equation (10) is not an obstruction to a correctly weighted completed
construction.

## 6. The remaining realization statement

A sufficient new input would give, for every integer \(N>0\), a full
finite-width representative of the complex rank-one microsheaf and a
compatible ordinary reduction to \(X_{\mathbb R}\times S^1\), with:

1. local identifications with the actual Milnor lattice quotients
   \(F_i/t^NF_i\), using the original real phase and period operator;
2. one-sided continuation maps of the required real gains, so the
   escaping tail acts trivially at order \(N\), including coherent maps
   across the integer coincidences (7);
3. compatible reductions from order \(N+1\) to order \(N\), with the
   finite-free stalks and local comparisons of those Milnor quotients.

The second requirement concerns maps in the lattice filtration; it
must not mean simply deleting a translated microstalk after reduction.
For a correct complete lattice with \(\mu F=k\), multiplication by
\(t\) is zero on \(\mu F\), so

\[
 \mu(F/t^NF)\simeq k\oplus k[1].
 \tag{11}
\]

The degree \(-1\) cohomology contribution \(k[1]\) is retained even
though \(t^N=0\) on the finite quotient. An ordinary finite-stalk
quotient with only the degree-zero microstalk would fail the circle Euler-characteristic
test in [the finite-coefficient audit](finite_coefficient_operations_and_microlocal_euler.md).

The established local completion argument would then identify the
desired microstalk and lattice behavior of the limit. The three
checked complex-contact papers do not state this finite-order
realization theorem. In
particular, monodromy around the multiplicative symplectization
coordinate does not provide the noninvertible positive period operator
on a \(B\)-lattice. It can provide an invertible operator after passage
to \(k((t))\), but choosing that operator does not specify the lattice.

The [first-truncation comparison](arithmetic_first_truncation_and_integer_obstruction.md)
identifies the first unresolved integer step for the actual local
ordinary models with the existing class
\(\alpha=c_1(\omega_{Y/X})\bmod2\). The positive construction in
Sections 2--3 has not produced a homotopy trivializing that class. It
does isolate the needed theorem as a weighted ordinary realization
through contact reduction, rather than a missing complex rank-one
microsheaf or a failure of finite upstairs contact motion.
