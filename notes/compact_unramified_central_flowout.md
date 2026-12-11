# Compact central flowouts away from ramification

September 2, 2026.

At a fixed action cutoff, a supplied finite analytic source chain has
a finite proper flowout on a compact region separated from ramification.
This follows from a uniform bound on actual flow time, not merely from
analyticity of the vector field. There is, however, an additional
boundary issue. Stopping at the first exit from an arbitrary branch
collar can introduce a downstream interior boundary at a grazing exit.
The source-chain calculation in finite_contact_central_wall_response.md
does not remove this boundary.

Below is a precise affirmative lemma for absorbing flow blocks, a finite
flowout result without that hypothesis, and the obstruction to obtaining
a relative-chain contraction from the existing estimates alone.
All assertions concern a fixed central correction step away from
ramification; no global surface quantization is asserted.

## 1. The actual labels and the uniform time bound

Let \(X\) be a compact complex surface and \(Y\subset T^*X\) a smooth
embedded finite spectral variety. Let \(\Delta\subset X\) be the branch
locus and let
\[
 K\Subset X\setminus\Delta
\]
be a compact subanalytic region, with a compact unramified neighborhood.
We use analytic defining functions extending beyond the compact sets
under consideration. Choose a real analytic Hermitian metric.

Write \(P:H_1(Y,\mathbb Z)\to\mathbb C\) for integration of the Liouville
form, and retain the group
\[
 \Gamma=P(H_1(Y,\mathbb Z))+\mathbb Z,\qquad
 \operatorname{Re}\Gamma\subset\mathbb Z.                       \tag{1}
\]
The extra summand is the real circle period. Fix
\[
 \cos\theta>0,\qquad
 \Gamma\cap e^{i\theta}\mathbb R=\{0\}.                          \tag{2}
\]
Use calibrated primitives \(H_i\) and the full labels
\[
 Z_\gamma=H_i-H_j+\gamma,\qquad
 \operatorname{Im}(e^{-i\theta}Z_\gamma)=0,\qquad
 A=\operatorname{Re}(e^{-i\theta}Z_\gamma)>0.                    \tag{3}
\]
Changing primitive charts transports the label; it does not replace
it by its real part. Real energy is \(A\cos\theta\).

One may work on the covering whose points include the ordered sheet
pair and the continued charge germ. On its aligned part \(A\) is an
honest function. Condition (2) gives at most one aligned label at a
fixed ordered pair of points. It does not make all labels below a
real-action bound finite: the imaginary-period group can be dense.
The finite labels here come from the supplied finite chain, from the
bounded-homotopy-class result for tree histories, or from the bounded
continuation argument below.

For a distinct ordered pair put
\[
 a_{ij}=\|\operatorname{Re}(\xi_i-\xi_j)\|.
\]
Embeddedness and compactness give a constant \(c_K>0\), uniform over
all ordered pairs above \(K\), such that \(a_{ij}\ge c_K\).
Take the positive rotated gradient, or an analytic admissible
pseudogradient satisfying
\[
 dZ_\gamma(V_{ij})=e^{i\theta}a_{ij}^2,\qquad
 \|V_{ij}\|\le C a_{ij}.                                      \tag{4}
\]
The field is tangent to the carrier in (3). Its action-parametrized
version \(Q_{ij}=V_{ij}/a_{ij}^2\) satisfies
\[
 dA(Q_{ij})=1,\qquad \|Q_{ij}\|\le C/c_K.                       \tag{5}
\]
Consequently a segment that remains above \(K\) and has action in
\([a_0,M]\) has ordinary flow time at most
\[
 T_K=(M-a_0)/c_K^2                                             \tag{6}
\]
and base length at most \(C(M-a_0)/c_K\). The differential of the
inverse unramified projection is bounded on a compact neighborhood
of \(K\), so its two source lifts also have uniformly bounded length.

Starting from finitely many compact labelled source pieces, these
length bounds allow only finitely many continued relative path
classes on a finite good cover. Indeed, subdivide each path into
pieces shorter than a Lebesgue number, replace each by a path in a
simply connected cover member, and retain its finite word of
members and intersection components. This also proves finite
continuation labels for a supplied finite source without assuming
that every source coefficient was originally defined by tree counting.

## 2. Finite proper flowouts on an arbitrary compact cut region

Here is the compactness statement that does follow without any
assumption on the direction of the collar boundary.

**Finite-flowout lemma.** Let \(D\) be a compact subanalytic part of a
labelled smooth carrier, separated from ramification, with
\(a_0\le A\le M\). Let \(J\) be a compact finite subanalytic source
chain in \(D\), with flat coefficients in a finite local coefficient
system. Define its survivor flowout by
\[
 {\cal T}_J=
 \{(p,u):p\in\operatorname{supp}J,\ 0\le u\le M-A(p),\
       \phi_v(p)\in D\text{ for }0\le v\le u\},                \tag{7}
\]
where \(\phi\) is the action-parametrized flow. Then \({\cal T}_J\)
is compact subanalytic, its endpoint map
\[
 (p,u)\longmapsto\phi_u(p)                                    \tag{8}
\]
is proper and subanalytic, and its image has a finite subanalytic
stratification. Its top-dimensional pushforward is a finite
constructible chain. For a two-dimensional \(J\), this is a
three-chain on the carrier.

**Proof.** Compactness and (5) give a common small time \(\delta>0\)
such that the analytic flow exists on a neighborhood of every point
of \(D\) for \(|u|\le2\delta\), within the unramified buffer.
The time bound requires at most
\(\lceil(M-a_0)/\delta\rceil+1\) such steps.

For a single step, staying in \(D\) is the condition
\(\phi_v(p)\in D\) for every \(v\) in a compact interval.
It is subanalytic: its failure is a relatively compact projection
of the subanalytic condition \(\phi_v(p)\notin D\); take the
complement. All flow maps used in this assertion are analytic on
neighborhoods of fixed compact domains. A finite list of intermediate
points records the successive steps. The equations for the steps,
their survivor conditions, and the last partial step are a finite
subanalytic system. Projection gives (7) and the graph of (8).
The trace condition is closed, so the domain is compact.

Proper pushforward and a finite stratification give the last
assertion. Flat coefficients are transported along the recorded
trajectories; local trivializations give the same construction on
overlaps. \(\square\)

The subanalytic facts used here are relatively compact projection,
the complement theorem, and finiteness of fibers/components in
compact subanalytic families; see
[Bierstone--Milman, Section 3, especially Theorems 3.10 and 3.14](https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf).
No assertion about an analytic flow over an unbounded time interval
is being made.

There is a limitation to this lemma: the boundary of (7) can have
faces whose image is in the interior of \(D\), even when the source
is a cycle. Those are exhibited in Section 4. Properness makes their
pushforward well-defined; it does not make them vanish.

## 3. A relative contraction with an absorbing exit

The required clean boundary formula does hold under an explicit
additional hypothesis.

Let \(D\) be as above, and let \(E\) be its allowed exit set, including
the terminal action face and any absorbing branch-collar faces.
Assume there is a continuous subanalytic exit time
\(\tau:D\to[0,M-a_0]\) such that
\[
 H(p,s)=\phi_{s\tau(p)}(p),\qquad 0\le s\le1,                  \tag{9}
\]
is defined within \(D\), satisfies \(H(D,1)\subset E\), and preserves
\(E\) for every \(s\). The flow maps in (9) must be analytic on
neighborhoods of finitely many compact pieces as in Section 2.

These hypotheses hold, for example, for a compact flow block with
transverse entrance and exit faces and invariant lateral faces,
where every trajectory reaches the exit. In action coordinates it
has the form
\[
 D=\{(a,\sigma):a_-(\sigma)\le a\le a_+(\sigma),\
                         \sigma\in\Sigma\},\quad Q=\partial_a,
 \quad \tau=a_+(\sigma)-a,                                    \tag{10}
\]
and \(E\) is the upper face together with any lateral boundary
regarded as relative. The lower entrance is not silently treated
as an absorbing exit.

**Relative central-flow lemma.** Under (9), proper flowout defines a
chain homotopy on finite subanalytic chains with flat coefficients:
\[
 \partial K+K\partial=\operatorname{id}+H_{1*}
 \quad\text{over }\mathbb F_2.                                \tag{11}
\]
It preserves the relative chain complex for \((D,E)\). Thus every
relative two-cycle \(C\) has a finite constructible three-chain
\(W=KC\) with
\[
 \partial W=C\pmod{E}.                                      \tag{12}
\]
The formula holds at arbitrary finite source tangencies and at their
higher strata. No caustic of the proper flowout contributes an
additional boundary.

**Proof.** Apply the ordinary prism boundary formula to (9), using
parallel transport in the coefficient system. After a finite
subanalytic subdivision this is a proper chain pushforward. A proper
pushforward commutes with boundary; its critical-value set is not an
additional boundary face. Because (9) preserves \(E\), the formula
descends to relative chains, and \(H_{1*}\) is zero there.
This proves (11)--(12). \(\square\)

This proof does not require the source to be transverse to \(Q\).
For a smooth source hypersurface in the three-dimensional carrier,
its generic local multiplicity is the mod-two degree of the
flowout map. Finite even contacts cancel and finite odd contacts
contribute one, as in the local finite-contact note.

At one central stage \(A_n=G^n/G^{n+1}\), use the associated flat
coefficient system for any degree-zero monodromy. Applying (11)
coefficientwise gives the correct codimension-three boundary
identity on the real four-dimensional base. In particular, if the
codimension-two source chains cancel along their one-dimensional
boundaries, their flowouts have no uncancelled propagated boundary
there. A separately chosen exit map for each chart is not enough:
either use one global \(H\), or retain the full incoming and outgoing
chain data on common faces when assembling flow blocks.

For an actual finite lower-order wall presentation, closedness of
the central source is the usual group-theoretic boundary identity.
On a small two-sphere linking a codimension-three stratum, the
product of its transported meridian defects is the identity.
At the central order this says that their sum is zero. If all the
defects have the stated aligned action labels, the identity splits
by those labels; (2) excludes two different aligned labels for one
ordered endpoint pair. This verifies closedness of a supplied
central source, not the existence of the relative contraction (9).

## 4. The first-exit shadow, in an unramified holomorphic model

Use complex coordinates \((z,w)\), with \(z=x+iy\) and
\(w=\sigma+ib\). Take two graph primitives
\[
 S_1=e^{i\theta}(z+2),\qquad S_2=0,
\]
where \(0<|\theta|<\pi/2\). Locally there are no Liouville periods,
so \(\Gamma=\mathbb Z\) and (2) holds. The positive carrier is
\[
 y=0,\qquad A=x+2>0,\qquad Q=\partial_x.
\]
There is no ramification, no vanishing gradient, and no long flow time.

Cut a compact portion of this carrier by
\[
 D=\{x^2+\sigma\ge0\},
\]
also imposing \(-1\le x\le1\), \(|\sigma|\le\epsilon<1\), and
bounded \(b\). Start from the rectangle \(x=-1\).
For \(\sigma<0\), a trajectory exits at
\(x=-\sqrt{-\sigma}\) and re-enters at \(x=\sqrt{-\sigma}\).
For \(\sigma\ge0\), it stays in \(D\).

Ignoring the outer rectangle faces, the survivor flowout has support
\[
 \{\sigma\ge0,\ -1\le x\le1\}
 \ \cup\
 \{\sigma<0,\ -1\le x\le-\sqrt{-\sigma}\}.                    \tag{13}
\]
Its boundary includes the face
\[
 \{\sigma=0,\ 0<x<1\}.                                      \tag{14}
\]
This face lies in the interior of \(D\), since \(x^2+\sigma>0\).
It is the downstream image of the grazing contact at
\(x=\sigma=0\). Thus the survivor chain does not satisfy
\(\partial W=\text{source}+\text{exit}\) relative to \(\partial D\).
The interior face (14) must also be retained.

If the portions after re-entry are included, they contribute another
copy of (14), which cancels mod two. They also bring new incoming
boundary on \(x=\sqrt{-\sigma}\). Whether its coefficient is the one
supplied by a branch model is additional gluing data.

This is different from a finite tangency of the source inside a
fixed flow box. There the parameter domain has only its source,
exit, and prescribed lateral faces. Here the survivor condition
creates a new face in that domain. The proper-degree argument
correctly retains, rather than removes, that face.

More generally, an interior boundary of a survivor domain must come
from an earlier boundary contact: if the preceding compact trajectory
were contained in the interior, survival would persist on a
neighborhood of its initial point. Such an earlier contact cannot
be a transverse crossing for a surviving trajectory, so it occurs
on a grazing boundary stratum. Section 2 makes these propagated
strata finite subanalytic at the fixed cutoff, but does not supply
their cancellation.

## 5. Why a whole fixed-time flow is not automatically a remedy

For a complete extended field the full homotopy always satisfies
\[
 \partial K_T C=C+\phi_{T*}C+K_T\partial C.                    \tag{15}
\]
To obtain (12), its terminal chain must be in the allowed exit set,
and the homotopy must respect the relative boundary data.
Multiplying the field by a smooth cutoff inside a branch collar
does not imply either property. A trajectory can spend an arbitrarily
long time in the collar before returning, despite the uniform bound
on each uninterrupted segment outside the collar.

There is a topological obstruction to claiming that the estimates
alone give such a remedy. It can already be seen without any period
issue. Let \(N=S^1\times S^2\), and take the real analytic Morse
function
\[
 u(t,p)=\cos t+c\,p_3,\qquad c>0.
\]
Its four critical points can be enclosed in one embedded ball:
join them by an embedded finite tree and take a regular neighborhood.
Choose the ball with smooth boundary, or approximate that boundary
analytically without crossing a critical point. Put
\[
 D=N\setminus\operatorname{int}B,\qquad E=\partial D.
\]
Then \(du\ne0\) on \(D\), and
\(\|\nabla u\|\ge c_D>0\). After adding a constant, the action is
positive and bounded. Every uninterrupted positive-gradient segment
in \(D\) exits in uniformly bounded time. Nevertheless
\[
 H_2(D;\mathbb F_2)\longrightarrow H_2(D,E;\mathbb F_2)
\]
is an isomorphism between one-dimensional vector spaces.
Indeed removing a ball preserves \(H_2(N)\), and in the long exact
sequence the boundary sphere maps to zero in \(H_2(D)\), while
\(H_1(E)=0\).

A closed two-cycle representing the generator cannot be the boundary
of a relative three-chain. No collection of first-exit shadow
corrections can contract this class while using only \(E\) as the
allowed boundary. Likewise no finite-time homotopy of the ambient
closed manifold can send that cycle into the ball: doing so would
annihilate its nonzero class in \(H_2(N;\mathbb F_2)\).

This is a counterexample to the asserted implication from a
nonvanishing gradient, bounded action, and finite homotopy data to a
relative-chain contraction. It is not asserted to be a carrier of
the given projective spectral surface. Additional spectral geometry
could force the relevant classes to vanish, but the established
length and localization estimates do not say this.

For a supplied central source the exact obstruction is
\[
 [C]\in H_2(D,E;\mathcal A_n),                                \tag{16}
\]
with the actual local coefficient system. Closedness at
codimension-three joints is necessary for (16) to be defined; it
does not make (16) zero. Incoming branch-collar chains change the
relative problem and must be included before this class is computed.

## 6. What can now be concluded, and what still needs proof

The following inputs are available on a fixed compact unramified cut:

* A uniform nonzero pair-covector bound and hence a uniform actual-time
  bound for uninterrupted flow segments.
* Finitely many continued charge labels for a supplied finite source.
  For positive-tree histories, the stronger previously proved
  bounded-homotopy-class theorem also gives this input.
* Finite proper subanalytic survivor flowout chains, including their
  grazing-boundary shadows.
* Exact proper-pushforward boundary identities and, for an actual
  central defect presentation, the codimension-three closedness
  identity.

What has not followed is an absorbing exit system, or compatible
incoming branch data that cancels all the shadows and makes (16)
vanish. Choosing a generic angle removes aligned period cycles;
it does not force an arbitrary branch-collar boundary to be flow
convex. Nor is a bound on the number of global path classes a proof
of this relative boundary assertion.

There is a finite alternative to guessing an infinite repair.
Triangulate the finitely many compact labelled carriers and their
specified boundary data. At the central step, finding a
constructible correction is exactly the finite chain equation
\(\partial W=C\) with those boundary conditions, in the supplied
finite coefficient system. When (16) vanishes, this produces a
finite correction by linear algebra. As a three-chain on each
positive carrier, \(W\) is precisely a constructible central wall
multiplicity; its boundary cancels the source defect. This does
not prove the required vanishing or identify the incoming chains
that ramification must supply.

Thus the analytic-flow problem away from ramification is finite
at every fixed cutoff. The remaining issue is compatible relative
boundary data, not an unjustified assertion that arbitrary
unbounded analytic flowouts are subanalytic.
