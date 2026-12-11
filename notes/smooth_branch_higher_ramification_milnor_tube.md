# An actual Milnor lattice around a compact smooth branch component

September 2, 2026.

This constructs the whole branch-tube object for arbitrary ramification
index.  The construction uses a single one-variable generating family
after a finite étale cover of the tube.  Its changes of variable preserve
the entire generating function, so ordinary relative cohomology descends.
In particular, no comparison of unrelated generating families is needed
along the branch divisor.

## 1. The statement and the cyclic block

Let a smooth finite embedded holomorphic Lagrangian surface
\(S\subset T^*X\) lie over a complex surface \(X\).  Let \(D\subset X\)
be a compact connected smooth component of its reduced branch divisor,
disjoint from the other branch components.  Write \(\lambda\) for the
Liouville form on \(S\).  Suppose a phase
\[
 f:S\longrightarrow\mathbb R/\mathbb Z,
 \qquad df=\operatorname{Re}\lambda
\]
is specified.  Put \(k=\mathbb F_2\), \(B=k[[t]]\), and \(K=k((t))\).

**Branch-tube lemma.** On a neighborhood \(T\) of the whole component
\(D\), there is an ordinary \(B\)-lattice sheaf on \(T\times S^1\)
with the prescribed local Milnor models.  Its localization is an ordinary
\(K\)-local system, and its normalized microlocal sheaf is constant of
rank one on the corresponding spectral sheets.  The convention is
\(F(s+1)=tF(s)\).

After a finite étale cover of \(T\), the construction is a direct sum
of graph blocks and ramified blocks of the following form: the latter
are pullbacks, followed by a common circle-valued phase translation,
of one-variable Milnor models.  Each such block has a finite outgoing
Stokes presentation near \(D\), with no intersections of distinct
noncommuting primary walls in a sufficiently small punctured tube.

Here a Stokes presentation means bases of the same relative-cohomology
space on the complementary chambers and their actual changes of basis;
it does not assert a gluing theorem for distant walls.

To reduce to a cyclic block, take a sufficiently small tube \(T\)
retracting onto \(D\).  The meridian is central in
\(\pi_1(T\setminus D)\): the punctured tube retracts onto the oriented
normal circle bundle, whose fiber subgroup is central.  Consequently
the permutation monodromy preserves the cycle set of the meridian.
Its action on that finite cycle set is trivial on the meridian, so it
factors through \(\pi_1(T)\).  A finite étale cover of \(T\) labels the
cycles, including the cycles of length one.

For a labeled cycle of length \(m>1\), the monodromy centralizes that
cycle and hence acts through its cyclic group.  The meridian itself
generates that group.  The corresponding block
\[
 \pi:Y\longrightarrow T
\]
is therefore a connected cyclic cover of degree \(m\), with smooth
ramification curve \(R\) mapping isomorphically to \(D\).  Let
\(\iota\) be its deck generator, acting on the normal to \(R\) by
\(\zeta=\exp(2\pi i/m)\).  Locally it has the form
\[
 \pi(z,w)=(z^m,w),\qquad \iota(z,w)=(\zeta z,w).
 \tag{1}
\]
All subsequent assertions concern this block until the final descent.

## 2. A Fourier primitive produces a flat transverse coordinate

The invariant holomorphic one-form
\[
 \pi^*\alpha=\frac1m\sum_{j=0}^{m-1}\iota^{j*}\lambda
 \tag{2}
\]
descends holomorphically to \(T\), including across \(D\).  This follows
directly from (1): an invariant coefficient of \(dz\) is divisible by
\(z^{m-1}\), and an invariant coefficient of \(dw\) is a function of
\(z^m,w\).  The form is closed.

The form \(\lambda-\pi^*\alpha\) restricts to zero on \(TR\).
After shrinking, \(Y\) retracts onto \(R\), so this closed form has
zero periods and a unique holomorphic primitive
\[
 dH=\lambda-\pi^*\alpha,
 \qquad H|_R=0.
 \tag{3}
\]
Its deck average is zero, since that average has zero differential and
vanishes on \(R\).

Write the cotangent coordinates of the embedding locally as
\[
 \lambda=p(z,w)\,d(z^m)+q(z,w)\,dw.
\]
Closedness gives
\[
 q_z=m z^{m-1}p_w.
\]
Thus \(q_z(0,w)=0\).  Since the cotangent embedding is an immersion
and \(\partial_z\) is the kernel of \(d\pi\) on \(R\), it follows
that \(p_z(0,w)\ne0\).  Integrating in \(z\) and subtracting the
deck average in (2) therefore gives
\[
 H(z,w)=\frac{m}{m+1}p_z(0,w)z^{m+1}+O(z^{m+2}).
 \tag{4}
\]
The displayed leading coefficient is a unit all along \(R\).

Take the first Fourier component
\[
 H_1=\frac1m\sum_{j=0}^{m-1}\zeta^{-j}H\circ\iota^j.
 \tag{5}
\]
The division by \(m\) in (2) and (5) takes place in holomorphic
functions and forms over \(\mathbb C\).  No averaging of
characteristic-two cohomology or of its descent maps is used.
It satisfies
\[
 H_1\circ\iota=\zeta H_1,
 \qquad \operatorname{div}(H_1)=(m+1)R
 \tag{6}
\]
on a smaller tube.  More explicitly, the Fourier projection retains
exactly the exponents congruent to \(1\pmod m\), so locally
\(H_1=z^{m+1}A(z^m,w)\) with \(A\) a unit.

Local roots
\[
 u^{m+1}=H_1
 \tag{7}
\]
are transverse coordinates.  On overlaps their ratios are constant
elements of \(\mu_{m+1}\).  Also \(u\circ\iota=\zeta u\): the
quotient by \(\zeta u\) has \((m+1)\)-st power one and limiting value
one on \(R\).

Consequently \(x=u^m\) is locally a base coordinate transverse to
\(D\).  If \(J\) denotes the descended function \(H_1^m\) on \(T\),
then
\[
 x^{m+1}=J,
 \qquad \operatorname{div}(J)=(m+1)D.
 \tag{8}
\]
The local defining roots \(x\) form a finite étale torsor on the
whole tube, including \(D\).  Concretely this is the normalization
of the root equation in (8), or equivalently the torsor of local root
germs; the unnormalized equation has meeting branches along \(D\)
and is not the cover being used.

Trivialize this torsor by a finite étale cover \(T'\to T\).  On its
pulled-back cyclic block one now has global holomorphic functions
\[
 x,
 \qquad u=H_1/x,
 \qquad u^m=x,
 \qquad u^{m+1}=H_1.
 \tag{9}
\]
The quotient defining \(u\) extends across \(R\), because its divisor
there has order \((m+1)-m=1\).  In particular \(u\) is transverse
to \(R\) everywhere.

## 3. The complete phase depends on one transverse variable

Work on a connected component of the cover.  Its central curves
\(D\) and \(R\) remain compact and connected; the labeled cyclic
block has \(R\simeq D\).  Shrink the tubes and the target disks so
that
\[
 u:Y'\longrightarrow\Delta_u,
 \qquad x:T'\longrightarrow\Delta_x
 \tag{10}
\]
are proper submersions with connected fibers and \(x=u^m\).
For example, choose a relatively compact neighborhood of the central
curve on which the function is defined and has no other zero.  Its
absolute value has a positive minimum on the boundary.  A sufficiently
small inverse-image disk is then proper, and transversality on the
compact central curve excludes critical points after further shrinking.
The fibers are connected by proper smooth local triviality.

The holomorphic function \(H\) is constant on every compact connected
fiber of \(u\).  It therefore factors holomorphically:
\[
 H=h(u).
 \tag{11}
\]
Here \(h(0)=0\), its deck average is zero, and its first Fourier
component is exactly \(u^{m+1}\).  In particular
\[
 h(u)=u^{m+1}+O(u^{m+2}).
 \tag{12}
\]
This is the step that uses compactness of the entire branch component.
It makes the complete phase a one-variable function; it does not merely
identify its leading singularity with an \(A_m\) germ.

Set
\[
 p(u)=\frac{h'(u)}{m u^{m-1}}.
 \tag{13}
\]
It is holomorphic with \(p(0)=0\) and
\(p'(0)=(m+1)/m\ne0\).  Let \(U\) denote its local inverse.  The
one-variable holomorphic generating family
\[
 \Phi(x;v)=xv+h(U(v))-vU(v)^m
 \tag{14}
\]
satisfies
\[
 \Phi_v=x-U(v)^m.
 \tag{15}
\]
Indeed the terms containing \(U'(v)\) cancel by (13).  Its critical
points are \(v=p(u)\), \(u^m=x\), with critical values \(h(u)\)
and critical covectors \(p(u)\,dx\).  Moreover
\[
 \lambda=\pi^*\alpha+p(u)\,dx.
 \tag{16}
\]
Thus the actual spectral block is this one-variable family plus the
common closed form \(\alpha\).

The function
\[
 g=f-\operatorname{Re}h(u)
 \tag{17}
\]
descends to a circle-valued function on \(T'\).  Its differential is
\(\operatorname{Re}\pi^*\alpha\), so its difference under \(\iota\)
is locally constant; that difference vanishes on \(R\), where
\(\iota\) fixes every point.  Consequently it vanishes throughout
the connected tube.  This proves the descent and gives
\(dg=\operatorname{Re}\alpha\).
The descended function is smooth, and locally real analytic: on a
base polydisk choose a real primitive of \(\operatorname{Re}\alpha\).
Its pullback differs from (17) by a constant, which identifies the
descended phase with that primitive plus a constant across \(D\).

In particular, (2) does not require dividing a global integral phase
by \(m\).  The actual circle center in (17) is constructed on the
branch tube from the specified \(f\).

## 4. Relative cohomology and literal descent

Choose one sufficiently small fixed Milnor domain \(D_v\) for
\(\Phi(0;v)\) and a negative comparison sublevel \(K_-\) below
all the small critical values.  Its relative cohomology is
\[
 V=H^1(D_v,K_-;k)\simeq k^m.
\]
On a short real phase window define the actual image subsheaf
\[
 W_x(s)=\operatorname{im}\left[
 H^1(D_v,\{\operatorname{Re}\Phi(x;v)\le s\};k)
       \longrightarrow V\right],
 \qquad
 L_x(s)=W_x(s)_B+tV_B.
 \tag{18}
\]
The fixed comparison space can be taken inside all the sublevels
on the window.  The Milnor sublevel calculation in
[general_local_milnor_lattice_models.tex](general_local_milnor_lattice_models.tex)
shows that these are ordinary sheaves, including at the ramification
point, with the required free lattices and normalized microstalks.
Use their constant endpoint collars to extend with
\(L(s+1)=tL(s)\), pull back by \(x:T'\to\Delta_x\), and replace
\(s\) by \(s-g\).  This gives the prescribed whole-circle model on
the whole tube \(T'\).

The finite root-frame changes preserve this construction exactly.
Write a change of base root as
\[
 x'=\epsilon x,
 \qquad \epsilon^{m+1}=1.
\]
Since \(H_1\) is unchanged, (9) gives
\[
 u'=\epsilon^{-1}u,
 \qquad h_{\mathrm{new}}(s)=h_{\mathrm{old}}(\epsilon s).
\]
Equation (13) then gives
\[
 p_{\mathrm{new}}(s)=\epsilon^{-1}p_{\mathrm{old}}(\epsilon s).
\]
With \(v'=\epsilon^{-1}v\), the generating functions in (14) obey
the literal identity
\[
 \Phi_{\mathrm{new}}(x';v')=\Phi_{\mathrm{old}}(x;v).
 \tag{19}
\]
The center \(g\) is unchanged because \(H\) is unchanged.

Choose the finitely many Milnor domains and comparison pairs
equivariantly; multiplication by the roots of unity preserves their
ambient disks.  The maps (19) are actual isomorphisms of the pairs
in (18), so their cohomology maps satisfy the ordinary cocycle.
They descend the whole sheaf, its geometric period, and its inclusion
in the ambient \(K\)-local system.  A finite common Galois refinement
also includes the initial permutation of ramification blocks.  Those
permutations preserve \(\lambda\), the normalized primitives, and
the construction; take the direct sum over the blocks and descend.
Length-one blocks are the original graph lattices.

## 5. Finite outgoing wall data for every ramification index

For \(x\ne0\) near the center, write the critical values as
\[
 H_j(u)=h(\zeta^j u),\qquad j\in\mathbb Z/m,
 \qquad u^m=x.
\]
By (12),
\[
 H_i(u)-H_j(u)
   =(\zeta^i-\zeta^j)u^{m+1}+O(u^{m+2}).
 \tag{20}
\]
Fix \(\theta\) with \(\cos\theta>0\).  For each ordered pair the
positive carrier
\[
 H_i-H_j=e^{i\theta}a,
 \qquad a>0
 \tag{21}
\]
has finitely many outgoing analytic or Puiseux germs, with radius
strictly increasing with \(a\) sufficiently close to zero.

No three distinct vertices of a regular polygon are collinear.
Thus, for three distinct indices, the leading ratio
\[
 \frac{\zeta^i-\zeta^j}{\zeta^j-\zeta^k}
\]
is not real.  The same holds for the ratio of the two actual
differences in (20) on a sufficiently small punctured disk.  Hence
distinct noncommuting roots cannot be simultaneously positive there.
Opposite roots cannot both be positive either.  Coincident or
intersecting carriers for disjoint, commuting roots cause no issue.
Taking the finite quotient from the \(u\)-disk to the \(x\)-disk
gives a finite outgoing presentation of the punctured base tube.

The coefficients are obtained from the full relative-cohomology
space in (18).  At a point off (21), take parallel vanishing paths
from the critical values in direction \(-e^{i\theta}\) into the
negative comparison region.  They give a basis of relative thimbles
and its dual basis in \(V\).  Since the real part decreases along
these paths, this dual basis is adapted to all the original-real
sublevel groups \(W_x(s)\).

When one path passes another critical value, the elementary
Picard--Lefschetz change on the dual basis is
\[
 1+c_{ij}E_{ij},\qquad c_{ij}\in k,
 \tag{22}
\]
with its indices chosen so that the lower-height vector acquires
the higher-height vector.  Thus it preserves the decreasing
filtration.  This is also elementary in this one-variable model:
the regular Milnor fiber has \(m+1\) points, its vanishing edges
form a tree, and changing a path performs an elementary edge
change.  The coefficient is zero for disjoint edges and is the
reduction of \(\pm1\) for edges with one common endpoint.
All maps arise in the same fixed cohomology space, including its
attachment to the comparison region.

Consequently the changes around a small transverse branch circle
cancel the sheet permutation: their product with that permutation
is the identity on the actual ambient Milnor cohomology.  This
also verifies the extension at the center.  The coefficient can
be zero; one does not assign coefficient one to every candidate
root when \(m>2\).

The primary detours lie in the ramified tube and have genuine
action \(H_i-H_j\).  With arbitrary phase lifts their matrix is
\(1+c_{ij}t^{n_{ij}}E_{ij}\), where
\[
 n_{ij}=\operatorname{Re}(H_i-H_j)-h_i+h_j\in\mathbb Z.
\]
Its gain is \(a\cos\theta>0\).  In the common center frame used
in (18), the exponent is zero; integer frame changes give exactly
the displayed weights.

Finally the size estimates needed for lifting a primary to a
surface gradient tree persist for arbitrary \(m\).  Its covector
difference is comparable to \(|u|\), whereas its action is
comparable to \(|u|^{m+1}\).  The projected speed in positive
action parametrization is therefore bounded by
\[
 C a^{-1/(m+1)}.
 \tag{23}
\]
This is integrable at zero.  The same exponent results after
passing to any Galois normal coordinate \(u=z^{\ell/m}\).
Thus these primary germs have limiting endpoints on the compact
ramification curve and can serve as the finite branch seeds.

## 6. Scope of the result

The lemma constructs ordinary lattices and actual outgoing coefficient
data along an entire compact smooth branch component for every
ramification index.  It strengthens the Airy tube input in
[smooth_branch_surface_scattering_construction.md](smooth_branch_surface_scattering_construction.md).
Using it in that global curve recursion also requires replacing the
simple-fold leaf estimate there by (23) and retaining the distinct
local ramification blocks on a Galois cover.

For singular or intersecting reduced branch components, the tube
used above is absent.  The lemma therefore does not by itself resolve
the global gluing problem for an arbitrary spectral surface.
