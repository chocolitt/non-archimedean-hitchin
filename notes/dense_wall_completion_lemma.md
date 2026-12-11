# Completing a consistent wall construction to an ordinary lattice sheaf

September 1, 2026.

This note addresses the limit at the end of a wall construction. Walls
of arbitrarily large action may accumulate spatially. That alone does
not force the output to be merely a topological local system or an
inverse system: compatible local trivializations give an ordinary
\(k[[t]]\)-lattice sheaf. The essential input is consistency of the
finite reductions, which this lemma does not construct.

Put \(k=\mathbf F_2\), \(B=k[[t]]\), and \(K=k((t))\).
Let \(U\) be a simply connected ball, and let \(L\) be a fixed local
periodic Milnor lattice on \(U\times S^1\). Choose its constant
bottom comparison space \(V\), of dimension \(r\). On one real-time
period the lattice has
\[
 tV_B\subset L_s\subset V_B,\qquad V_B=V\otimes_k B.
 \tag{1}
\]
Its extension to the real-time cover satisfies \(L_{s+1}=tL_s\).
All matrices below are written in this fixed comparison space.

## A constant group of automorphisms of the entire local model

Set
\[
 C^q=1+t^q\operatorname{End}_B(V_B),\qquad q\geq1.
 \tag{2}
\]
Every element of \(C^1\) preserves the whole sheaf \(L\), on every
spatial open and at every phase. Indeed, for \(u\in t\operatorname{End}_B(V_B)\),
\[
 u(L_s)\subset tV_B\subset L_s.
\]
The inverse of \(1+u\) has the same form. A constant ambient map
preserving every stalk of the subsheaf \(L\subset V_K\) restricts
to a sheaf map. Periodicity extends this verification to all \(s\).
Thus (2) is a *constant* group of sheaf automorphisms, even at a
ramification point of the front.

The topology on these groups is complete, and
\[
 [C^p,C^q]\subset C^{p+q}.
 \tag{3}
\]
No claim that \(C^1\) is the full automorphism sheaf of \(L\) is
needed.

## The completion lemma

For \(n\geq1\), retain the exact finite image
\[
 \overline C_n
   =\operatorname{im}\bigl(C^1\longrightarrow
                   \operatorname{Aut}_B(L/t^nL)\bigr).
 \tag{4}
\]
This is a constant finite group acting on the whole local model.
Indeed an ambient matrix in \(C^{n+1}\) acts trivially on
\(L/t^nL\), by (1), so (4) is a quotient of the finite group
\(C^1/C^{n+1}\). The homomorphisms
\(\overline C_{n+1}\to\overline C_n\) are surjective: both images
are taken from the same group \(C^1\).

Suppose a wall presentation on \(U\) has the following properties.

1. At each finite \(t\)-adic order, only finitely many nonidentity
   wall pieces remain, with a finite stratification.
2. The finite descended sheaf \(F_n\) is a twist of \(L/t^nL\)
   by a locally constant \(\overline C_n\)-torsor \(P_n\) on
   **all of \(U\)**. Thus its local gluing is the action of this
   torsor, pulled back to \(U\times S^1\). The flat transport and
   the torsor are defined at the joints and branch strata as well,
   not only on their complement.
3. There are equivariant reduction maps \(P_{n+1}\to P_n\)
   identifying
   \(P_{n+1}\times^{\overline C_{n+1}}\overline C_n\) with \(P_n\).
   The reductions of the descended sheaves agree with these maps.

One may apply the lemma after treating finitely many low-action
walls, provided their descended sheaf has already been identified
with a single Milnor model \(L\) on this fixed neighborhood,
including its branch strata. Finiteness of those walls alone does
not supply that identification. The hypotheses then concern the
remaining wall transitions, all of which must belong to \(C^1\)
in this fixed comparison space.

**Lemma.** The completed presentation gives a sheaf isomorphic to
\(L\) on \(U\times S^1\). In particular it is an ordinary \(B\)-sheaf,
with the same singular support and microstalks as \(L\); its
localization is an ordinary rank-\(r\) \(K\)-local system.

**Proof.** Choose compatible points of the torsor fibers at one
basepoint. Hypothesis 3 makes each fiber map equivariant for the
surjective homomorphism
\(\overline C_{n+1}\to\overline C_n\), hence surjective.
Compatible points can therefore be chosen successively.
Since \(U\) is simply connected, parallel transport gives a unique
global section of \(P_n\) with that basepoint value.
Uniqueness makes these sections compatible under reduction.

Acting by the sections gives compatible isomorphisms from the
finite descended sheaves to \(L/t^nL\). Taking their inverse limit
therefore identifies the completed sheaf with
\(\varprojlim_n L/t^nL\).

The latter is \(L\) as an ordinary sheaf. To check this without
interchanging an arbitrary stalk with an inverse limit, fix a
local triangulation adapted to the finite constructible Milnor
model. Use its cellular description: the modules \(M_\sigma\)
on the open simplices are finite free \(B\)-modules, with fixed
generization maps. Every quotient \(L/t^nL\) has the same
cellular presentation, with \(M_\sigma\) replaced by
\(M_\sigma/t^nM_\sigma\).

On a sufficiently small open simplicial star, sections are the
finite limit of this fixed diagram. Therefore
\[
 \varprojlim_n\Gamma(O,L/t^nL)
 \simeq
 \varprojlim_{\sigma}
        \varprojlim_n(M_\sigma/t^nM_\sigma)
 \simeq
 \varprojlim_{\sigma}M_\sigma
 \simeq\Gamma(O,L).
\]
The middle equality uses completeness of the modules; commuting
these limits uses only their universal property. The same argument
applies to refinements of the adapted triangulation, giving a
basis of such neighborhoods. Limits of sheaves are computed on
sections, so the canonical map
\(L\to\varprojlim_n L/t^nL\) is an isomorphism.
This argument uses a fixed cellular presentation, not a claim that
arbitrary constructible sheaves are acyclic on arbitrary
contractible open sets.

Finally (1) gives \(L[1/t]=V_K\) on the real-time cover, with the
specified periodic identification. This proves the assertion
about localization and completes the proof. \(\square\)

The basepoint may lie on a wall: the torsor in hypothesis 2 is
defined there as well. Requiring a point in the complement of
every wall would be an unnecessary restriction for a dense
infinite presentation.

## Why sufficiently large action supplies the uniform group

On a local Milnor chart choose bounded real lifts \(h_i\) of all
critical phases and normalize its graph frames accordingly.
At a point where the critical points are distinct, an elementary
comparison associated with action \(a e^{i\theta}\), \(a>0\), has
the form
\[
 1+c\,t^n E_{ij},\qquad
 n+h_i-h_j=a\cos\theta,\qquad c\in k.
 \tag{5}
\]
If \(|h_i-h_j|\leq M\), then
\[
 n\geq a\cos\theta-M.
 \tag{6}
\]
The changes between the normalized thimble bases and the fixed
comparison space lie in \(\operatorname{GL}(V)\), over \(k\).
Conjugating by such a change does not lower the \(t\)-adic order.
Thus every wall piece of sufficiently large action belongs to
\(C^q\), uniformly on the chart, for any prescribed \(q\).
Products of such pieces have the same lower bound.
Although the individual thimble frames are only defined on
appropriate chambers, each resulting constant matrix in \(C^q\)
acts on the whole fixed \(L\), including its branch strata, by
the first section. No limit of thimble bases at a branch point
is required.

If a finite set of earlier changes of frame has already been
absorbed, its matrices and inverses have a uniform finite bound
on their negative valuations. More precisely, if the entries of
a frame matrix and its inverse have valuations at least
\(-R_1\) and \(-R_2\), conjugation lowers the bound by at most
\(R_1+R_2\). Subtracting the largest such sum from (6) gives
the same conclusion. The sheaf identification needed to absorb
those earlier changes is the separate input specified above.

This estimate allows a single fixed neighborhood for the limit;
one need not shrink it separately to avoid every high-action
wall. It also explains why spatial recurrence at action tending
to infinity is compatible with an ordinary lattice sheaf.

The estimate alone does not provide hypothesis 2. In particular,
convergent products of wall matrices need not have trivial loop
holonomy. That is the global consistency problem that precedes
this completion step.

For example, on a punctured transverse disk a rank-two wall
presentation can have meridian matrix \(I+t^N E_{12}\) for an
arbitrarily large \(N\). Its transition belongs to \(C^N\) and is
an automorphism of the fixed Milnor model everywhere, but the
torsor with that meridian does not extend as a local system over
the center. Uniform high action therefore permits using one
fixed local model; flat extension of the torsors across the
branch remains part of the hypothesis.
