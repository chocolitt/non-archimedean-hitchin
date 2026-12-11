# Canonical initial lattices near a compact persistent-cluster stratum

September 1, 2026.

There is an effective neighborhood-descent statement when the source
clusters persist along a fixed stratum. It uses the coefficientwise
\(\mathbf F_2\) Milnor models, rather than arbitrary comparisons between
previously assembled periodic models.

Put \(k=\mathbf F_2\), \(B=k[[t]]\), and \(K=k((t))\). We use the local
Milnor models and zero-stalk comparison of
[the generating-family comparison note, §1](generating_family_chart_comparisons.md).
Thus \(W\subset V\) is the finite \(k\)-sheaf for one critical cluster;
its periodic lattice is \(W_B+tV_B\), with the prescribed extensions
outside the cluster window and convention \(L(s+1)=tL(s)\).

## Statement

Let \(Z\) be a compact subset of one stratum of \(X\). Assume the
following persistent-source-cluster condition on local neighborhoods
of points of \(Z\):

* The source points above \(x\in Z\) continue locally along \(Z\), with
  constant multiplicities. These local source clusters match on
  overlaps, possibly by permutation.
* A Milnor chart is chosen separately for each source cluster. Its
  critical points over every nearby \(x\in Z\) coalesce at that source
  point, and the finite \(k\)-model has zero stalk at its critical
  phase \((x,f(p))\). The models have the same normalized simple
  microstalks.
* The complete local periodic model is the direct sum of these
  per-source-cluster models. Phase lifts for matched clusters differ
  by locally constant integers.

Then these local models have distinguished comparisons as germs
along \(Z\), satisfying the cocycle identity. After shrinking a finite
cover, those comparisons are defined and satisfy the identity on
actual open overlaps. They therefore produce a periodic lattice
sheaf on an open neighborhood of \(Z\).

Multiplicity constancy alone is not being substituted for the
persistent-chart and zero-stalk hypotheses. These are exactly the
geometric local hypotheses used by the argument.

## The germ comparisons

For a matched source cluster at \(x\), first match the real phase
lifts. Both finite Milnor sheaves have zero stalk at their common
central phase. The zero-stalk comparison gives the unique germ
inducing the prescribed identification on their normalized
microstalks. Over \(\mathbf F_2\), the latter have a unique nonzero
identification.

On a lower collar that germ is a constant \(k\)-linear map
\(a_{ij}:V_j\to V_i\), and it restricts to the comparison of the whole
finite Milnor sheaves. Extending coefficientwise gives the chosen
periodic comparison. More precisely, if
\(h_i=h_j+n_{ij}\), our convention gives

\[
 L_i(s)=a_{ij}L_j(s-n_{ij})
       =t^{-n_{ij}}a_{ij}L_j(s),\qquad
 g_{ij}=t^{-n_{ij}}a_{ij}.
\]

Take the direct sum over source clusters, including their matching
permutation. Equality of phases for two distinct source points
causes no problem: the summands are matched by their source points,
not by choosing an ordering of their phases.

On a triple overlap, the finite-model maps satisfy
\(a_{ij}a_{jk}=a_{ik}\) as germs, by zero-stalk uniqueness in each
matched source cluster. The integer phase differences add.
Consequently \(g_{ij}g_{jk}=g_{ik}\) as germs along \(Z\).
These statements also show that the chosen matrices are locally
constant along each overlap with \(Z\).

The word “distinguished” refers to these coefficientwise \(k\)-maps.
It does not assert that the periodic \(B\)-lattice sheaf has no
additional automorphisms inducing identity on its microstalks.

## Effectivity on an actual neighborhood

Here compactness removes the possible distinction between compatible
neighborhood germs and one fixed neighborhood with strict descent.
Choose finitely many Milnor neighborhoods \(U_i\) and compact sets
\(K_i\subset Z\cap U_i\) which cover \(Z\).

First represent each pairwise comparison on an open neighborhood
\(O_{ij}\subset U_i\cap U_j\) of \(K_i\cap K_j\). This can be done
directly with the ambient matrices. Their germs are locally constant
on that compact intersection, so they have finite image. The inverse
images of the distinct values are disjoint compact subsets; choose
disjoint neighborhoods of them. Each fixed matrix is a sheaf
isomorphism on some neighborhood of its compact subset, by the local
comparison theorem. Union gives the required representative. Set
\(g_{ji}=g_{ij}^{-1}\) on the same domain.

For each triple, the identity holds on some open neighborhood
\(O_{ijk}\) of \(K_i\cap K_j\cap K_k\), contained in the relevant
pairwise domains. There are only finitely many such requirements.

Choose open neighborhoods \(V_i\) of \(K_i\), small enough that

\[
 V_i\cap V_j\subset O_{ij},\qquad
 V_i\cap V_j\cap V_k\subset O_{ijk}.
\]

For completeness, a metric proof of simultaneous shrinking is
elementary. For each finite index set \(I\), if no sufficiently small
common-radius neighborhoods of the \(K_i\) had their intersection
inside the prescribed open neighborhood of \(\bigcap_{i\in I}K_i\),
there would be points outside that open set whose distances from
every \(K_i\), \(i\in I\), tend to zero. Compactness of any one of
these \(K_i\) gives a limit in their common intersection, a
contradiction. Empty common intersections are handled by the same
argument. Take the minimum of the finitely many allowable radii.

The \(g_{ij}\) now satisfy a literal cocycle on the fixed open cover
\(\{V_i\}\). Ordinary sheaf descent produces \(L\) on
\((\bigcup_iV_i)\times S^1\). Its lattice and microlocal properties
are local, hence are those of the Milnor models. No formal
\(B\)-unit correction tower is used in this construction.

## Scope

This gives a canonical germ of initial data, relative to the
persistent source-cluster normalization. It includes compact
portions of a smooth simple-branch stratum. It also permits
splitting into Morse critical points away from the stratum.

It does not compare this neighborhood model with an independently
chosen model on an adjacent stratum or on the entire unramified
complement. Even for Airy, the induced sheet local system on a
punctured transverse disk has permutation monodromy, while the
localized Milnor lattice extends over the disk. The pairwise
isomorphism germs at individual unramified points do not supply an
isomorphism on that whole annulus. Attachment of strata therefore
remains a separate gluing problem.

Nor does the argument apply unchanged to arbitrary full-circle
models obtained by recentering a larger cluster. Splitting their
active quotients into persistent source summands may itself require
noncanonical \(B\)-linear lifts. The direct-sum source normalization
in the statement is essential.
