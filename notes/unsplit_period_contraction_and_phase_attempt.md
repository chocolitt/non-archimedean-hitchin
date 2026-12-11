# The unsplit period contraction and a direct phase attempt

September 2, 2026.

The geometric period derivative can be computed before splitting
\(\mu Q\). Its contraction is already present on the full Gysin
complex; it does not itself supply a closed class whose derivative
is one. The natural creation operator has curvature exactly
\(\alpha\). This note computes that fact, tests rotation and trace
constructions, and gives an actual finite-cochain construction of a
first extension when the known integral-phase pullback condition holds.

## 1. The unsplit derivative is the Gysin contraction

Retain the actual enhanced period, adjunction, and normalizations:
\[
 Q=G(k_Y),\qquad
 k_Y[1]\xrightarrow{i}\mu Q\xrightarrow{p}k_Y
                         \xrightarrow{\alpha}k_Y[2],
 \qquad \alpha=c_1(\omega_{Y/X})\bmod2.
 \tag{1}
\]
Write \(E=R\operatorname{Hom}(Q,Q)\) and \(C=R\Gamma(Y,k)\).
No splitting of (1) is assumed. Global adjunction gives
\[
                     C\xrightarrow{\iota}E\xrightarrow{e}C[-1]
                                  \xrightarrow{\alpha}C[1],
 \tag{2}
\]
where \(\iota=G_*\), while on a degree-\(n\) class \(x\)
\[
              e(x)=p[n]\,\mu(x)\,i\in H^{n-1}(Y,k).
 \tag{3}
\]
The last arrow in (2) is cup product with \(\alpha\).

The enhanced period derivative \(\mathscr D\) from
[the derivation note](geometric_period_derivation_and_second_obstruction.md)
satisfies, in every degree,
\[
                         \boxed{\ \mathscr D=\iota[-1]\circ e.\ }
 \tag{4}
\]
Here the displayed equality can be represented by a homotopy of
maps of underlying \(k\)-complexes; no multiplicative identification
of \(E\) with a Gysin algebra is asserted.

To check (4), evaluate the actual natural period triangle on \(Q\).
Its second arrow is the adjunction unit \(u_Q:Q\to G\mu Q\),
retracted by \(Gp\). Since \(T_Q=0\), its cofiber is
\(Q\oplus Q[1]\). This splitting with retraction \(Gp\) is unique
in the homotopy category because
\(\operatorname{Hom}(Q[1],Q)=0\). Applying \(G\) to (1) identifies
\(Gi\) with the shifted summand: \(Gp\) is split, and the resulting
automorphism of \(Q[1]\) is the identity, since
\(\operatorname{End}(Q)=H^0(Y,\mathbf F_2)\) has only the identity
among its componentwise units.

For \(x:Q\to Q[n]\), the upper-right entry of the induced map on
this cone is the first Hochschild component of period after its
zeroth component has been killed. It therefore represents
\(\mathscr D(x)\). In the just specified splitting that same entry is
\[
                       Gp[n]\;G\mu(x)\;Gi
                          =G\bigl(p[n]\mu(x)i\bigr).
\]
This proves (4) without a splitting of (1) or a restriction of a
global Hom equivalence to an open chart.

## 2. The explicit complex and the missing source cochain

Choose a cochain model for \(C\), and a closed
\(a\in C^2\) representing \(\alpha\). An underlying complex model
for (2) is
\[
 E_{\mathrm{Gys}}^n=C^n\oplus C^{n-1},\qquad
 d_E(x,y)=(d_Cx+a\smile y,\ d_Cy).
 \tag{5}
\]
Its maps are \(\iota(x)=(x,0)\), \(e(x,y)=y\), and
\[
                         \mathscr D(x,y)=(y,0).
 \tag{6}
\]
In particular \(\mathscr D^2=0\) and
\(d_E\mathscr D+\mathscr Dd_E=0\).
This is a complex model, not a claimed model of the Yoneda product.

There is an evident degree-one creation operator
\[
                             S(x,y)=(0,x).
\]
Direct multiplication gives
\[
            \mathscr DS+S\mathscr D=\mathrm{id},\qquad
            d_ES+Sd_E=m_a,
 \tag{7}
\]
where \(m_a(x,y)=(a\smile x,a\smile y)\).
Thus \(S\) contracts the derivative, but is not a chain map.
Its failure is the actual source cocycle \(a\), not a missing
choice of a basis for the two cohomology sheaves.

The candidate \(\varepsilon=S(1)=(0,1)\) satisfies
\[
                       \mathscr D\varepsilon=1,\qquad
                       d_E\varepsilon=(a,0).
 \tag{8}
\]
An actual cochain \(b\in C^1\) with \(db=a\) would repair it:
\[
                              \beta=(b,1).
 \tag{9}
\]
Conversely, in this nonnegative cochain model a closed
degree-one class with derivative one has this form.
A geometric construction must therefore supply this source
primitive, or an equivalent degree-one closed map, rather
than just the operator (6).

## 3. The circle phase and complex rotation

The integral phase \(f:Y\to S^1\) gives
\(\xi=f^*[d s]\in H^1(Y,\mathbf Z)\).
Its mod-two class acts by the actual ambient time-circle
tensor extension:
\[
                         \iota(\bar\xi)\in\operatorname{Ext}^1(Q,Q).
\]
It is a zero-period direction, even without splitting (1):
by (4), or by the natural nullhomotopy on the image of \(G\),
\[
                            \mathscr D\,\iota(\bar\xi)=0.
 \tag{10}
\]
The formal ambient character
\(\gamma\mapsto(1+t)^{\chi(\gamma)}\), with \(\chi\) the
time-circle class of \(N\), gives all its coefficient lifts.
Tensoring \(Q\) with that character keeps its geometric period
zero. Thus this genuinely available class cannot be the
required \(\beta\).

There is a concrete obstruction to using holomorphic rotation
as a Legendrian isotopy on the given \(X\times S^1\).
Suppose the forms \(e^{i\theta}\lambda|_Y\), for every \(\theta\)
in an interval, had circle primitives for their real parts.
For every integral cycle \(\gamma\),
\[
                 \operatorname{Re}\bigl(e^{i\theta}
                            \textstyle\int_\gamma\lambda\bigr)
                                      \in\mathbf Z.
 \tag{11}
\]
The left side is a real-analytic function of \(\theta\), hence
would be constant. Its sine and cosine expression implies
\(\int_\gamma\lambda=0\). Therefore all complex periods vanish.
On compact \(Y\), the closed holomorphic form then has a global
holomorphic primitive and is zero. In the nontrivial spectral
situation this excludes the proposed continuously rotated
family of circle lifts.

The generic rotation of the auxiliary almost-complex structure
used in the no-disc argument keeps the original real phase
fixed; it is not the family in (11). A sheaf-cochain construction
along that auxiliary path would need its own comparison
homotopies. The differential identity (7) is not altered merely
by choosing the angle.

## 4. A trace test and the role of the integral lattice

Perfect trace duality does not force the derivative in degree
one to be onto. The Hopf circle bundle
\[
                           S^5\longrightarrow\mathbf{CP}^2
\]
has the same Gysin calculation with \(\alpha=h\), the nonzero
mod-two hyperplane class. In
\(H^*(\mathbf{CP}^2,k)=k[h]/(h^3)\), cup product by \(h\)
makes the total Gysin cohomology equal to \(k\) in degrees
zero and five and zero otherwise. It has perfect Poincare
duality, while \(\mathscr D\) is zero on its cohomology and
there is no degree-one class at all.

More generally, for a connected compact oriented real
four-manifold and nonzero \(\alpha\), Poincare duality makes
\(\alpha\smile-:H^2(Y,k)\to H^4(Y,k)\) onto. Equation (2)
then gives \(\iota H^4(Y,k)=0\).
Consequently the top Gysin class has derivative zero.
A nonzero top trace therefore does not produce a primitive
for the unit under \(\mathscr D\).

These are tests of the contraction and duality argument, not
counterexamples with the arithmetic lattice \(P\).
Indeed the Hopf model cannot carry the required rank-one
integral lift with geometric period \(T-1=2\): reduction
to the constant \(k\)-sheaf would force an ordinary free
\(\mathbf Z_2\)-lift to be a local system, but \(S^5\) is
simply connected and its fiber monodromy cannot be \(3\).

The actual \(P\) gives a different tempting source, its
coefficient Bockstein \(Q\to Q[1]\) in \(D(\mathbf Z_2)\).
That map is not a \(k\)-linear extension: at each nonzero
ordinary stalk it is the nonzero class
\[
        \operatorname{Ext}^1_{\mathbf Z_2}(k^r,k^r),
             \qquad\operatorname{Ext}^1_k(k^r,k^r)=0.
\]
This obstruction occurs even for actual unramified rank-one
spectral graphs; see
[the coefficient audit](integral_microlocal_bockstein_obstruction.tex).
Its existence and square-zero property therefore do not
supply the cochain in (9).

## 5. An actual first-extension construction in the phase-pullback case

There is a concrete construction using \(P\) when
\[
        \xi\in\pi^*H^1(X,\mathbf Z)+2H^1(Y,\mathbf Z).
 \tag{12}
\]
This condition is not asserted in general. The point here is
to give the source cocycle, rather than only the resulting
divisibility criterion.

Let \(B^\bullet\) be a finite free cellular dg model for
\(R\operatorname{Hom}_{\mathbf Z_2}(P,P)\).
Its reduction computes \(R\operatorname{Hom}_k(Q,Q)\).
Let \(u,v\in Z^1(B^\bullet)\) represent, respectively, the
integral scalar time extension and a scalar spatial extension
whose restricted mod-two class agrees with \(\bar\xi\).
The actual integral period derivative satisfies
\[
                         D_P(u)=2,\qquad D_P(v)=0.
\]
The normalized full-period comparison sends
\([u-v]\bmod2\) to the difference of their restricted phase
classes. By (12) that class is zero, so there is a finite
degree-zero cochain \(\bar c\) with
\[
                    d\bar c=\overline{u-v}.
 \tag{13}
\]
Choose any integral lift \(c\in B^0\), and define
\[
                          e=\frac{u-v-dc}{2}\in B^1.
 \tag{14}
\]
The numerator is termwise divisible by two. The terms of
\(B^\bullet\) are torsion-free, so \(de=0\).
Its cohomology class has
\[
                        2[e]=[u-v],\qquad D_P(e)=1.
\]
Thus
\[
                          \beta=[\,e\bmod2\,]
 \tag{15}
\]
is an actual residual self-extension class with
\(\mathscr D(\beta)=1\). Its ordinary extension has free
\(k[t]/(t^2)\)-stalks and geometric period \(t\).

Equations (13)--(15) are a finite-cochain procedure: the only
cochain equation is a degree-zero boundary equation known
to be solvable from (12), followed by integral division by two.
The exact comparison and period normalization used here are
those in
[the integral phase criterion](central_period_derivative.tex)
and [the residual derivative theorem](residual_period_derivative_parity.tex).

For a general integral phase, the same procedure stops at (13):
its right side need not be a boundary. Neither complex
rotation, the phase class itself, nor trace duality has
supplied a replacement source cochain. The unsplit computation
(4)--(8) identifies this gap without assuming \(\alpha=0\).

