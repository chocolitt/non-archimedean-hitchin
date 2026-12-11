# Shortest quintic disks: a symmetry of the remaining count

Date: 2026-09-05.

This note supplements `monomial_cone_reeb_chords.md` and
`monomial_cone_zero_moment_disk_exclusion.md`. The latter proves a
statement about holomorphic maps with explicit boundary growth: the
quadratic moment is constant, and its zero level contains no shortest
one-ended disk. We give a symmetry preserving a fixed asymptote and
spell out the conditional consequence for a disk count. No differential
is computed here.

**Orientation update.** The separate
[capping and spin audit](quintic_short_chord_orientation_audit.md)
checks that the involution preserves relative signs in the explicitly
specified EES model. Subject to the regular-count and comparison
hypotheses below, the coefficient therefore has the stronger form
\(N(r^2+r^3)\). The integer \(N\), and in particular whether it is
nonzero, is still uncomputed. The two-coefficient discussion below is
retained because its winding argument is independent of that orientation
calculation.

## 1. A holomorphic involution fixing the shortest chord

Let \(n\geq5\) be odd, \(\theta=\pi/(n-1)\), and
\(x\in C_\varepsilon\). Use the notation of the Reeb-chord note:

\[
 \alpha=-\varepsilon(\pi+\theta),\qquad
 U=g_{-\alpha}e^{\theta J},\qquad k=(n-1)/2.
\]

Define

\[
 H_\varepsilon=g_{-k\alpha}J=U^k.
 \tag{1}
\]

The second equality uses \(k\theta=\pi/2\). Unlike \(U\),
which need not preserve the whole cone, \(H_\varepsilon\) does
preserve it: both the torus \(g\) and \(J\) preserve \(Y_n\).
It is linear and holomorphic for the complex structure \(J\).
Moreover,

\[
 H_\varepsilon^2=1.
\]

Indeed, \(J^2=-1\), while
\(g_{-2k\alpha}=g_{\varepsilon n\pi}=-1\), since all four
torus weights are odd. On the endpoint decomposition of the preceding
note, its complex eigenvalues are \(1,1,-1,-1\). It fixes \(x\)
and commutes with the torus, so fixes the entire circle
\(C_\varepsilon\) pointwise. It commutes with the Reeb flow, and
therefore fixes the entire Reeb segment starting at \(x\).

In the \(J\)-holomorphic coordinates

\[
 Z=(a+i\bar d)/\sqrt2,\quad W=(\bar a+id)/\sqrt2,\quad
 B=\sqrt{\kappa/2}(b-i\bar c),\quad
 C=\sqrt{\kappa/2}(\bar b-ic),\qquad \kappa=n/(n-2),
\]

the quadratic moment is

\[
 Q=nZW+(n-2)BC.
\]

The torus preserves \(Q\), and multiplication by \(J\), which
is multiplication by \(i\) in these coordinates, negates it.
Consequently

\[
 Q(H_\varepsilon f)=-Q(f).
 \tag{2}
\]

Thus \(H_\varepsilon\) pairs the positive- and negative-moment
holomorphic disks with the same fixed shortest asymptote. Positive
radial rescaling changes the magnitude of the constant moment but not
its sign. Once zero-moment disks have been excluded, this involution
is free on the set of disk classes modulo domain reparametrization and
positive radial rescaling. This conclusion needs no assertion about
regularity or orientations.

## 2. The loop labels of paired disks are inverse

The punctured cone retracts onto \(\Lambda_n\), with
\(\pi_1(\Lambda_n)=\mathbf Z/n\). On its normalization cover,
the map \(J\) is induced by

\[
 (u,v)\longmapsto(-\bar v,\bar u).
\]

It conjugates the scalar deck transformation \(\zeta\) to
\(\zeta^{-1}\). The torus factor is homotopic to the identity.
Hence

\[
 (H_\varepsilon)_*(r)=r^{-1}
 \tag{3}
\]

for a generator \(r\) of \(\pi_1(\Lambda_n)\).

Choose the basepoint and the capping path along \(C_\varepsilon\).
That path is fixed pointwise by \(H_\varepsilon\). Closing the
boundary of a disk with this path therefore assigns labels \(r^j\)
and \(r^{-j}\) to paired disks. There is no additional conjugation
or endpoint-path factor for this choice. Since the group is abelian,
changing the basepoint does not alter the inversion assertion.

This argument alone does **not** settle the relative integral signs. The fact that the
ambient involution is holomorphic and that the spin structure on the
odd-order lens space is unique is not, by itself, a calculation of its
action on the positive chord's orientation line. The separate
[orientation audit](quintic_short_chord_orientation_audit.md) calculates
that action in the specified EES capping model and obtains sign
preservation, conditional on its comparison with the disk count.

## 3. A fixed loop label on each nonzero moment level

We can sharpen the inversion statement. Assume the boundary growth
hypotheses in the zero-moment note, smoothness at every finite boundary
point, and the following uniform leading asymptotic. Write the domain
as the upper half-plane and its unique positive puncture as infinity.
For an initial point \(x\in C_\varepsilon\), require

\[
 f(z)=z^{1/(n-1)}(x+o(1))
 \quad\text{uniformly for }0\leq\arg z\leq\pi.
 \tag{4}
\]

Positive rescaling permits the normalization of the real quadratic
moment to \(Q=1\). The uniform assumption (4), stronger than a
growth bound alone, is used in the argument principle below.

First all four holomorphic coordinates \(Z,W,B,C\) are nonzero
on the closed upper half-plane at finite points. Here are the needed
details. On the boundary write \(U=|u|^2\), \(V=|v|^2\).
The equation \(Q=1\) says

\[
 1=\frac n2(U+V)(U^{n-1}-V^{n-1}),
\]

so \(U>V\). With \(t=V/U\),

\[
 \operatorname{Re}(ZW)=
 \frac1n\frac{1-t^n}{(1+t)(1-t^{n-1})}
 \in\left(\frac1{2n-2},\frac1n\right].
 \tag{5}
\]

The lower endpoint is approached as \(t\to1\), and equality at
the upper endpoint means \(v=0\). For the upper bound, subtracting
the numerator from the denominator leaves \(t-t^{n-1}\geq0\).
For the strict lower bound it suffices to check
\((n-2)-nt+nt^{n-1}-(n-2)t^n>0\) for \(0\leq t<1\).
This expression vanishes at one and has negative derivative before
one: \(t^{n-2}((n-1)-(n-2)t)\) increases strictly to one.

These real-part bounds extend to the interior. Indeed \(ZW\) has
growth of order at most \(2/(n-1)<1\). Choose
\(2/(n-1)<\beta<1\) and apply the maximum principle on large
half-disks with the harmonic barrier

\[
 \epsilon\operatorname{Re}(e^{-i\beta\pi/2}z^\beta).
\]

This barrier is positive throughout the closed half-plane away from
zero and grows faster than \(ZW\). First let the radius tend to
infinity, then \(\epsilon\to0\). The strong maximum principle
makes both bounds strict inside, since constancy at either endpoint
would contradict the boundary condition and the shortest asymptote.
Thus both \(ZW\) and \(BC=(1-nZW)/(n-2)\) have strictly
positive real parts inside; none of their factors can vanish there.

On the boundary \(ZW\) cannot vanish. If \(BC\) vanishes,
(5) implies \(v=0\), which forces \(B=C=0\). But
\(\operatorname{Re}(BC)>0\) inside. Hopf's boundary lemma would
give a nonzero normal derivative at this zero, while
\((BC)'=B'C+BC'=0\). This is impossible. Smoothness up to the
boundary suffices for this argument; real-analytic reflection of the
boundary map is another way to justify the required differentiability.

Now suppose first that \(\varepsilon=-1\), so \(Z,C\) are
the active coordinates in (4). The argument principle on a large
upper half-disk gives

\[
 \Delta_{-\infty}^{+\infty}\arg Z=-\theta,\qquad
 \Delta_{-\infty}^{+\infty}\arg C=-\theta.
 \tag{6}
\]

There is no unrecorded multiple of \(2\pi\): each function has
no zero or pole in the half-disk, and (4) says that its argument change
along the semicircle, from positive to negative real axis, tends to
\(\pi/(n-1)=\theta\).

Lift the boundary path to \((u,v)\). Since \(|u|>|v|>0\),
the formulas

\[
 Z=\frac{u^n}{\sqrt2}
       \left(1+i\frac{\bar v^n}{u^n}\right),\qquad
 C=\sqrt{\frac\kappa2}\bar u^{n-1}\bar v
       \left(1-i\frac{uv^{n-1}}{\bar u^{n-1}\bar v}\right)
 \tag{7}
\]

have correction factors in the open right half-plane. For the active
shortest endpoints these correction factors tend to two at both ends.
Their continuous arguments therefore have total change zero. Equations
(6) give

\[
 \Delta\arg u=-\frac\theta n,\qquad
 \Delta\arg v=\frac{(2n-1)\theta}{n}.
 \tag{8}
\]

For \(\varepsilon=+1\), use the active coordinates \(W,B\)
instead. The same argument gives the negatives of (8). Uniformly,

\[
 \Delta\arg u=\frac{\varepsilon\theta}{n},\qquad
 \Delta\arg v=-\frac{\varepsilon(2n-1)\theta}{n}.
 \tag{9}
\]

The real boundary is traversed from its terminal Reeb endpoint
\(y=e^{\theta J}x\) back to \(x\). Close it by the path
\(\gamma_0(s)=g_{s\alpha}x\) from \(x\) to \(y\).
On the normalization cover this capping path changes the phase of
\(u\) by \(\alpha=-\varepsilon(\pi+\theta)\). The closed
loop consequently changes that phase by

\[
 \alpha+\frac{\varepsilon\theta}{n}
   =-\frac{\varepsilon(n+1)\pi}{n}.
\]

Its \(v\)-phase changes by the same amount modulo \(2\pi\),
as required for a scalar deck transformation. We obtain the fixed label

\[
 \boxed{r^{-\varepsilon(n+1)/2}\quad\text{for }Q>0.}
 \tag{10}
\]

By the involution, every \(Q<0\) disk has the inverse label.
For \(n=5\), these are precisely \(r^2,r^3\). Reversing the
generator, reversing the convention for closing the boundary, or
changing the capping path changes this presentation in the usual way;
the displayed convention is fixed throughout this note.

## 4. What a shortest-chord count would have to supply

For the quintic, the two clean shortest circles have action \(1/8\).
A Morse perturbation of each circle gives chord degrees one and two.
The next unperturbed action is \(1/4\), and a closed ambient Hopf
orbit has action one. Restrict to a sufficiently small perturbation
and the action window containing only these four chords.

In an ordinary based-loop CE model, the differential of either
degree-one chord has total degree zero. Every chord in this action
window has positive degree, and based-loop chains have nonnegative
degrees. Hence such a differential has no negative boundary-chord
word. The action bound also excludes negative interior ends at closed
Reeb orbits. Its degree-zero homology class would be a polynomial

\[
 P_\varepsilon(r)\in
 \mathbf Z[\mathbf Z/5]=\mathbf Z[r]/(r^5-1).
 \tag{11}
\]

To compute (11) from the integrable unperturbed geometry one still
needs a finite regular count with the appropriate constraint on the
positive asymptote, coherent signs, and a comparison with the chosen
Morse perturbation. The elementary computations in this note do not
supply those analytical statements.

**Conditional constraint on such a count.** If the relevant
coefficient is obtained by counting the unperturbed disks above with
the uniform asymptotic (4), its polynomial has only two possible
monomials:

\[
 P_\varepsilon(r)=
    N_{\varepsilon,+}\,r^{-3\varepsilon}
       +N_{\varepsilon,-}\,r^{3\varepsilon}.
 \tag{12}
\]

Here the two integers are the signed counts on the two nonzero moment
levels, after quotienting positive radial rescaling. The involution
gives, modulo two,

\[
 P_\varepsilon(r)=P_\varepsilon(r^{-1}),\qquad
 P_\varepsilon(1)=0.
 \tag{13}
\]

The first identity follows from (3), and both follow from
\(N_{\varepsilon,+}\equiv N_{\varepsilon,-}\pmod2\): every
disk is paired with one of opposite nonzero moment and inverse loop
label. These observations do not require their integral signs to
agree. They do not yield a restriction in odd characteristic without
additional orientation and counting information.

With the EES orientation comparison verified in the separate
[orientation audit](quintic_short_chord_orientation_audit.md), these
two coefficients agree integrally. Under all of the stated analytic
comparison hypotheses this strengthens (12) to
\(P_\varepsilon=N_\varepsilon(r^2+r^3)\). Nonvanishing of
\(N_\varepsilon\) is still an independent, unproved disk-count
question.

If a rank-one module with monodromy \(T\) acts on the resulting CE
model, the equations forced by these two generators are

\[
 T^5=1,\qquad P_+(T)=P_-(T)=0.
 \tag{14}
\]

The first equation is topology; the other two require actual disk
counts. For one polynomial \(a r^2+b r^3\), the equations already
imply \(a^5+b^5=0\) in the coefficient field. Over \(\mathbf C\)
with integral \(a,b\), a common root with \(r^5-1\) exists
exactly when \(a=-b\), including the zero polynomial. Thus a
single computed coefficient with \(a+b\ne0\) would give an
obstruction away from the prime divisors of \(a^5+b^5\).
Determining whether this occurs requires the count and its signs.
More generally, if subsequently computed integral polynomials have no common
root with \(r^5-1\) over \(\mathbf C\), an integral Bezout
identity

\[
 A P_+ + B P_- + C(r^5-1)=N\ne0
\]

would exclude (14) over every field of characteristic not dividing
\(N\). No such polynomials or identity have been established here.

## 5. Scope of the remaining problem

The verified reduction leaves the quadratic level \(Q=1\), together
with its paired level \(Q=-1\). Its algebraic torus quotient has
coordinates

\[
 z=ZW,\qquad X=Z^{n-2}C^n,\qquad Y=B^nW^{n-2},
\]

and equation

\[
 XY=z^{n-2}\left(\frac{1-nz}{n-2}\right)^n.
 \tag{15}
\]

For \(n=5\), this is \(XY=z^3((1-5z)/3)^5\). The boundary
condition is the image of \(Y_5\cap\{Q=1\}\), with its actual
lift to the cone. Replacing it by a real form, a projective latitude,
or an unbranched lift to a smooth cover has not been justified.

Nor does circle symmetry force the disk into an invariant projective
line. As a countertest to that *general inference*, in
\(\mathbf{CP}^3\) with circle weights \((5,-5,3,-3)\), the
Clifford torus is invariant and has moment zero, but
\(z\mapsto[z:1:1:1]\) is a nonaxial holomorphic disk with boundary
on that torus. This is not a disk on the quintic boundary condition.
The axial-disk theorem for the Chiang orbit uses transitivity and
additional orbit hypotheses: see
[Evans--Lekili, Lemma 3.5.2 and Corollary 3.5.3](https://homepages.math.uic.edu/~lekili/chiang.pdf).

Finally, the calculation concerns the link in the standard contact
seven-sphere with its radial Reeb flow. Its application to an
arithmetic microsheaf still requires the appropriate linking-object
and based-loop action comparison in the local conical sector. That
comparison must not be inferred merely from the endpoint equations or
the topology of the link.
