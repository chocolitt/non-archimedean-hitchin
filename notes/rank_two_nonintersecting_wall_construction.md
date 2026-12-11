# A global rank-two construction by nonintersecting walls

September 1, 2026.

This note treats the degree-two case of the global construction. It
uses ordinary sublevel cohomology for the Airy polynomial, transport
of rank-one local systems, and completion of finite wall presentations.
It does not settle the higher-rank scattering problem.

## 1. Statement and the period convention

Let \(X\) be a smooth connected projective complex surface and let
\(\pi:Y\hookrightarrow T^*X\to X\) be a smooth connected embedded
finite holomorphic Lagrangian of degree two. Let \(\lambda\) be its
Liouville form. Assume a circle-valued primitive is given:

\[
 f:Y\longrightarrow\mathbf R/\mathbf Z,
 \qquad df=\operatorname{Re}\lambda.
\]

Put \(k=\mathbf F_2\), \(B=k[[t]]\), and \(K=k((t))\).

**Theorem.** There is an ordinary rank-two \(K\)-local system
\(E\) on \(X\times S^1\) and a subsheaf of \(B\)-modules
\(F\subset E\) whose stalks are free rank-two \(B\)-lattices.
Its nonzero singular support is the positive conification of

\[
 y\longmapsto (\pi(y),f(y);-\operatorname{Re}\xi_y,1),
 \qquad \xi_y\in T^*_{\pi(y)}X,
\]

and its microlocal rank-one sheaf is \(k_Y\). In the real-time
cover convention used in the local Milnor notes, the period is

\[
 F(s+1)=tF(s).
 \tag{1}
\]

Here (1) fixes the convention: ordinary parallel transport around
the circle in the direction of increasing \(s\) is \(t^{-1}\).
The geometric period map is \(t\). These two maps should not be
identified. Labeling the opposite circle generator gives holonomy
\(t\) instead.

The étale case is the elementary direct sum of the two sheet lattices
with their permutation transport. We prove the ramified case below.

## 2. The antisymmetric form and the branch neighborhood

Let \(\iota\) be the deck involution and put

\[
 \eta=\lambda-\iota^*\lambda.
 \tag{2}
\]

No division by two is used in the period condition. Let
\(\Gamma_\lambda\subset\mathbf C\) be the group of all integral
periods of \(\lambda\). Choose

\[
 \cos\theta>0,\qquad
 \Gamma_\lambda\cap e^{i\theta}\mathbf R=\{0\}.
 \tag{3}
\]

This is possible because the period group is countable.

The branch divisor \(D\subset X\) and ramification divisor
\(R\subset Y\) are smooth, with disjoint smooth connected
components. Indeed, locally a flat double cover has equation
\(u^2=b(x,w)\), and smoothness of its total space forces
\(db\ne0\) along \(b=0\).

The zero set of \(\eta\) is exactly \(R\), with transverse
vanishing order two. Away from \(R\), this follows because
\(d\pi\) is invertible and the two embedded spectral covectors
are different. Near \(R\) write \(\pi(u,w)=(u^2,w)\).
Subtracting the invariant part of \(\lambda\), the spectral
covector is \(u(A\,dx+B\,dw)\). Closedness implies
\(B(0,w)=0\), and the embedding implies \(A(0,w)\ne0\).
Consequently

\[
 \eta=u^2\bigl(4A\,du+2uC\,dw\bigr),
 \qquad A|_R\ne0.
 \tag{4}
\]

On an invariant tubular neighborhood of each connected component
\(R_a\), the form \(\eta\) has a single-valued holomorphic
primitive \(H_a\), normalized to vanish on \(R_a\). The tube
retracts onto \(R_a\), and \(\eta\) restricts to zero there,
so all its periods on the tube vanish. Path integration gives the
holomorphic primitive. It satisfies

\[
 dH_a=\eta,
 \qquad H_a\circ\iota=-H_a,
 \qquad \operatorname{div}(H_a)=3R_a
 \tag{5}
\]

on a smaller tube. In particular \(N_{R_a/Y}^{\otimes3}\simeq
\mathcal O_{R_a}\), and \(R_a^2=0\).

The tube can be chosen so that \(H_a\) is proper over a small
disk. Choose a relatively compact tubular neighborhood whose
boundary is disjoint from \(R_a\) and contained in the domain
where the zero divisor in (5) is exactly \(3R_a\). The modulus
of \(H_a\) has a positive minimum on that compact boundary.
For \(\varepsilon_0\) below the minimum, the component of
\(\{|H_a|<\varepsilon_0\}\) containing \(R_a\) is contained
in the tube, and its map to the \(\varepsilon_0\)-disk is proper.
Choose the initial cross-section radius
\(0<\varepsilon<\varepsilon_0\).  Its nonzero level sets are compact. This is
the only local properness fact needed for the flow construction.

**Optional fibration check.** The Albanese and Hodge-index lemma in
[smooth_branch_fibration.tex](smooth_branch_fibration.tex) also gives
\(h:Y\to C\) with connected fibers and \(\eta=h^*\nu\),
where \(C\) is a smooth projective curve. Every ramification
component supports an entire multiple fiber. In action parameter,
\(\nu(dh/dA)=-e^{i\theta}\), independently of the point of a
fiber. Thus the walls may also be viewed as inverse images of
flow rays on \(C\) starting at the marked ramification-fiber
values. The construction below does not use this
global fibration.

## 3. Positive flowouts are proper at bounded action

Choose an \(\iota\)-invariant real analytic Hermitian metric on
\(Y\), for example the average of an induced projective metric
and its pullback. Put

\[
 Z=-[\operatorname{Re}(e^{-i\theta}\eta)]^\sharp,
 \qquad a=\|\operatorname{Re}(e^{-i\theta}\eta)\|.
\]

Here \(\sharp\) denotes metric duality. Equivalently, \(Z\) is
the negative gradient of the rotated real part of a local primitive.
The vector field is globally defined by the closed form. Hermitian orthogonality
gives

\[
 \eta(Z)=-e^{i\theta}a^2,\qquad
 \|Z\|=a,\qquad \iota_*Z=-Z.
 \tag{7}
\]

Start the outgoing flow at each compact cross-section
\(H_a=-\varepsilon e^{i\theta}\), counting its initial action
as \(\varepsilon\). The local negative rays together with their
forward continuations form the positive flowout \(\mathcal W\).
The local backward trajectories tend to \(R_a\). One way to see
this is that \(H_a\) increases to zero under backward flow in
the proper tube; the gradient estimate below gives finite
remaining length and a unique limiting point.

We need the corresponding assertion for a potentially long forward
trajectory. If its total action \(\int a^2d\tau\) is finite,
then \(a\to0\): the function \(a^2\) has uniformly bounded
derivative along the smooth vector field on compact \(Y\), and
is integrable. Hence the trajectory eventually lies near one
component of \(R\). On that tube its primitive tends to zero.
The local orders in (4)--(5) give, uniformly near the compact
ramification component, constants \(c>0\) and \(\beta=2/3\) with

\[
 a\ge c\left|\operatorname{Re}(e^{-i\theta}H_a)\right|^\beta.
\]

If the limiting action is \(A_*\), the remaining length is
bounded by

\[
 c^{-1}\int_A^{A_*}(A_*-s)^{-\beta}\,ds.
 \tag{8}
\]

It tends to zero. Thus the trajectory converges to a single point
of \(R\), not merely to that divisor as a set. The corresponding
backward estimate on the initial tube is uniform and has bound
\(C A^{1/3}\). In particular the initial paths, including their
endpoints on \(R\), depend continuously on their cross-section
parameters.

But a nonconstant trajectory \(\gamma\) from \(R\) to \(R\)
would contradict (3). Its endpoints are fixed by \(\iota\), so
\(\gamma-\iota\gamma\) is an integral cycle and

\[
 \int_{\gamma-\iota\gamma}\lambda
       =\int_\gamma\eta=-e^{i\theta}A\ne0.
 \tag{9}
\]

The finite-length conclusion just proved makes this a legitimate
rectifiable cycle, and integration of the closed form agrees with
its integral homology class. Therefore every outgoing trajectory
continues for arbitrarily large action.

Use action as parameter, so the velocity is \(Z/a^2\) away from
\(R\). It is a smooth vector field there. For every finite
\(A_0\), its flow from the compact initial cross-sections is
defined throughout \([\varepsilon,A_0]\). Smooth dependence on
initial conditions makes its image compact and disjoint from
\(R\). Including the initial proper tubes proves that
\(\mathcal W_{\le A_0}\) is compact, and that remote bounded-action
walls avoid a neighborhood of \(R\).

The flowout map is injective. If two outgoing paths from \(R\)
reach the same point with unequal actions, subtract them and close
by their involution images; (9) gives a forbidden nonzero period.
If their actions agree, uniqueness of the action-normalized flow
identifies their initial cross-section points. Its differential is
injective because the flow direction is transverse to the initial
complex level set. Hence finite truncations are embedded away from
their initial ramification boundary.

There are no involution overlaps. If \(y\) and \(\iota y\)
both belong to \(\mathcal W\), concatenate a positive path to
\(y\) with the negative of the involution of a positive path to
\(\iota y\). This gives a path between ramification points with
action equal to the positive sum of the two actions. Equation (9)
again contradicts (3). Thus \(\pi\) is injective on
\(\mathcal W\setminus R\).

Consequently the projected walls have no intersections outside
\(D\). For each fixed action cutoff, a sufficiently small
neighborhood of \(D\) contains only the three initial Airy
half-walls in each transverse chart of that finite presentation;
normal \(\mu_3\)-holonomy may permute these half-walls globally.
The full recurrent network
may have remote walls arbitrarily near \(D\).
Recurrence is possible, but any accumulating return with unbounded
history has action tending to infinity. Each finite truncation is
subanalytic: its initial part is a proper inverse image of a ray
under \(H_a\), and its remaining part is the analytic flow image
of a compact cross-section over a compact action interval. In
particular it has a finite stratification.

## 4. The source line and the wall maps

Choose local real lifts \(h_a\) of \(f\) on \(Y\). Define a
rank-one \(K\)-local system \(A\) by local frames with the rule

\[
 e_a=t^{h_a-h_b}e_b
 \quad\text{on overlaps},\qquad h_a-h_b\in\mathbf Z.
 \tag{10}
\]

This is an honest cocycle. Over an unramified base open the naïve
ambient space is the direct sum of its two sheet lines. The strict
sheet lattice on the real-time cover is

\[
 L^0_s=\bigoplus_{i=1}^2
             t^{\lfloor s-h_i\rfloor+1}Be_i.
 \tag{11}
\]

Equations (10)--(11) are invariant under changes of the real lifts.
They also specify the circle convention (1), without assigning an
ambiguous sign to a monodromy character.

An outgoing path \(\gamma\) from \(R\) to \(y\) has
\(\int_\gamma\eta=-e^{i\theta}A\). Its detour

\[
 \delta=-\gamma+\iota\gamma:y\longrightarrow\iota y
\]

has \(\lambda\)-action \(e^{i\theta}A\). Let its target and
source sheet labels be \(i,j\), respectively. Parallel transport
of (10) along this detour has matrix

\[
 T_\delta=t^n E_{ij},\qquad
 n=A\cos\theta-h_i+h_j\in\mathbf Z.
 \tag{12}
\]

Integrality follows from \(df=\operatorname{Re}\lambda\).
The exponent transforms correctly under (10), so this is a
well-defined flat homomorphism along the wall. The detours vary
continuously with its points. Different choices of fiber transport
give the same map: their detours have the same \(\lambda\)-integral,
and the character (10) is trivial on a loop with zero real
\(\lambda\)-period.

The wall automorphism is

\[
 U_\delta=I+T_\delta.
 \tag{13}
\]

Since \(i\ne j\), \(T_\delta^2=0\) and \(U_\delta^{-1}=U_\delta\)
over \(k\). Its gain in the additive sheet norm is
\(n+h_i-h_j=A\cos\theta>0\). The elementary floor inequality
therefore shows that (13) preserves (11) at every time and induces
the identity on its active microlocal quotients. Strict positivity
gives a collar of the wall on which the same constant homomorphism
preserves the entire sheaf. Its coorientation is supplied by the
rotated imaginary difference form; over \(k\) crossing in the
opposite direction uses the same inverse matrix.

The coefficient is one. It is the elementary Airy Picard--Lefschetz
coefficient, as verified below; subsequent walls are continuations
of these initial walls. There are no joints at which a new
coefficient must be prescribed.

## 5. An actual Airy lattice around the whole branch divisor

The local Airy object glues around an entire component of \(D\),
not only at one point. On the tube in §2 choose local roots

\[
 u^3=3H_a/4,\qquad z=u^2.
 \tag{14}
\]

The function \(u\) is a transverse holomorphic coordinate on
\(Y\), \(\iota u=-u\), and \(z\) is a transverse base coordinate.
On overlaps the choices differ by
\(u' =\zeta u\), \(z'=\zeta^2z\), with
\(\zeta^3=1\). The ratios are locally constant. If
\(\alpha\) is the invariant trace half of \(\lambda\), then

\[
 \lambda=\pi^*\alpha+u\,dz.
\]

The circle-valued function
\(f-\operatorname{Re}(H_a)/2\) is invariant under \(\iota\)
and descends to a function \(g\) on the base tube, with
\(dg=\operatorname{Re}\alpha\).

Use the auxiliary line with coordinate \(v\) and transition
\(v'=\zeta v\). The polynomial

\[
 P_z(v)=zv-v^3/3
 \tag{15}
\]

is preserved exactly by these transitions. Its critical points are
\(v=\pm u\), and its critical values are \(\pm H_a/2\).
Thus adding the real center \(g\) gives exactly the two prescribed
critical phases.

Take a fixed small auxiliary disk bundle and its three negative
ends, with a comparison level outside the small cluster of critical
values. The ordinary relative cohomology is

\[
 V=k^3/k(1,1,1),\qquad
 W_z(s)=H^1(D_v,\{\operatorname{Re}P_z\le s\};k)\subset V.
\]

On one short phase window set \(L_z(s)=W_z(s)_B+tV_B\), use
the constant comparison collars, and extend by (1), translating
the time variable by the circle center \(g\). This is the actual
local Milnor lattice of
[local_thimble_descent_checks.md](local_thimble_descent_checks.md).
Changes of the roots in (14) act by actual changes of variable
preserving (15) and its negative ends. They induce literal
cohomology maps, with the ordinary triple-overlap cocycle. The
\(\mu_3\) holonomy of the normal bundle permutes the three ends
and acts on their rank-two reduced cohomology. Integer changes of
the center lift act by (10). This constructs an ordinary lattice
sheaf \(L_D\) on a neighborhood of the entire branch divisor.

Its unramified sheet bases are the dual cohomology bases associated
to parallel vanishing paths of angle \(\theta\) to the negative comparison region.
Their real parts decrease because \(\cos\theta>0\), so the
bases are adapted to the original-real sublevel filtration.
Changing a path across the other critical value gives exactly
\(I+E_{ij}\) in characteristic two on these dual bases: the lower-height
basis vector acquires the higher-height vector, which fixes the
decreasing filtration. Along the three initial
half-walls these are (13), with detours lying in the tube and the
weights prescribed by (12). The three changes cancel the ordinary
sheet exchange around the branch. Equivalently, they are changes
of basis in the fixed cohomology space \(V\), whose ambient
monodromy around a small transverse disk is trivial.

Hence \(L_D\) is identified on its punctured neighborhood with
the sheet lattice cut and reglued by the initial wall maps. This
identification is compatible with the actual root-coordinate
changes (14), so it includes motion along the branch divisor.
No comparison between unrelated generating families is invoked.

## 6. Finite-order sheaves and flatness

Choose increasing finite action cutoffs \(A_N\) with
\(A_N\cos\theta>N+2\). Use a finite local phase-framed cover of
the compact base, with the two phase lifts in a window of width
less than one; near the branch use the Airy comparison frames.
On a sufficiently small collar of an action cutoff the gain is
greater than \(N+1\). Formula (12) then gives \(n\geq N+1\)
in each normalized sheet frame. The Airy thimble changes are
over \(k\), and the integral low-wall gauges used in §7 do not
lower valuations.

Thus the cutoffs and the discarded portions are chosen to have
matrices in the stronger uniform group
\[
 1+t^{N+1}\operatorname{End}_B(V_B).
\]
By [dense_wall_completion_lemma.md](dense_wall_completion_lemma.md),
their images are identity in the exact constant group
\(\overline C_N\) acting on the whole fixed local model
\(L/t^NL\). Merely acting trivially on one collar's local flag
would not suffice for this constant-group assertion.
In particular the transition is identity on
\(L^0/t^NL^0\) near every terminal cutoff.

The retained network is compact and has finitely many strata.
Outside \(D\) it consists of disjoint embedded hypersurfaces.
Cut the naïve quotient of (11) along these hypersurfaces and reglue
by (13). Each map is an automorphism of the local sheaf on a full
collar. Thus this is ordinary sheaf descent, with no extra singular
support along an artificial interface. A truncation end introduces
no terminal-wall holonomy because its transition is the identity
on an open collar.

Near \(D\), the compactness result in §3 allows the neighborhood
to be shrunk so that the finite retained network has only its three
initial half-walls. Use \(L_D/t^NL_D\) there and the identification
in §5 on the overlap. The outcome is an ordinary finite-rank
\(B/t^N\)-sheaf \(F_N\) on \(X\times S^1\). Choose these branch
neighborhoods nested as \(N\) increases, all inside the fixed
Airy tube; bounded-action compactness permits that choice.

Here is the flatness assertion needed in the completion lemma.
Away from \(D\), a small disk crossing one retained wall has
one transition and its inverse. There are no wall intersections
at which an additional relation is needed. At a terminal cutoff
the transition is locally identity. Around \(D\), the whole
initial presentation is an actual Airy cohomology object, so its
meridian relation holds and it extends across the divisor.
Therefore the finite presentation is a local system of transport
torsors after a local model has been fixed. In particular its
transport around every contractible loop in a small ball is
identity. This is stronger than merely observing that individual
wall matrices commute: flatness includes both the terminal points
and the ramification divisor.

Increasing \(N\) retains additional portions only where their
reductions at the previous order were already identity. The same
detour maps and the same Airy identifications are used throughout.
Thus the sheaves have compatible identifications

\[
 F_{N+1}\otimes_{B/t^{N+1}}B/t^N\simeq F_N.
 \tag{16}
\]

## 7. Completion on fixed neighborhoods

Spatial accumulation of walls does not require shrinking a
neighborhood for each \(N\). Fix a point of \(X\). Choose a
low-action cutoff not passing through that point, and then shrink
away from its terminal sets. Absorb this finite low-action network
into a local model \(L\): away from \(D\), a sufficiently small
ball meets at most one of its wall branches, which can be removed
by its constant gauge; at \(D\), use the Airy object \(L_D\).
The low-action presentation is therefore an actual local lattice
sheaf on a fixed ball, with no artificial \(B\)-level terminal
wall in that ball.

In its fixed comparison frame the remaining sufficiently high-action
maps lie in the constant automorphism group

\[
 C^1=1+t\operatorname{End}_B(V_B).
\]

The cutoff and frame can be chosen without a circular valuation
condition. Away from the branch choose the two phase lifts in a
window of width less than one, after shrinking. Every positive-gain
root map then has nonnegative matrix exponent; a low wall gauge
and its inverse lie in \(\operatorname{GL}_2(B)\). At the branch
the Airy thimble changes lie in \(\operatorname{GL}_2(k)\).
Thus these earlier changes do not lower matrix valuations. Choose
the cutoff large enough compared with the bounded phase width;
the gain formula (12) then puts all remaining maps in \(C^1\).

The valuation bound is uniform on this fixed ball. For each \(N\),
use the exact constant image group
\[
 \overline C_N=
 \operatorname{im}\bigl(C^1\longrightarrow
                \operatorname{Aut}_B(L/t^NL)\bigr).
\]
Construct \(P_N\) by cutting the constant \(\overline C_N\)-torsor
along the finite tail walls in the ball and gluing by their
constant images in this group. Constancy here follows from flat
detour transport in the fixed comparison frames; a tail does not
cross an absorbed low wall. There are no tail intersections.
At a terminal cutoff its label is identity in \(\overline C_N\),
by the stronger choice in §6, so the torsor extends across the
cutoff. At the branch, the finite-action remote tails avoid a
smaller neighborhood. Use the trivial torsor there, after the
Airy model has been fixed. These gluing rules construct a
locally constant torsor on the entire ball, including its branch
strata. The associated twist of \(L/t^NL\) is precisely the
restriction of \(F_N\).

The same construction gives equivariant maps
\(P_{N+1}\to P_N\) for the surjections
\(\overline C_{N+1}\to\overline C_N\): use a common refinement of
the two finite wall stratifications and reduce every label.
Additional wall portions reduce to identity, and the trivial
branch-neighborhood identifications agree. Thus
\[
 P_{N+1}\times^{\overline C_{N+1}}\overline C_N
       \simeq P_N.
\]
If the fixed low-action cutoff exceeds some initial \(A_N\),
start this comparison at the first \(N\) beyond it; removing
finitely many initial orders does not change the inverse limit.
This verifies the precise torsor and reduction hypotheses of the
completion lemma, rather than only flatness on the complement of
the branch divisor.

Apply the completion lemma cited above. Compatible trivializations
of these finite torsors identify the completed sheaf on the fixed
ball with \(L\). Thus the compatible global system (16) produces
an ordinary \(B\)-sheaf \(F\), locally isomorphic to the sheet
or Airy lattice. This use of compatible trivializations avoids an
unjustified interchange of arbitrary stalks and inverse limits.

The local models have free rank-two \(B\)-stalks, and their
localizations are ordinary constant rank-two \(K\)-sheaves.
Hence \(E=F[1/t]\) is a rank-two \(K\)-local system and
\(F\hookrightarrow E\) is an inclusion of sheaves. The local
singular-support and microlocal statements are those of the graph
and Airy models. Wall maps of strictly positive gain act trivially
on the normalized microlocal quotients. Over \(\mathbf F_2\)
a rank-one local system has no nontrivial scalar monodromy, so
these quotients give \(k_Y\). The period (1) is preserved at
every stage. This proves the theorem.

The step special to rank two is the absence of wall intersections
and the literal global cubic model around the branch divisor.
For higher rank, finite wall geometry alone does not supply the
joint coefficients or their compatibility with changes of Milnor
charts.
