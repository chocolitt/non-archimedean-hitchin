# A reflection obstruction for shortest disks on the monomial cones

Date: 2026-09-05.

This note proves a boundary-value statement for ordinary holomorphic maps
with explicit growth at their one boundary puncture. It applies to an
integrable-complex-structure disk model with the stated asymptotics. It
does not assert transversality, calculate a Chekanov–Eliashberg
differential, or exclude disks at every moment level. The reduction is
useful because all remaining nonzero levels are equivalent for the
existence problem.

## 1. Coordinates and the moment polynomial

Fix an odd integer \(n\geq5\), and write
\[
p=n,\qquad q=n-2,\qquad m=p+q=2(n-1),\qquad \kappa=p/q.
\]
In the original complex structure \(I\), consider
\[
Y_n=\{(a,b,c,d)=(u^n,u^{n-1}v,uv^{n-1},v^n)\}
\subset\mathbf C^4,
\qquad \Omega=da\wedge dd-\kappa\,db\wedge dc.
\]
The compatible real complex structure used for the Reeb calculation is
\[
J(a,b,c,d)=(-\bar d,\bar c,-\bar b,\bar a).
\]
The following are complex linear coordinates for \(J\):
\[
Z=\frac{a+i\bar d}{\sqrt2},\quad
W=\frac{\bar a+id}{\sqrt2},\quad
B=\sqrt{\frac\kappa2}(b-i\bar c),\quad
C=\sqrt{\frac\kappa2}(\bar b-ic).
\tag{1}
\]
For example, \(Z(Jx)=iZ(x)\); the other three identities are the same
direct calculation. The circle preserving the cone has weights
\((p,-p,q,-q)\) in the order \((Z,W,B,C)\).

Define the \(J\)-holomorphic quadratic polynomial
\[
\mathcal Q=pZW+qBC.
\]
Multiplication in (1) gives
\[
\mathcal Q=
\frac n2\bigl(|a|^2-|d|^2+|b|^2-|c|^2\bigr)
+in\operatorname{Re}(ad-bc).
\tag{2}
\]
In particular, \(\mathcal Q\) is real on \(Y_n\). Its value there is
\[
H(u,v)=\frac n2 (|u|^2+|v|^2)
                  (|u|^{2n-2}-|v|^{2n-2}).
\tag{3}
\]
Away from the vertex, \(H=0\) is equivalent to \(|u|=|v|\).

## 2. The exact holomorphic boundary-value problem

Put \(\mathbb H=\{z:\operatorname{Im}z>0\}\) and
\(\alpha=1/(n-1)\). Suppose
\[
f:\mathbb H\longrightarrow (\mathbf C^4,J)
\]
is holomorphic, extends continuously to every finite point of
\(\mathbf R\), and has boundary in \(Y_n\setminus\{0\}\). Assume
the uniform growth bound
\[
\|f(z)\|\leq K(1+|z|)^\alpha
\tag{4}
\]
on the closed upper half-plane outside a compact set. This is the
power associated to a shortest chord of angular length
\(\pi/(n-1)\). To specify the positive asymptotic, also assume
\[
f(z)=z^\alpha v+o(|z|^\alpha)
\tag{5}
\]
on an interior sector, where either
\[
W(v)=B(v)=0,\quad Z(v)C(v)\ne0,
\]
or
\[
Z(v)=C(v)=0,\quad B(v)W(v)\ne0.
\tag{6}
\]
The shortest-chord vectors have precisely these two possibilities;
see [the endpoint rotation calculation](monomial_cone_reeb_chords.md).
The chosen branch of \(z^\alpha\) has arguments in \([0,\pi]\).

**Reflection lemma.** A holomorphic function on \(\mathbb H\),
continuous and real on \(\mathbf R\), with uniform growth
\(O((1+|z|)^d)\), extends by Schwarz reflection to an entire
polynomial of degree at most \(\lfloor d\rfloor\).

Indeed, reflection is holomorphic across each finite boundary point,
the reflected function has the same growth on the lower half-plane,
and the polynomial assertion follows from the Cauchy estimates. The
same assertion holds for imaginary boundary values after multiplication
by \(i\).

Applying the lemma to \(\mathcal Q\circ f\), whose growth exponent
is \(2/(n-1)<1\), proves
\[
\boxed{\mathcal Q\circ f\equiv\lambda\in\mathbf R.}
\tag{7}
\]
This assertion uses the full boundary condition, not just the value of
the moment polynomial on the limiting chord.

## 3. The zero-level exclusion

**Proposition.** No map satisfying (4)–(6) has \(\lambda=0\) in (7).

**Proof.** Suppose \(\lambda=0\). Every boundary point then has
\(|u|=|v|\) by (3). Put
\[
\zeta=ZW,\qquad \eta=BC,\qquad
\mathsf X=Z^qC^p,\qquad \mathsf Y=B^pW^q.
\tag{8}
\]
These are holomorphic polynomials, and
\[
p\zeta+q\eta=0,\qquad
\mathsf X\mathsf Y=\zeta^q\eta^p.
\tag{9}
\]
The identity
\(ZW=(|a|^2-|d|^2)/2+i\operatorname{Re}(ad)\)
shows that \(\zeta\circ f\) is imaginary on the boundary. It has
growth exponent less than one, so the reflection lemma makes it
constant. Consequently \(\eta\circ f\) is also constant.

We next check the boundary phases of the two higher invariants. Write
\(u=r e^{i\sigma}\), \(v=r e^{i\tau}\), and set
\(\delta=\sigma-\tau\), \(\gamma=\sigma+\tau\). Formula (1) gives
\[
\begin{aligned}
Z&=\sqrt2 r^n e^{in\delta/2+i\pi/4}
                  \cos(n\gamma/2-\pi/4),\\
W&=\sqrt2 r^n e^{-in\delta/2+i\pi/4}
                  \cos(n\gamma/2+\pi/4),\\
C&=-i\sqrt\kappa\,e^{-i(n-1)\delta}Z,\\
B&=-i\sqrt\kappa\,e^{i(n-1)\delta}W.
\end{aligned}
\tag{10}
\]
In \(\mathsf X\) and \(\mathsf Y\), the factors involving
\(\delta\) cancel. The remaining constant phase is
\((-i)^n e^{im\pi/4}=-i\), and the cosine powers are even.
Thus both invariants lie on the negative imaginary half-line on the
boundary. Their growth exponent is \(m\alpha=2\), so their
reflections are polynomials of degree at most two. Condition (5)–(6)
makes one of them, called the active invariant, have degree exactly two.

If the constant \(\zeta^q\eta^p\) is nonzero, (9) says that two
polynomials have nonzero constant product. Both would be constant,
contradicting the active invariant's degree. Hence the product is zero.
Since \(p\zeta+q\eta=0\), both \(\zeta\) and \(\eta\) vanish.

Suppose the active invariant is \(\mathsf X\); the other case is
identical. It is not identically zero. The identities \(ZW=BC=0\)
and the identity theorem therefore give \(W=B=0\) throughout
\(\mathbb H\). On the boundary, (10) now implies
\(|C|=\sqrt\kappa|Z|\). A boundary zero of \(\mathsf X\)
would force all four coordinates to vanish, contrary to the boundary
condition. Thus the reflected quadratic polynomial has no real zero.
After multiplication by \(i\), it has real coefficients; its two
roots are a nonreal conjugate pair. In particular it has one zero in
\(\mathbb H\), counted with multiplicity one.

But on \(\mathbb H\) this polynomial is \(Z^qC^p\). Each of its
zeros has multiplicity at least \(\min(p,q)=n-2\geq3\), a
contradiction. This proves the proposition. \(\square\)

## 4. The remaining level and the quotient surface

Positive real dilation multiplies \(\mathcal Q\) by its square.
Every nonzero level can therefore be normalized to \(\lambda=1\)
or \(-1\). These two existence problems are equivalent. The map
\[
S(a,b,c,d)=(d,c,b,a)
\]
preserves the cone and metric, satisfies \(SJ=-JS\), and obeys
\(\mathcal Q(Sx)=-\overline{\mathcal Q(x)}\). Consequently
\[
\widetilde f(z)=S f(-\bar z)
\]
is holomorphic on \(\mathbb H\) and changes the level's sign.
It reverses the boundary endpoints while reversing the Reeb direction,
so the positive shortest-chord condition is preserved. This does not
assert that orientations or disk counts agree.

The remaining level has an explicit affine quotient. Since
\(\gcd(p,q)=1\), the invariant ring for the complex torus of weights
\((p,-p,q,-q)\) on \(\{pZW+qBC=\lambda\}\) is
\[
\boxed{\quad
\mathbf C[\mathsf X,\mathsf Y,\zeta]\Big/
\left(\mathsf X\mathsf Y-
\zeta^q\left(\frac{\lambda-p\zeta}{q}\right)^p\right).
\quad}
\tag{11}
\]
To verify generation, cancel pairs \(ZW\) and \(BC\) in an
invariant monomial. Any remaining mixed monomial is a power of
\(Z^qC^p\) or \(B^pW^q\); the coprimality gives these minimal
exponents. Their product and the moment equation give exactly the
displayed relation. Equivalently, before imposing the moment equation,
the invariant ring is
\(\mathbf C[\mathsf X,\mathsf Y,\zeta,\eta]/
(\mathsf X\mathsf Y-\zeta^q\eta^p)\).

In the original complex structure \(I\), the analogous zero-moment
quotient is particularly simple. The equation is \(ad=bc\), and its
invariants
\[
x=a^q c^p,\qquad y=b^p d^q,\qquad z=ad=bc
\]
give \(xy=z^m\). The image of \(Y_n\) is the smooth curve
\(x=y=z^{n-1}\). On the cyclic cover
\((x,y,z)=(s^m,t^m,st)\), this curve lifts to the union of
\(n-1\) lines \(s=\xi t\), \(\xi^{n-1}=1\). The cyclic group
permutes them transitively, with stabilizer of order two.

The quotients are algebraic reductions of the boundary problem. A
holomorphic disk in the complex moment level need not have constant
real moment in its interior. It can meet an unstable locus even when
the ambient map avoids the origin. Thus (11) does not justify an
unbranched lift of every projected disk to a smooth cyclic cover.

## 5. A strip bound at the remaining level

Normalize to \(\lambda=1\). On the boundary put
\(U=|u|^2\), \(V=|v|^2\). Equation (3) implies \(U>V\).
Writing \(t=V/U\in[0,1)\), one obtains
\[
\operatorname{Re}\zeta
=\frac1n\frac{1-t^n}{(1+t)(1-t^{n-1})},
\qquad
\frac1m<\operatorname{Re}\zeta\leq\frac1n.
\tag{12}
\]
The upper inequality follows by comparing the coefficients of the
two geometric sums. For the lower inequality it is enough to show
\[
(n-2)(1+t^{n-1})>2\sum_{k=1}^{n-2}t^k.
\]
For \(0<t<1\), strict convexity of \(s\mapsto t^s\) bounds
each intermediate value by the chord joining its values at 0 and
\(n-1\); summing proves the assertion. The case \(t=0\) is
immediate.

**Half-plane maximum principle with sublinear growth.** A harmonic
function on \(\mathbb H\), continuous on \(\mathbf R\), whose
absolute value is \(O((1+|z|)^\beta)\) for \(\beta<1\), inherits
any constant upper and lower boundary bounds throughout \(\mathbb H\).
For a direct proof on a half-disk of radius \(R\), use the positive
harmonic barrier
\[
w_R(z)=\operatorname{Im}\frac{2Rz}{R^2-z^2}.
\]
It vanishes on the open real diameter, is at least one on the
semicircular arc, and is \(O(R^{-1})\) at each fixed interior point.
After multiplying by \(O(R^\beta)\), the maximum principle gives
the upper bound in the limit \(R\to\infty\). Apply the same proof
to the negative function for the lower bound.

Apply this principle to \(\operatorname{Re}(\zeta\circ f)\),
whose growth exponent is \(2/(n-1)<1\). The inequalities in (12)
hold in the interior, and both are strict there. Equality at the lower
bound is excluded by the strict finite boundary values. Equality at
the upper bound would make the real part constant; the boundary
formula would then give \(v=0\) everywhere on the finite boundary,
hence \(B=C=0\) there and, by reflection, identically. That
contradicts (5)–(6). Therefore
\[
\boxed{\quad
\frac1m<\operatorname{Re}(\zeta\circ f)<\frac1n,
\qquad \operatorname{Re}(\eta\circ f)>0
\quad\text{on }\mathbb H.\quad}
\tag{13}
\]
Since \(\zeta=ZW\) and \(\eta=BC\), all four coordinates
\(Z,W,B,C\) are nonzero in the interior.

They are nonzero at every finite boundary point as well. The only
possible boundary zero of \(\eta\) occurs at \(v=0\), where
\(B=C=0\) simultaneously. The map \(f\) extends holomorphically
across a finite boundary point: \(Y_n\setminus\{0\}\) is real
analytic and maximally totally real for \(J\), so complexifying a
local real-analytic parametrization gives holomorphic coordinates
straightening it to \(\mathbf R^4\), and ordinary Schwarz
reflection applies in those coordinates.

If \(\eta\) vanished at such a point, its order would consequently
be at least two, since \(\eta=BC\). A holomorphic function with
positive real part on a half-disk cannot have a boundary zero of
order at least two: its leading term \(a(z-x)^k\) would have real
parts of both signs for arguments between 0 and \(\pi\).
This contradicts (13). Thus
\[
\boxed{Z\circ f,\ W\circ f,\ B\circ f,\ C\circ f
\text{ have no zeros at any finite point of }\overline{\mathbb H}.}
\tag{14}
\]
In particular, the boundary avoids both parameter axes, and every
coordinate has a holomorphic logarithm on \(\mathbb H\). This
fact controls winding when the positive asymptotic is uniform up to
the boundary. It does not, by itself, determine the number or signs
of disks. Nor does the strip bound exclude logarithmic lower-order
terms at the positive puncture.

## 6. Scope for the spectral-realization question

The proposition excludes the entire zero-moment case for this explicit
one-ended integrable holomorphic disk problem, for every odd
\(n\geq5\). The next disk-existence problem is the single normalized
level \(\mathcal Q=1\) with boundary in \(Y_n\cap\{H=1\}\).
The quotient (11), strip bound (13), and nonvanishing (14) are
available there. With a uniform shortest-chord asymptotic, the
[winding calculation](quintic_short_disk_symmetry_and_coefficients.md)
then fixes the possible loop labels.

This does not yet determine a microlocal monodromy relation, exclude the
quintic cone from building spectra, or prove the unrestricted
arithmetic-to-complex realization theorem. In particular, an application
to the CE differential must establish the precise disk model and
asymptotics and address perturbations and regularity; the elementary
boundary-value proposition itself requires none of those additional
claims.
