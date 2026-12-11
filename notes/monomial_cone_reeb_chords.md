# Reeb chords of the odd-degree monomial cone links

Date: 2026-09-05.

We compute the minimum Reeb action, its clean starting-point families, and the degrees obtained by a Morse perturbation of these families. We also explain why the evident projective-line caps do not have this minimum action. We do not count pseudoholomorphic disks or calculate the based-loop CE differential.

## 1. A compatible Reeb flow on the odd-degree cones

Let \(n\geq3\) be odd, and retain

\[
 Y_n=\{(a,b,c,d)=(u^n,u^{n-1}v,uv^{n-1},v^n)\},\qquad
 \Omega=da\wedge dd-\frac{n}{n-2}db\wedge dc.
\]

Put \(k_n=n/(n-2)\), and equip \(\mathbf C^4\) with the positive
Hermitian norm

\[
 \|x\|^2=|a|^2+|d|^2+k_n(|b|^2+|c|^2).
\]

The real complex structure

\[
 J(a,b,c,d)=(-\bar d,\bar c,-\bar b,\bar a)
 \tag{1}
\]

satisfies \(J^2=-1\) and is compatible with \(\operatorname{Re}\Omega\):
\(\operatorname{Re}\Omega(x,Jx)=\|x\|^2\). The cone is invariant
under \(J\), since (1) is induced on its parametrization by

\[
 (u,v)\longmapsto(-\bar v,\bar u)
\]

when \(n\) is odd.

The link \(\Lambda_n=Y_n\cap S^7\) is Legendrian for the contact
form induced by the radial primitive of \(\operatorname{Re}\Omega\).
Up to a constant normalization of time, its ambient Reeb flow is

\[
 x\longmapsto e^{\theta J}x=\cos\theta\,x+\sin\theta\,Jx.
 \tag{2}
\]

In particular \(\theta=\pi/2\) gives a Reeb chord from every point
of \(\Lambda_n\) to another point of \(\Lambda_n\). The question
is whether these quarter-period chords are shortest.

## 2. All intermediate chord lengths

For odd \(n\geq5\), the minimum positive angular length is

\[
 \boxed{\theta_{\min}=\frac{\pi}{n-1}.}
 \tag{3}
\]

Normalize a full ambient Hopf orbit to have action one. Then the
minimum action is \(1/(2(n-1))\); in particular it is \(1/8\)
for the quintic, rather than \(1/4\).

Here is a direct proof. A point with \(a\ne0\) has the form

\[
 x=A(1,t,t^{n-1},t^n),\qquad A\ne0.
\]

Fix \(0<\theta<\pi/2\) and write \(h=\tan\theta>0\). Since
\(Y_n\) is a cone, the endpoint condition in (2) is equivalent to
\(x+hJx\in Y_n\). The equation \(ad-bc=0\), which holds on
\(Y_n\), evaluates on this vector as

\[
 h|A|^2(1+|t|^2)(1-|t|^{2n-2}).
\]

Thus any such chord has \(|t|=1\). Points with \(a=0\) have
\(b=c=0\); their intermediate Reeb images violate \(ad-bc=0\),
so none were missed.

For \(|t|=1\), put

\[
 w=h\frac{\bar A}{A}t^{-n},\qquad |w|=h.
\]

The four endpoint coordinates, with their common scalar omitted, are

\[
 (1-w,\ t(1+w),\ t^{n-1}(1-w),\ t^n(1+w)).
\]

The case \(1-w=0\) is incompatible with membership in \(Y_n\),
because its second coordinate is nonzero. Therefore the endpoint
parameter is

\[
 r=t\frac{1+w}{1-w}.
\]

The remaining equations of \(Y_n\) hold if and only if

\[
 \zeta:=r/t\in\mu_{n-1},\qquad
 w=\frac{\zeta-1}{\zeta+1}.
 \tag{4}
\]

The roots \(\zeta=1,-1\) correspond to the zero-time and
quarter-period limits. For every other root
\(\zeta=e^{2\pi i k/(n-1)}\), (4) yields

\[
 \tan\theta=\left|\tan\frac{\pi k}{n-1}\right|.
 \tag{5}
\]

Every value in (5) is attained: choose \(t\) on the unit circle and
the phase of \(A\) so that
\((\bar A/A)t^{-n}\) is the required unit complex number, and then
choose \(|A|\) to lie on the unit sphere. The smallest positive
value gives (3). For \(n=3\), there are no roots in (4) other than
\(1,-1\), recovering the quarter-period minimum.

For a particularly transparent quintic example, let
\(t=e^{i\pi/10}\) and \(x=(1,t,t^4,t^5)\). Then

\[
 \frac{x+Jx}{\sqrt2}
    =e^{i\pi/4}(1,-it,(-it)^4,(-it)^5)\in Y_5.
\]

Rescaling both sides by the same positive constant places them on the
chosen sphere. This is the chord of angular length \(\pi/4\).

## 3. Exactly two clean shortest-chord circles

Put \(\theta=\pi/(n-1)\). The two roots which achieve the minimum
in (5) are \(\zeta=e^{\pm2i\theta}\), corresponding to
\(w=\pm i\tan\theta\). Write \(A=\rho e^{i\phi}\) and
\(t=e^{i\psi}\). On \(|t|=1\), the unit-sphere condition fixes
\(\rho=(2+2k_n)^{-1/2}\). The starting points of the two families are

\[
 C_\varepsilon=
 \left\{ |t|=1,\quad |A|=(2+2k_n)^{-1/2},\quad
           2\phi+n\psi\equiv-\varepsilon\pi/2\pmod{2\pi}\right\},
 \qquad \varepsilon\in\{1,-1\}.
 \tag{6}
\]

Each is a connected circle. Indeed, the homomorphism
\((S^1)^2\to S^1\), \((e^{i\phi},e^{i\psi})\mapsto
e^{i(2\phi+n\psi)}\), has connected kernel because \(\gcd(2,n)=1\).
Its two fibers in (6) are disjoint. The chord itself is determined by
its starting point and its fixed length, so these are exactly two
connected families of parametrized shortest chords, not one family.

The endpoint remains on the same circle. Directly from the four
coordinates above, the endpoint map on \(C_\varepsilon\) is

\[
 (A,t)\longmapsto
       (Ae^{-\varepsilon i\theta},\ t e^{2\varepsilon i\theta}).
 \tag{7}
\]

The phase \(2\phi+n\psi\) changes by
\(2\varepsilon(n-1)\theta=2\varepsilon\pi\), proving this claim.
For a starting point in either circle, its full Hopf orbit meets the
link in precisely \(2(n-1)\) equally spaced points. To see that there
are no other times, use (5) in \((0,\pi/2)\) and the invariance of
the link under \(J\), which shifts angles by \(\pi/2\).

The families are clean in the usual endpoint sense:

\[
 d(e^{\theta J})(T_x\Lambda_n)\cap
             T_{e^{\theta J}x}\Lambda_n
     =d(e^{\theta J})(T_x C_\varepsilon).
 \tag{8}
\]

Here is a linearized verification, rather than an inference merely
from the set of solutions. Near a shortest starting point, coordinates
on \(\Lambda_n\) are \((|t|,\phi,\psi)\); the unit-sphere condition
smoothly determines \(|A|\). The endpoint value of \(ad-bc\) is

\[
 h|A|^2(1+|t|^2)(1-|t|^{2n-2}),\qquad h=\tan\theta.
\]

Its derivative with respect to \(|t|\) at \(|t|=1\) is
\(-4(n-1)h|A|^2\ne0\). It vanishes to first order in the two
phase directions. On the level \(|t|=1\), one remaining endpoint
equation is

\[
 \left(\frac{1+w}{1-w}\right)^{n-1}=1,
 \qquad w=h e^{-i(2\phi+n\psi)}.
\]

Its derivative with respect to \(2\phi+n\psi\) is nonzero at
\(w=\varepsilon ih\): the derivative with respect to \(w\) is
\(2(n-1)\zeta^{n-2}/(1-w)^2\), and \(dw/d(2\phi+n\psi)=-iw\ne0\).
These two real variations are independent. The endpoint-membership
map therefore has rank at least two on the three-dimensional starting
Legendrian. Its kernel contains the circle tangent by (7), so its
rank is exactly two and the kernel has dimension one. Since the
endpoint lies in the smooth chart \(a\ne0\) of the cone, this is
precisely the tangent-space assertion (8).

## 4. The endpoint rotation on tangent planes

Assume throughout this section that \(n\geq5\) is odd, and put
\(\theta=\pi/(n-1)\). Consider the torus of real linear maps

\[
 g_\beta(a,b,c,d)=
 (e^{in\beta}a,e^{i(n-2)\beta}b,
  e^{-i(n-2)\beta}c,e^{-in\beta}d).
 \tag{9}
\]

It is induced by \((u,v)\mapsto(e^{i\beta}u,e^{-i\beta}v)\),
so preserves the cone. It preserves the metric, commutes with \(J\),
and has complex determinant one when the ambient real vector space
is regarded as a complex vector space using \(J\). Its four
\(J\)-complex weights are \(n,-n,n-2,2-n\).

Fix \(x\in C_\varepsilon\), write \(P=T_xY_n\), and set

\[
 \alpha=-\varepsilon(\pi+\theta),\qquad
 y=e^{\theta J}x=g_\alpha x,\qquad
 U=g_{-\alpha}e^{\theta J}.
 \tag{10}
\]

The middle equality is exactly (7): modulo \(2\pi\),
\(n\alpha=-\varepsilon\theta\) and
\(-2\alpha=2\varepsilon\theta\).
The eigenvalues of \(U\), as a \(J\)-complex unitary map, are

\[
 1,\quad 1,\quad e^{2i\theta},\quad e^{2i\theta}.
 \tag{11}
\]

Let \(X=\left.\frac{d}{d\beta}\right|_{0}g_\beta\).
Then \(U\) fixes \(x\) and \(Xx\). These vectors are linearly
independent over \(\mathbf R\), because \(Xx\) is a nonzero
tangent vector to the torus orbit on the unit sphere and hence is
orthogonal to \(x\). They also span a Lagrangian real plane
\(K\) inside \(P\). Consequently they are linearly independent
over \(\mathbf C_J\), and their complex span is exactly the
one-eigenspace in (11).

The orthogonal complement of \(K\) in the Lagrangian plane \(P\)
is a real two-plane \(N\). It lies in the complementary complex
two-plane: orthogonality to \(JK\) follows from the Lagrangian
condition. We have proved the explicit decomposition

\[
 P=K\oplus N,\qquad U(P)=K\oplus e^{2\theta J}N,
 \qquad K=\operatorname{span}_{\mathbf R}\{x,Xx\}.
 \tag{12}
\]

Thus the two nonzero positive angles between the endpoint cone
tangent planes are both \(2\theta\); their common real plane has
dimension two. The path
\(U_s=g_{-s\alpha}e^{s\theta J}\) has
\(\det_{\mathbf C_J}U_s=e^{4is\theta}\). In the convention in
which the squared determinant phase is written \(e^{2\pi i\varphi}\),
its phase lift changes by \(4\theta/\pi\).

## 5. The contact grading, with the radial direction removed

For clarity, we compute the contact Conley--Zehnder index directly,
instead of inferring its shift from a transverse intersection in the
symplectic cone. We use the homological CE convention

\[
 |c|=\nu(c)-1.
 \tag{13}
\]

Here \(\nu(c)\) is the Maslov index of the capping loop of
Lagrangian planes in the contact distribution: follow the tangent
planes along a path in the Legendrian from the terminal point to the
initial point, transport the initial plane along the Reeb chord, and
close by the positive rotation from the transported initial plane to
the terminal plane. The positive rotation uses an angle in
\((0,\pi)\) in each transverse complex line. This is the convention
of [Ekholm--Etnyre--Sullivan, §2.3](https://arxiv.org/pdf/math/0210124);
their §2.7 describes its contact-distribution interpretation. The
same shift is stated in their
[\(P\times\mathbf R\) paper, §2.2](https://arxiv.org/pdf/math/0505451).

At \(x\), the contact distribution is
\(\xi_x=\operatorname{span}_{\mathbf R}\{x,Jx\}^{\perp}\),
of complex dimension three. Passing from (12) to \(\xi_x\)
removes the common radial line \(\mathbf R x\), leaving one
common real line \(\mathbf R Xx\) and the two nonzero angles
\(2\theta,2\theta\).

There is no further radial phase correction. To check this explicitly,
fix a unit \(J\)-holomorphic ambient volume form \(\Upsilon\).
The expression

\[
 (v_1,v_2,v_3)\longmapsto\Upsilon(x,v_1,v_2,v_3)
 \tag{14}
\]

trivializes the contact determinant line at a unit vector \(x\).
Transporting both \(x\) and the three contact vectors by
\(e^{s\theta J}\) multiplies (14) by \(e^{4is\theta}\).
The capping path given by the reverse \(g\)-orbit contributes no
phase because \(\det_{\mathbf C_J}g=1\). Thus the phase change
before the final positive closing rotation is still
\(\delta=4\theta/\pi\).

Resolve the one common contact line by a sufficiently small transverse
perturbation. Denote its small *signed* angle from the terminal plane
to the transported initial plane by \(\eta\); it can have either
sign. Up to continuously varying terms in the two other angles, which
cancel in the formula, the phase difference is
\(\delta+\eta/\pi\). If \(\eta<0\), the positive closing
rotation on this line has angle \(-\eta\); if \(\eta>0\),
it has angle \(\pi-\eta\). The other two positive closing
angles are \(\pi-2\theta\). It follows that

\[
 \nu(c)=
 \begin{cases}
 \displaystyle\frac{4\theta+\eta+2(\pi-2\theta)-\eta}{\pi}=2,
                  &\eta<0,\\[6pt]
 \displaystyle\frac{4\theta+\eta+2(\pi-2\theta)+\pi-\eta}{\pi}=3,
                  &\eta>0.
 \end{cases}
 \tag{15}
\]

Consequently a Morse perturbation resolving either clean circle by a
Morse function with one minimum and one maximum has two chord degrees

\[
 \boxed{1\quad\text{and}\quad2.}
 \tag{16}
\]

The two signs in (15) are the two Hessian signs of the one-dimensional
Morse perturbation. No choice of a grading shift on the connected
Legendrian affects these self-chord degrees. Nor does changing the
capping path: the Maslov homomorphism has target \(\mathbf Z\),
whereas \(\pi_1(\Lambda_n)=\mathbf Z/n\), so it vanishes.

For comparison with the ambient intersection convention, the formula
\(\dim_{\mathbf C}V+\varphi_1-\varphi_0-\sum\beta_j/\pi\)
for positive principal angles \(\beta_j\) gives minimum ambient
index two when both common real directions of (12) are split with
negative signed angles. This convention is recorded in
[Mak--Wu, equation (3.7)](https://link.springer.com/article/10.1007/s00029-019-0515-6).
Their equations (3.9), (3.10), and (3.24) explicitly distinguish the
extra radial common direction from the dimension of a Reeb-chord
family. Formula (15), rather than an unspecified radial shift,
establishes (16).

## 6. The projective-line caps have larger area

The one-eigenspace of \(U\) consists of the two \(J\)-complex
weight spaces of \(g\) with weights
\(-\varepsilon n\) and \(\varepsilon(n-2)\). Since \(Ux=x\),
write \(x=(z_1,z_2)\) in these two spaces. The radial vector and
the orbit tangent both lie in the real Lagrangian cone; therefore

\[
 0=\operatorname{Re}\Omega(x,Xx)
   =-\varepsilon n|z_1|^2+\varepsilon(n-2)|z_2|^2.
\]

As \(\|x\|=1\), this gives

\[
 |z_1|^2=\frac{n-2}{2(n-1)},\qquad
 |z_2|^2=\frac{n}{2(n-1)}.
 \tag{17}
\]

The image of \(C_\varepsilon\) under the \(J\)-Hopf projection
to \(\mathbf{CP}^3\) is consequently a latitude circle in the
projective line of this complex two-plane. Normalize a projective line
to have symplectic area one. The two disks into which the latitude
divides this line have areas

\[
 \frac{n-2}{2(n-1)},\qquad \frac{n}{2(n-1)}.
 \tag{18}
\]

These are the usual moment-coordinate areas on \(\mathbf{CP}^1\):
integration of the normalized Fubini--Study form over a disk bounded
by \(|z_1|^2/(|z_1|^2+|z_2|^2)=a\) gives \(a\) or \(1-a\).
Both areas in (18) exceed the shortest action
\(1/(2(n-1))\) when \(n\geq5\). In particular these simple caps
cannot be the projections of one-positive-end disks of shortest action
without negative ends.

There is also a covering issue which should not be suppressed. The
torus orbit \(C_\varepsilon\) maps onto the latitude with covering
degree \(2(n-1)\), the difference of the two weights. Thus a simple
latitude cap does not automatically lift with the shortest Reeb chord
as its positive asymptote. This area and covering calculation does not
exclude disks whose images leave the indicated projective line.

## 7. Consequences and the remaining disk calculation

The quarter-period family used in the cubic is not the first family
for \(n\geq5\). The action filtration contains the two shorter
circles above. Consequently the cubic shortest-disk argument cannot
be copied using only the topology \(L(n,1)\) of the link or its
quarter-period symmetry.

The calculation does not determine a based-loop CE differential.
The degree-one chords found above permit a degree-zero term in their
differential; finding their degree does not count any
disk, show that such a term is a unit, or control its loop coefficient
and sign. A unit boundary or a nontrivial monodromy polynomial requires
an additional pseudoholomorphic disk calculation with its analytic and
orientation checks. No such calculation is asserted here.
