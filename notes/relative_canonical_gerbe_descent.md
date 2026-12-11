# The relative canonical square-root gerbe and ambient descent

September 2, 2026.

## Scope

Let \(X\) be a smooth projective complex surface, let \(M=T^*X\),
and let \(i:Y\hookrightarrow M\) be a smooth projective Lagrangian,
finite over \(X\) by \(\pi=p\circ i\), where \(p:M\to X\) is projection.
The surface \(Y\) is allowed to be disconnected.

The gerbe of square roots of \(\omega_{Y/X}\) has class

\[
\alpha=\delta(\omega_{Y/X})
 =c_1(\omega_{Y/X})\bmod 2\in H^2(Y,\mu_2).
\]

Here one can use analytic cohomology, or identify it with finite-coefficient
étale cohomology. Vanishing of this class means an actual square root,
not merely divisibility of the integral first Chern class modulo torsion.

We prove three statements:

- The natural universal gerbe is on the Lagrangian Grassmannian bundle
  of \(TM\), and does not descend to \(M\).
- For any fixed finite cover of odd degree, ambient descent of this
  particular gerbe is equivalent to its vanishing.
- Ambient descent can fail for a smooth projective finite Lagrangian
  with disconnected source. An explicit degree-three example is given
  below. No \(p\)-adic representation producing this example is asserted.

Thus these statements do not settle descent, or square-root existence,
for arbitrary smooth spectral varieties of \(p\)-adic representations.

## 1. The universal gerbe

Let

\[
a:G=\operatorname{LGr}(TM)\longrightarrow M
\]

be the bundle of complex Lagrangian two-planes, with tautological bundle
\(U\subset a^*TM\). Define

\[
\mathscr D=\det(U^\vee)\otimes (p\circ a)^*\omega_X^{-1}.
\]

The Lagrangian Gauss map

\[
g:Y\longrightarrow G,\qquad y\longmapsto T_yY\subset T_{i(y)}M,
\]

satisfies \(g^*U=T_Y\). Hence

\[
g^*\mathscr D=\omega_Y\otimes\pi^*\omega_X^{-1}
=\omega_{Y/X},\qquad
\sqrt{\omega_{Y/X}}\simeq g^*\sqrt{\mathscr D}.
\]

There is also a divisor description. Taking the determinant of

\[
U\longrightarrow (p\circ a)^*T_X
\]

gives a section of \(\mathscr D\). Its zero divisor consists of the
Lagrangian planes that meet the vertical tangent plane nontrivially.
Pulling back by \(g\) gives \(\det(d\pi)\), whose zero divisor is the
ramification divisor. This is the relative version of the complex
Maslov gerbe described in [Weinstein, *The Maslov gerbe*, §§2–3](https://arxiv.org/pdf/math/0312274).

The gerbe \(\sqrt{\mathscr D}\) does not descend along \(a\).
Indeed, over any point of \(M\), its underlying line is

\[
\det U^\vee\quad\text{on }\operatorname{LGr}(2,4).
\]

Fix an isotropic line \(\ell\subset\mathbf C^4\). The Lagrangian
planes containing \(\ell\) form a projective line. On this projective
line, \(U\) is an extension of \(\mathcal O(-1)\) by the constant
line \(\ell\), so \(\det U^\vee=\mathcal O(1)\). Its square-root class
is nonzero. A class pulled back from \(M\) would restrict to zero
on this projective line in a single fiber.

This universal non-descent alone does **not** show that \(\alpha\)
fails to descend for a particular \(Y\).

## 2. Descent for a fixed \(Y\), and the odd-degree consequence

The map \(p:T^*X\to X\) is a homotopy equivalence. Therefore the
square-root gerbe on \(Y\) is pulled back from \(T^*X\) precisely when

\[
\alpha\in\operatorname{im}\bigl(\pi^*:H^2(X,\mu_2)
\longrightarrow H^2(Y,\mu_2)\bigr).
\tag{1}
\]

Equivalently, the class

\[
w_2(TY_{\mathbf R})+\pi^*w_2(TX_{\mathbf R})
\]

must extend to \(M\). The tangent-normal sequence of a Lagrangian
does not by itself provide such an extension.

There is a useful norm constraint. The finite map \(\pi\) is flat
by miracle flatness. Write \(A=\pi_*\mathcal O_Y\). Finite duality gives

\[
\pi_*\omega_{Y/X}=A^\vee,
\]

and the determinant definition of the norm gives

\[
\operatorname{Nm}_{Y/X}(\omega_{Y/X})
=\det(A^\vee)\otimes(\det A)^{-1}
=(\det A)^{-2}.
\tag{2}
\]

The identity \(c_1(\operatorname{Nm}L)=\pi_*c_1(L)\) follows, including
integral torsion, from pushforward of Cartier divisors and the cycle
class map. Thus the cohomological Gysin pushforward satisfies

\[
\pi_*\alpha=0.
\tag{3}
\]

If (1) holds, say \(\alpha=\pi^*\beta\), the projection formula yields

\[
0=\pi_*\alpha=(\deg\pi)\beta.
\]

Consequently, if \(\deg\pi\) is odd, \(\beta=0\) and \(\alpha=0\).
Conversely, a trivial gerbe certainly descends. In odd degree, therefore,
ambient descent and square-root existence are equivalent.

In degree two descent holds for every smooth finite double cover:
if \(\pi_*\mathcal O_Y=\mathcal O_X\oplus L^{-1}\), then

\[
\omega_{Y/X}=\pi^*L.
\]

This does not imply that \(\pi^*L\) is a square.

## 3. A smooth projective finite Lagrangian counterexample to descent

### A genus-two cover of an elliptic curve

Choose an elliptic curve \(E\), with origin (0) and nonzero invariant
one-form \(dz\). There is a connected degree-three cover

\[
\phi:T\longrightarrow E
\]

totally ramified over (0) and unramified elsewhere. For existence,
send the two generators of the fundamental group of the once-punctured
torus to \((12)\) and \((23)\). Their commutator is a three-cycle;
Riemann existence and compactification give the required cover.

Write \(\phi^{-1}(0)=3P\). Riemann–Hurwitz gives \(g(T)=2\), and

\[
\lambda=\phi^*dz,\qquad \operatorname{div}(\lambda)=2P.
\]

In particular \(P\) is a Weierstrass point. If \(\iota\) is the
hyperelliptic involution, then

\[
\phi\circ\iota=-\phi.
\]

Indeed, \(\iota^*\lambda=-\lambda\), so the sum of these two maps to
\(E\) is constant; evaluation at \(P\) makes the constant zero.

### A smooth double quotient

Set \(Y=T\times E\), with second coordinate denoted \(z\), and define

\[
j(t,z)=(\iota(t),z+\phi(t)).
\]

This is an involution. Its fixed locus is precisely \(P\times E\),
since a fixed point must satisfy both \(\iota(t)=t\) and \(\phi(t)=0\).
Let

\[
X=Y/\langle j\rangle,\qquad \pi:Y\to X.
\]

The quotient is projective and smooth. To verify smoothness at the
fixed divisor, choose a local coordinate \(t\) with \(\iota(t)=-t\),
and a local lift of \(\phi\) to a holomorphic function. Then

\[
\phi(t)=ct^3+O(t^5),\quad c\ne0,\qquad
u=t^2,\quad w=z+\tfrac12\phi(t)
\]

are smooth quotient coordinates. Thus the ramification divisor is

\[
R=P\times E,\qquad \omega_{Y/X}=\mathcal O_Y(R).
\tag{4}
\]

Its restriction to \(T\times\{z_0\}\) has degree one, so its
square-root gerbe is nontrivial, even after discarding integral torsion.

### The spectral embedding

Regard \(\lambda\) as a one-form on \(Y\) from the first factor.
Away from \(R\), define a cotangent vector over \(\pi(y)\) by requiring
its pullback under \(d\pi_y\) to be \(\lambda_y\). This extends to a
closed embedding \(i:Y\hookrightarrow T^*X\).

For the extension and immersion at \(R\), the local formula is

\[
(t,w)\longmapsto
\left(u=t^2,w,\xi=\frac{\phi'(t)}{2t},\eta=0\right).
\tag{5}
\]

The coefficient \(\phi'(t)/(2t)=\tfrac32ct+O(t^3)\) has nonzero
linear term, so (5) is a local embedding. Away from \(R\), the two
points of each fiber give opposite nonzero covectors because
\(j^*\lambda=-\lambda\). This proves injectivity; properness and
the local embeddings give the global closed embedding.

The pullback of the Liouville form is \(\lambda\), and
\(d\lambda=0\), so the embedded surface is Lagrangian.

The form \(dz+\lambda/2\) on \(Y\) is \(j\)-invariant and descends
to a nowhere-zero holomorphic one-form \(\eta_X\) on \(X\).
Across \(R\) its descent is explicitly \(dw\). Translate \(i(Y)\)
by \(\eta_X\) in the cotangent fibers. The pulled-back Liouville
form becomes

\[
\lambda+\pi^*\eta_X=dz+\tfrac32\lambda,
\]

which is nowhere zero. Hence the translated surface is disjoint
from the zero section.

### Failure of descent

The disjoint union

\[
Z=(i(Y)+\eta_X)\sqcup X\subset T^*X
\]

is a smooth projective finite Lagrangian of degree three over \(X\).
The relative canonical square-root class is nonzero on its
\(Y\)-component by (4), and zero on its zero-section component.
If this class were the restriction of a class on \(T^*X\), its
restriction to the zero section would make that ambient class zero,
because the zero section is a homotopy equivalence. Its restriction
to \(Y\) would then also be zero, a contradiction.

The source \(Z\) is disconnected. This is a counterexample to a
purely geometric descent assertion allowing disconnected smooth
spectral surfaces. It supplies neither a counterexample with
connected source nor a \(p\)-adic representation with this spectrum.
