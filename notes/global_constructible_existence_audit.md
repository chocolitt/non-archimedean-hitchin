# Global constructible existence: the exact target and available theorems

September 1, 2026.

This audit did not find an existing constructible existence theorem that
supplies the required sheaf for every compact smooth holomorphic spectral
surface with integral real Liouville periods. The strongest applicable
general constructible machinery constructs quantizations from a sheaf-theoretic
bounding cochain. Neither holomorphicity nor the generic-angle disc
argument is stated there to supply that cochain. This is a statement about
the checked theorems, not a claim that the requested construction is
impossible.

## 1. The target that a theorem must supply

Write \(M=X_{\mathbb R}\), \(k=\mathbb F_2\), and
\(\phi:Y\to\mathbb R/\mathbb Z\), with
\(d\phi=\operatorname{Re}\lambda|_Y\). We require an actual sheaf
complex on \(N=M\times S^1\), with

\[
SS(F)\setminus0=\widehat Y_\phi
 =\{(x,\phi(y);-\tau\operatorname{Re}\xi_y,\tau):
             y=(x,\xi_y)\in Y,\ \tau>0\},
\qquad \mu F=k_Y.
\tag{1}
\]

The preferred form is a \(k[[t]]\)-lattice sheaf whose localization is a
finite-rank \(k((t))\)-local system. Its microstalk is killed by \(t\),
and \(t\) must equal geometric full-period continuation. Ordinary
\(k\)-stalks of such a lattice are infinite-dimensional. Thus (1) does
not demand finite-dimensional constructibility over \(k\).

An object of the stack of microsheaves along \(\widehat Y_\phi\) gives
only the prescribed local Morse data. A Novikov-field local system on
\(M\) forgets the filtration in the phase variable. Neither description
alone supplies (1).

## 2. The strongest direct sheaf construction presently verified

[Ike–Kuwagaki, *Microlocal categories over Novikov rings*, v3,
Proposition 6.10 and Theorem 6.40](https://arxiv.org/html/2307.01561v3)
provide two stages. A brane has a quantization for sufficiently small
action range. For arbitrary range, they construct a curved algebra
\(CF_{\rm SQ}(Y,Y,\sigma)\) and maps

\[
\operatorname{real}:\mathfrak B_Y\longrightarrow\mathfrak S_Y,
\qquad
\operatorname{bc}:\mathfrak S_Y\longrightarrow\mathfrak B_Y,
\qquad \operatorname{real}\operatorname{bc}=1.
\tag{2}
\]

Here \(\mathfrak B_Y\) consists of positive degree-one elements satisfying
the Maurer–Cartan equation \((d+b)^2=0\); \(\mathfrak S_Y\) consists of
their sheaf quantizations. The proof explicitly assembles a twisted
complex of successive small-action pieces. Thus this is a constructive
realization theorem, but does not assert that \(\mathfrak B_Y\) is
nonempty. Conjecture 6.38 is still the comparison with the curved Floer
algebra.

This tells us precisely how a global constructible proof could be
completed: construct compatible extension maps between the local action
pieces, including their higher compatibility, so that the total
differential squares to zero. Choosing an auxiliary gradient angle is
useful for computing those maps; it is not itself a solution of that
equation.

The low-action theorem can retain the period group \(\mathbb G_Y\).
For (1), retain the integral period data throughout. Passing instead to a
real-translation-equivariant quantization does not by forgetting
equivariance select the prescribed circle front. All real translates are
then present. Recovering the particular integral phase requires compatible
discrete data, not just a change of coefficient notation.

## 3. Canonical holomorphic microsheaves do not make that extension

[Côté–Kuo–Nadler–Shende, *Perverse microsheaves*, Theorem 1.1,
Corollary 1.2 and Theorems 1.5–1.6](https://arxiv.org/html/2209.12998v3)
construct canonical Maslov data and perverse structures in specified
holomorphic microsheaf categories. Over \(\mathbb F_2\), the sign map to
\(k^\times\) is trivial. This removes the corresponding spin/sign
ambiguity. The conclusions are in a sheaf of microlocal categories;
they are not essential-surjectivity statements for the ambient functor

\[
\operatorname{Sh}_{\widehat Y_\phi\cup0}(N;k)
   \longrightarrow \Gamma(\widehat Y_\phi,\mu\operatorname{Sh}).
\tag{3}
\]

The same paper distinguishes the category arising from holomorphic
contactification from the microsheaf category of the original symplectic
manifold. Its introduction explicitly leaves the general relationship
unsettled. In particular, the existence of a perverse heart in those
categories cannot be used without an additional comparison to take an
ambient truncation producing (1).

For one common central phase cluster, the local Sato/zero-stalk argument
does recover an ambient comparison after shrinking. This positive local
fact is compatible with the distinction above. The global question also
requires comparisons after changing the bottom phase and after splitting
or merging clusters, with their composition identities.

## 4. Two tempting ways of applying stronger-looking results

### Exact quantization after unwrapping

The real lift of the circle front is invariant under translation by one:

\[
T_1\widetilde\Lambda=\widetilde\Lambda.
\tag{4}
\]

Consequently unwrapping does not give a Legendrian separated from its
positive Reeb translates. In particular, the positive-time separation
used in [Li, *Geometrically bounded Lagrangians*, Proposition
2.6](https://wenyuanli1995-math.github.io/Geometrically%20bounded%20Lagrangians.pdf)
does not hold for this lift. The no-Reeb-chord passage to an undoubled
quantization in [Courte–Shende, Theorem 4.16 and Remark
4.19](https://arxiv.org/html/2606.00687v1) likewise does not apply to (4).
Small doubled quantizations remain available; passing their width through
the full-period return is the extension problem at issue.

### Generic rotation and spectral networks

[Kuwagaki, *On the generic existence of WKB spectral networks/Stokes
graphs*, Theorem 6.10](https://arxiv.org/html/2408.05399v2) gives a genuine
constructible gluing procedure using wall automorphisms
\(1+E_{ij}T^{a}c\). It applies to the strongly GMN meromorphic spectral
curves specified in that paper. Section 6 still labels broader generic
holomorphic quantizability as Conjecture 6.3. This theorem is not stated
for compact spectral surfaces.

Rotating the Lagrangian itself replaces the phase differential by
\(\operatorname{Re}(e^{-i\theta}\lambda|_Y)\). Its periods need not be
integers. A generic-angle quantization of that rotated front therefore
need not live on the original circle. In contrast, rotating only a
gradient used to compute the sublevels keeps the original phase but does
not change the global extension problem. The distinction is geometric,
not just a distinction between formal coefficient rings.

## 5. What supports the earlier Floer construction

There are two different arguments in the workspace, and their dates and
scope matter.

The original KPS route appealed to [Kuwagaki–Petr–Shende,
Theorem 7.18](https://arxiv.org/html/2406.08852v3) at the discrete group
\(\mathbb Z\). Their stated Theorem 9.1 gives an almost embedding into a
real-equivariant microlocal category. The earlier workspace inference from
the curved comparison and Morita localization to the required prescribed
rank-one ambient object was not established: the
[KPS localization audit](kps_localization_audit.md) gives a countermodel to
that formal inference. It does not give a geometric counterexample to the
published theorem.

The later [periodic Viterbo construction audit](periodic_viterbo_construction_audit.md),
dated August 30, asserts a separate construction by bubble-free
parameterized strip Floer theory. It constructs the periodic action-cover
diagram, compares its small windows to exact completions, applies the
Tamarkin projector, and descends the integer action. Its stated verdict
is positive. It explicitly presents this as an extension proved in the
workspace, not as a periodic theorem quoted from Viterbo.

[Viterbo, *Sheaf quantization of Lagrangians and Floer cohomology*,
Theorems 7.1 and 7.4](https://arxiv.org/pdf/1901.09440) concern the exact
construction and its comparison with a generating function quadratic at
infinity. Those results support the exact local-completion step. They do
not themselves prove the new periodic extension. This source audit has
not re-audited that independent analytic proof, so the older localization
issue must not be used to declare it invalid.

Accordingly, “Floer theory gives \(F\)” in this workspace refers to that
specific later construction. Replacing it by ordinary cohomology requires
a replacement for its global continuation and compatibility maps; local
Morse comparisons alone replace only its local calculations.

## 6. A global constructible case with no missing gluing

When \(\pi:Y\to X\) is étale, the requested formula is direct. Define
\(E_B\) on \(S^1\), stratified by \(0\), with stalk \(B\) on both
strata and generizations identity to the future and multiplication by
\(t\) to the past. Its normalized microstalk is \(k\), and it embeds in
the rank-one \(K\)-local system of monodromy \(t\), with the convention
fixed by those generizations. Let

\[
a:Y\times S^1\to S^1,\qquad a(y,s)=s-\phi(y),
\qquad q=\pi\times1.
\]

Then

\[
F=q_*a^{-1}E_B
\tag{5}
\]

has the required singular support and rank-one microstalk on every sheet.
The proof is the rank-one circle calculation in each local covering
chart; finite étale pushforward adds the sheets and introduces no new
singular directions. Its localization is a rank-\(\deg\pi\)
\(K\)-local system on \(X_{\mathbb R}\times S^1\). Formula (5) is not
the proposed solution at ramification, where this pushforward introduces
additional horizontal singular support.

For ramified covers, the full-window comparison operations now available
are recorded in [the generating-family comparison source
note](generating_family_comparison_sources.md). The remaining global
task is to arrange these operations into compatible descent data. No
checked theorem above automatically supplies those data for the stated
surface hypotheses.

## 7. What compactness and integral periods do give globally

These hypotheses are more restrictive than an arbitrary holomorphic
Lagrangian. Their failure to appear in a general existence theorem does
not settle this special case. There are, however, two concrete tests of
possible constructions.

### An ordinary global holomorphic generating family is too restrictive

Suppose \(q:Z\to X\) is a smooth holomorphic map of relative dimension
\(m\), and the relative critical equations of a global generating
function cut out \(Y\) regularly. They are the zeros of a section of
\(\Omega^1_{Z/X}\). The normal bundle and adjunction give

\[
N_{Y/Z}\simeq\Omega^1_{Z/X}|_Y,
\qquad
\omega_{Y/X}
 \simeq\omega_{Z/X}|_Y\otimes\det N_{Y/Z}
 \simeq(\omega_{Z/X}|_Y)^{\otimes2}.
\tag{6}
\]

The same calculation holds for a globally defined relative holomorphic
one-form used in place of a function. Thus such a presentation would
already give an actual holomorphic square root of \(\omega_{Y/X}\).
The workspace's [compact characteristic-two example](characteristic_two_quantization_counterexample.md)
has integral real periods and a simple characteristic-two quantization,
but has an odd relative canonical class. Consequently an ordinary global
holomorphic generating family cannot be the general mechanism for these
quantizations. Quadratically twisted local families remain relevant.

### There is a global eigenphase map, but it forgets the Airy flags

The circle primitive defines the continuous map

\[
\Phi:X\longrightarrow\operatorname{Sym}^r(S^1),\qquad
\Phi(x)=\{\phi(y):y\in Y_x\},
\tag{7}
\]

counting the multiplicities of the finite flat fiber. On the normal
Galois cover, it is the permutation-equivariant map
\((\phi_1,\ldots,\phi_r):\widetilde Y\to(S^1)^r\). When two sheets
ramify together their phases agree. Thus (7) globally records where the
eigenphases meet, and all local jumps are compatible with the original
integral circle.

It does not record all the required cohomology flags. For the Airy family

\[
G_x(z)=z^3/3-xz,
\]

the two critical values are
\(\pm\tfrac23x^{3/2}\). A sufficiently low Milnor sublevel has three
ends. Modulo the constant vector its degree-zero cohomology is

\[
V=k^3/k(1,1,1)\simeq k^2.
\]

As the parameter passes through the three sectors, the middle sublevel
joins different pairs of ends. The three resulting lines in \(V\) are

\[
k\bar e_1,\quad k\bar e_2,\quad k\bar e_3,
\qquad \bar e_1+\bar e_2+\bar e_3=0.
\tag{8}
\]

They are all distinct over \(k=\mathbb F_2\). In contrast, the unordered
real critical values only give the pair \(\{-a,a\}\), where
\(a=|\operatorname{Re}(\tfrac23x^{3/2})|\). This varies in a single
interval. Sorting these real values in one fixed two-dimensional space
produces one middle line, not the three lines in (8). A sheaf pulled back
from this phase-only flag construction therefore misses the Airy
comparison data. The global phase map is useful bookkeeping; it still
needs the Milnor/Stokes refinement.

Finally, an ordinary or perverse heart does not by itself turn microlocal
uniqueness into uniqueness of ambient lattices. Already on the rank-one
circle model, multiplication by \(1+t\) is a nonidentity automorphism of
the \(B\)-sheaf and induces the identity on its microstalk \(B/t=k\).
This ambiguity is present in the ordinary heart. The coefficientwise
comparison for a common central cluster avoids it by retaining the
bottom-space normalization. For global descent, compatibility of that
normalization with changes of cut is therefore a substantive part of the
construction.
