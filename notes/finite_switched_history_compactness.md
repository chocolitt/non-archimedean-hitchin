# Finite-source compactness for cohomological root switches

September 2, 2026.

This note extends the resolved-cover estimates from gradient trees to
paths with actual preferred Picard--Lefschetz switches. No weight is
assigned to a bare tree. Small switches are controlled by central
Milnor excision, and their charges enter the same monotone primitive
estimate as the continuous root-flow segments.

For a compact unramified source, the conclusion is stronger than
properness of each individual root flow: all finite switched
histories with a common action bound stay in one compact unramified
region. On that region nonzero preferred primary switches have a
uniform positive cost. Their number is therefore bounded.

Branch-touching sources are retained in the label-compactness
statement, but not in this last positive-distance or positive-cost
conclusion.

## 1. The actual switch data

Use the compact smooth resolved Galois cover \(Z\), the sheet maps
\(s_i:Z\to Y\), and the closed forms
\[
 \omega_i=s_i^*\lambda,\qquad \alpha_{ij}=\omega_i-\omega_j.
 \tag{1}
\]
Use the analytic invariant Hermitian metric and angle of
[the flow theorem](resolved_galois_positive_action_flow.md).
Thus every nonzero genuinely labelled critical value of every
\(\alpha_{ij}\), and every nonzero value over the finite set of
singular branch points, is excluded from the positive
\(\theta\)-ray.

Fix a finite supplied collection of preferred Milnor/PL
presentations and genuine label frames. Their restrictions,
whole-packet refinements, and finite matrix products are the
actual relative-cohomology ones. Arbitrary independently winding
vanishing-path bases are not included.

At a regular PL interface, a term of a conjugation can be
expanded into elementary endpoint changes. An elementary change
has either the form
\[
 (i,j)\longrightarrow(k,j)
 \quad\hbox{or}\quad
 (i,j)\longrightarrow(i,\ell).
 \tag{2}
\]
Its coefficient is the relevant actual composition map, possibly
zero. A nonzero term has a supplied genuine primary connector.
At an aligned occurrence write its added complex action as
\[
                           e^{i\theta}v,\qquad v\ge0.
 \tag{3}
\]
The original-real increment is \(v\cos\theta\).
Simultaneous finite products can be expanded in any fixed
complete preferred packet presentation. This statement is about
the possible labelled terms; it does not sum their weights.

Zero-cost changes of a framing or sheet notation are absorbed
in the diagonal flat transport. If a coalesced Milnor block is
refined, zero-cost changes within that block may be retained for
the compactness estimate. The positive-cost conclusion below
will be applied only on an unramified compact set.

We use the following local consequence of central excision,
proved in
[the primary-conversion note, §7](unramified_compact_primary_conversion_gap.md).
For each \(z_0\) there is a neighborhood \(U\), and a positive
cutoff \(v_U\), such that every occurring switch with
\(v<v_U\) has these properties:

* its changed endpoint remains in one central source cluster
  \(s_i(z_0)=s_k(z_0)\), or \(s_j(z_0)=s_\ell(z_0)\);
* if \(F_r\) is the primitive of \(\omega_r\) on \(U\), normalized
  by \(F_r(z_0)=0\), its **full complex** added charge is
  \(F_k-F_i\), respectively \(F_j-F_\ell\).

The normalization is substantive. A zero central charge between
two distinct central source points has zero preferred PL
coefficient by critical-ball excision, even if their critical
values coincide. Nonzero central offsets in the finite
supplied list are separated from zero. The remaining small
terms therefore lie within a single central source cluster,
and their primitive has zero constant term.

This retains the true complex label. It is not an arbitrary
choice of an imaginary part for a \(t\)-monomial.

## 2. Switched histories and their cost

A finite switched history starts with a genuinely labelled root
\((i,j)\) at a point of \(Z\). It alternates:

1. forward trajectories of
   \[
   Q_{ij}=
    \frac{\operatorname{Re}(e^{-i\theta}\alpha_{ij})^\sharp}
         {\|\operatorname{Re}(e^{-i\theta}\alpha_{ij})\|^2},
   \tag{4}
   \]
   with the current root label; and
2. occurring switches (2) at the current point of \(Z\).

A switch does not move that point. It changes the endpoint
index and adds the actual connector label of (3).
The total added mass is the sum of the continuous action
increments and the switch masses \(v\). Every intermediate
root remains positively aligned. Only finite histories are
used in defining the reachable set.

No assertion that a switch itself is represented by a
source-metric gradient tree is needed. Its locality comes
from the actual excision statement in §1.

## 3. Uniform localization of a small switched history

Choose a finite cover by the neighborhoods \(U\) of §1, further
refined as in
[the all-pairs gradient estimate](resolved_galois_tree_label_finiteness.md).
Put
\[
 h_{ij}=F_i-F_j,\qquad
 w_{ij}=\operatorname{Re}(e^{-i\theta}h_{ij}),\qquad
 a_{ij}=\|\operatorname{Re}(e^{-i\theta}\alpha_{ij})\|.
 \tag{5}
\]
There are uniform \(c>0\) and \(0<\beta<1\) such that
\[
                          a_{ij}\ge c|w_{ij}|^\beta
 \tag{6}
\]
on each outer chart, for all ordered pairs. This includes
zeros of \(\alpha_{ij}\) at separated endpoints.

Suppose a history of added mass \(B\) is already in one chart,
and every switch is below its local cutoff. Along a flow
segment,
\[
 dw_{ij}=dA,\qquad d\ell=\frac{dA}{a_{ij}}.
 \tag{7}
\]
At a target switch its normalized primitive changes by
\[
 h_{kj}-h_{ij}=F_k-F_i=e^{i\theta}v;
 \tag{8}
\]
at a source switch it changes by
\[
 h_{i\ell}-h_{ij}=F_j-F_\ell=e^{i\theta}v.
 \tag{9}
\]
Thus the successive values of \(w\) are monotone, with
positive jumps, even though the root indices change.

If \(w_0\) is its initial value, (6)--(9) imply
\[
 \begin{aligned}
 \operatorname{length}_Z(\text{history})
 &\le c^{-1}\int_{w_0}^{w_0+B}|s|^{-\beta}\,ds\\
 &\le \frac{2^\beta}{c(1-\beta)}B^{1-\beta}.
 \end{aligned}
 \tag{10}
\]
The intervals traversed by continuous edges are disjoint;
instantaneous switches skip intervals. The bound is uniform
in \(w_0\) and in the number of switches.

There is a uniform \(\varepsilon>0\) such that every history
with added mass \(B<\varepsilon\) lies in one outer chart
and obeys (10). To prove this, take a Lebesgue radius
\(\delta\), start at the initial point, and consider a first
exit from its \(\delta\)-ball. The preceding path lies in
one outer chart. Choose \(\varepsilon\) below every
\(v_U\), and small enough that the right side of (10)
is less than \(\delta\). Then every switch in that
prefix is a small switch, and (10) contradicts its
first exit. This argument needs no side trees.

On such a small history the current developed action has
the form
\[
                            h_{ij}(z)+c
 \tag{11}
\]
with the **same constant \(c\)** before and after every
switch: (8)--(9) are full complex identities. This is
the point that controls period labels.

## 4. Finite complex labels for every bounded-cost history

Fix a total added mass bound \(M\), and choose
\(0<\eta<\varepsilon/3\). Mark switches of mass at least
\(\eta\). There are at most \(M/\eta\) of them.
They use a finite alphabet of actual primary label
changes from the supplied finite presentations.

Between marked switches, cut the continuous flow
segments at mass \(\eta\). Accumulating the smaller
switches can overshoot this threshold by less than
\(\eta\), so each resulting small piece has mass
less than \(2\eta<\varepsilon\). Each nonfinal such
piece has mass at least \(\eta\). There are therefore
at most \(C_0+C_1M\) small pieces and marked switches
altogether, with constants depending on the fixed atlas.

Each small piece stays in one primitive chart. By (11)
it acquires no new primitive constant while staying
there, however often its endpoint indices change.
Changing charts adds one of finitely many primitive
transition constants; use inner charts with compact
closure in contractible outer charts and finitely
many connected overlap components. A marked switch
also adds a member of a fixed finite list.

**Label theorem.** From finitely many initial complex
label frames, histories of added mass at most \(M\)
have only finitely many continued complex labels in
the fixed endpoint charts. This also holds for all
their prefixes.

The conclusion is about genuine complex labels. A
period-zero loop in a cohomological comparison is not
being identified as a null-homologous path. The
argument intentionally makes no finiteness claim
for arbitrarily chosen universal homotopy labels.

## 5. A common compact allowed-mode set

Let the initial set \(K\) be compact in the genuine
complex-action cover, with
\[
 \mathcal Z=e^{i\theta}A,\qquad 0<A_0\le A\le A_1.
 \tag{12}
\]
Apply §4 to every prefix of a mass-\(\le M\) history.
There are finitely many continued labels in each
closed inner chart. Their lifted closures in outer
charts are compact. Intersect their union with
\[
             \operatorname{Im}(e^{-i\theta}\mathcal Z)=0,
 \qquad A_0\le\operatorname{Re}(e^{-i\theta}\mathcal Z)
                       \le A_1+M.
 \tag{13}
\]
This produces one compact set \(\mathcal K_M\) of
allowed labelled modes containing all histories
and their closures.

The angle exclusions imply that \(\mathcal K_M\)
misses the critical locus of every active root
and the fibers over the singular points of the
reduced branch divisor. Consequently
\[
                    a_{ij}\ge a_*>0
 \tag{14}
\]
on every active part of \(\mathcal K_M\).
The fields (4), their derivatives, and their
finite-time flow maps consequently have uniform
bounds on a neighborhood of this compact
allowed-mode set.

This conclusion does not require the image of
the complex period group to be discrete. The
finite list in §4 is obtained before taking
the compact closure.

## 6. Arbitrarily many switches cannot drive an unramified source into branch

Assume now that the initial compact set is off
\(R=p^{-1}(D)\). Near the projection of
\(\mathcal K_M\), the ramification divisors are
smooth and disjoint: the exceptional fibers
over singular branch points have already been
excluded by (13).

Choose a smooth nonnegative function \(\rho\)
on a neighborhood of this compact set, equal
up to uniform bounds to squared normal distance
near \(R\), and bounded positively away from
zero outside a smaller normal tube. It vanishes
precisely on \(R\) there.

Each active \(Q_{ij}\) is smooth and tangent
to \(R\). Its normal component therefore
vanishes to first order in the normal distance.
Together with the uniform bounds of §5 this
gives a common constant \(C\) with
\[
                     |Q_{ij}\rho|\le C\rho.
 \tag{15}
\]
The function \(\rho\) is unchanged at an
instantaneous switch, because the point of
\(Z\) is unchanged. Grönwall's inequality,
applied over all the continuous segments,
therefore gives
\[
 \rho(z_{\mathrm{final}})
       \ge \rho(z_{\mathrm{initial}})\exp(-CM).
 \tag{16}
\]
The continuous action time is at most the
total mass; the switch masses add no time
to (16).

**Uniform no-hit theorem.** Every finite
mass-\(\le M\) switched history from a compact
positively aligned unramified source lies
in one compact unramified region. Its distance
from ramification has a positive lower bound
depending on the source and \(M\), but not
on the number of switches.

Thus the single-root no-hit result has not
been applied separately with unrelated
neighborhoods. Equations (13)--(16) give
one common neighborhood for all histories.

## 7. Bounded conversion depth and the remaining realization

Apply the
[compact-unramified primary gap theorem](unramified_compact_primary_conversion_gap.md)
to the compact region of §6. It gives a
common positive lower bound \(\delta_M\)
for every nonzero preferred primary PL
conversion in the retained finite
presentations. The lower bound excludes
Maxwell limits by actual critical-ball
excision, not just by distinctness of
the cotangent vectors.

Hence a history of mass at most \(M\)
contains at most
\[
                         M/\delta_M
 \tag{17}
\]
nontrivial primary conversions. Redundant
changes of chart or notation are diagonal
flat transport, not additional conversions.

For each finite word of conversion types,
the event parameters consist of a bounded
list of flow times and points in the
specified finite analytic or subanalytic
interface strata. The proper finite-time
flows of §5 make these relatively compact
subanalytic incidence sets. Closed
representatives must retain all their
boundary strata. This gives finite
candidate event presentations at the
cutoff; it does not justify discarding
their common-face coefficient maps.

In particular, once an actual faithful
carrier coefficient complex has been
identified with a root differential plus
these action-raising incidence maps,
the finite homotopy-perturbation formula
in
[the secondary-wall note](secondary_wall_prisms_and_filtered_transfer.md)
has only finitely many terms on this
source problem. Neither convergence nor
parity of infinitely many histories is
needed.

For a source meeting ramification,
§§3--5 still give localization, finite
complex labels, and a common compact
allowed-mode set. Equations (16)--(17)
then give no positive distance or
positive conversion cost: \(\rho\)
can be zero initially, and internal
packet gains can vanish. Such a source
requires the whole Milnor block and
its actual incidence maps as part of
the unperturbed coefficient complex.
The present estimate does not construct
that complex, or identify it with the
absolute ordinary gain-quotient
cohomology controlling lattice descent.

