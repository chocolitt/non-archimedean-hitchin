# Local provenance of the nonlinear gauge correction

September 2, 2026.

The nonlinear gauge construction can retain short, genuine
origin certificates for its linear terms. Its local
representative collars can be made arbitrarily small without
shrinking the complete forward strips used to find a packet
primitive. Products involving additional positive factors
are handled separately by the real-gain filtration.

Small mesh by itself is not a bound for an arbitrary sequence
of recuts. The construction must retain a direct common-star
origin certificate for each output term. The budget is per
input-to-output lineage, not a sum over all cells in a refined
cover. This is the precise local support datum established below.

## 1. The supplied stage and the distinction between domains

At stage \(j\), let the current gain band be
\((a_j,b_j]\), with \(h_j=b_j-a_j\) and
\(a_j\ge a_0>0\). Suppose a finite actual packet primitive
has been obtained in the descended angular sheaf. Keep its
genuine labels and the complete cohomological block maps
used to obtain it.

There are two different kinds of domains.

* A complete forward strip or rectangle is the domain of
  the cohomological contraction. It must retain its full
  gain window, normal collar, and all incoming and outgoing
  faces. It need not become spatially small when \(h_j\)
  becomes small.
* A representative star is where a germ of the resulting
  packet section is lifted to a constant matrix in one
  complete Milnor end space. The nonlinear factorization
  and its side and relation maps are realized on these
  stars. They can be refined and shrunk independently of
  the complete contraction domain.

The first domain provides the already specified exterior
or central-pair transfer. The second only realizes its
output by actual wall maps. Confusing these domains would
incorrectly impose an \(O(h_j)\) normal radius on a whole
branch contraction.

## 2. Arbitrarily small representative stars are available

Fix one active germ at \(x_0\). Its two central spectral
endpoints are distinct, and its homogeneous whole-block
lift \(M\) has central real order
\[
                         \nu_0(M)=g>a_j.
 \tag{1}
\]
For finitely many active blocks use their common strict
minimum. The normalization and lift are the ones in
[the nonlinear factorization note](nonlinear_current_angular_factorization.md),
§6. No independent higher coefficient or period is added
to that lift.

All its collar requirements are stable under shrinking.
In particular the central chain sandwich
\[
               F^0_{s+\epsilon}\subset F^x_s
                                  \subset F^0_{s-\epsilon}
 \tag{2}
\]
only requires an upper bound on the variation of the
critical heights. The factorization terms of length \(\ell\)
then have actual gain at least \(\ell g-2\epsilon\).
Choosing \(2\epsilon<g-a_j\) supplies the required
whole-block automorphisms. Taking a smaller star preserves
these inequalities and all their actual cochain comparisons.

The same applies to complete one-sided tests. At an aligned
separated central pair, a base direction can be chosen with
positive \(\eta(dZ)\) and negative \(\operatorname{Re}(dZ)\).
All the constituent critical values have that same linear
term at the central pair. Their error is of smaller order.
Consequently a complete strict-side face exists arbitrarily
near the center. At the upper equality \(g=b_j\), any
sufficiently small negative real displacement enters the
open band; at \(g>a_j\), it can be chosen smaller than
the strict lower margin. Complete blocks, not selected
Morse summands, are used in this argument.

For the finite collection of coefficient, relation, and
face germs at one stage, take a finite common refinement.
Their parameter stars and their source neighborhoods can
be required to lie in any prescribed sufficiently small
neighborhoods of the resolved endpoints. Over the smooth
branch locus, the resolved cover is finite and its local
normal form is finite ramification; shrinking a base star
shrinks each of its finitely many chosen lifts. At the
finitely many excluded bad fibers, the active finite packet
data vanish on the chosen collar, so no representative is
required on an exceptional fiber.

Thus no positive lower bound on a representative-star
diameter is imposed by a complete test or by whole-block
extension. In particular these diameters may be bounded
by a prescribed superexponentially decreasing sequence,
as well as by the existing gain, critical-ball, and collar
constraints. Only finitely many refinements are needed
at each stage; their number need not be uniformly bounded.

## 3. A direct certificate for a pure linear term

Choose the new small stars inside common primitive balls
of the resolved endpoint cover. Let \(F_i\) be local
primitives of the pulled-back spectral forms, with their
values fixed at the center. The actual primitive and
circle calibrations are retained.

A packet coefficient lifted at that center has its inherited
connector \(\gamma\). On any smaller representative star,
its fine component has action
\[
                         \gamma+c_{t,i}-c_{s,j}.
 \tag{3}
\]
Moving the point inside the star continues this connector.
Changing a fine endpoint within one central source block
adds only the corresponding difference of the local
primitives \(F_i\). This is the actual endpoint formula
for the cohomological refinement, not an arbitrary choice
of an imaginary part for its matrix coefficient.

There is no new period from such a local operation. The
endpoint paths stay in the common source balls, where the
spectral form is exact. Matched affine recuts change the
displayed \(\gamma\) and critical phases oppositely, leaving
(3) fixed. They are recorded as the actual local transport
of the inherited action-cover point.

The resolved space and the finitely many endpoint maps have
fixed metrics. On the compact ambient resolution their
pulled-back forms are uniformly bounded. Hence, for a star
of resolved diameter at most \(r\), a direct short path
and the finitely many endpoint refinements can be chosen
with
\[
             \text{endpoint length}\le Cr,
        \qquad \int |dZ|\le Cr.
 \tag{4}
\]
One can use a slightly larger convex primitive ball for
all the incidences of this star. The constants are for
these fixed metrics and forms, not inverses of a vanishing
root differential.

This supplies a direct origin certificate: first use the
specified cohomological transfer to reach the chosen output
packet germ, then use (4) to reach the point where its
actual representative is used. It is not necessary to
follow an arbitrarily long combinatorial route through all
the subordinate cells. Multiple refinements inside the
same common ball have the same endpoint primitive formula
and can be replaced, for this certificate, by the direct
short path. This changes no coefficient or genuine label.

The full-star matrix can have nonzero higher-order values
off the original aligned support. Those values still carry
this same certificate; they have not acquired a freely
chosen new connector. When their later aligned component
is used, the stored origin and its short endpoint transport
remain part of the data.

## 4. Which terms require this short-path bound

Write the current frame as the intrinsic frame followed
by its retained earlier positive gauges. In
\[
              B^{-1}(1+M)B=1+B^{-1}MB
 \tag{5}
\]
there are two kinds of contributions.

The leading term is linear in the new \(M\), with no
earlier positive generator. Intrinsic whole-bin refinement
and the single angular projection only change its endpoints
by the local formulas of §3. Such a linear continuation can
occur at arbitrarily many successive stages, so it needs
the short origin certificate at every stage.

Every other conjugation term contains the new \(M\) and
at least one earlier positive factor. Every nonlinear
factorization term contains at least two positive inputs.
On the actual collars, each retained input has gain at
least \(a_0\), including the terms in its inverse series.
For a fixed target gain cutoff \(N\), a surviving word
therefore has length at most \(N/a_0\), up to the fixed
strict working-cutoff buffer. This is an actual
multiplicative-filtration bound with genuine labels.

Thus the nonlinear operation adds only finite compositions
and joins of the supplied input certificates at each fixed
precision. It does not create a new kind of indefinitely
repeatable unary move. When following a coefficient through
many stages, collapse its pure linear continuations to one
string before counting these joins. The displayed word
bound is a bound for the nonlinear filtered expressions;
it is not, by itself, a theorem about every fully expanded
multi-stage ancestry tree.

## 5. A summable per-stage collar budget

For stage \(j\), choose a positive budget \(r_j\), for
example a sufficiently small multiple of
\(2^{-2^j}\). Refine the representative, side, and relation
stars so that each output monomial has a direct common-star
origin certificate of total short-endpoint length at most
\(r_j\). Expand a linear output and choose one contributing
input term; sums do not add all input complexities. There
are only a bounded number of direct local operations along
one update lineage, independently of the number of cells.
Choose the star radius for that bound. Refining the cover
may increase its incidence count, but does not increase
the formula length for an individual lineage. In particular
one does not fix the total incidence count before shrinking
a cover whose count could then change. The direct-ball
simplification in §3 is essential: a small mesh would not
bound a freely concatenated walk through arbitrarily many
members.

These choices are compatible with (1)--(2). If a still
smaller radius is required by a gain or phase-boundary
condition, take the minimum. Complete contraction strips
remain unchanged, and their actual cochains are restricted
to the new output stars. No new source or face is discarded.

The same-mode exterior continuation and the supplied
same-central-pair branch transfer have their previously
proved action-width cost. Including the local realization
of their output therefore gives, for one linear stage,
\[
                     \text{added action cost}
                         \le C h_j+C r_j.
 \tag{6}
\]
For the branch transfer, (6) uses its fixed normal
retractions and central action interval, rather than a
claim that its complete normal tube has diameter \(O(h_j)\).
The branch maps themselves remain their full cohomological
maps; (6) is a genuine-label witnessing path estimate.

If the mixed continuation estimate converts a collar error
of size \(r\) into \(Cr^\kappa\), with a fixed
\(\kappa>0\), choose the same budgets so that
\[
                         \sum_j r_j^\kappa<\infty.
 \tag{7}
\]
The displayed superexponential choice satisfies this for
every fixed positive \(\kappa\). Thus the representative
and nonlinear gauge step supplies exactly a summable error
term for that mixed-history estimate.

This note proves availability and preservation of the local
certificate. A uniform compact envelope for all future
sources still uses the separate mixed-path/action-label
theorem. In particular, dropping the inherited certificate
and freely relabelling a full-star higher term would not
be justified by (6)--(7).

The same convention, together with an explicit actual lift
of the comparison correction \(\beta-d\lambda\), is imposed
on the full update in
[the comparison-lift note](full_update_lifts_and_label_provenance.md).
Every higher nonlinear or inverse term remains a word in
the original atoms with their birth weights; it is not
declared a new atom at the current lower precision.
