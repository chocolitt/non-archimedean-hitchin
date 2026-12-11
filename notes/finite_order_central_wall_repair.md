# Finite-order central repair by proper wall flowout

September 2, 2026.

This note gives one step of a wall construction on an unramified
region, in arbitrary real dimension. A proper flowout of the complete
labelled defect cycle repairs the transition maps at the next
filtration level. The conclusion uses actual maps of the local
sheaf models; it is stronger than the vanishing of a homology class.

The existence of the compatible flowout, its allowable collars, and
its terminal vanishing are inputs. The lemma does not construct these
data from the spectral cover.

## 1. Finite presentations and the coefficient system

Let \(U\) be an unramified region of real dimension \(d\), with a
finite cellulation on the compact region being treated. Local
periodic graph-lattice models and their restrictions are fixed.
Every wall factor is an actual isomorphism on a collar of its support,
including the lower-dimensional strata in its closure. All incident
maps can be written in a common local model near each cell.

Let
\[
 G=G^1\supset G^2\supset\cdots,\qquad
 [G^a,G^b]\subset G^{a+b}
 \tag{1}
\]
be the positive multiplicative filtration of their automorphisms.
The layers have the additive realization coming from matrices over
\(\mathbf F_2\): for example \(G^m=1+\mathcal I^m\), where
\(\mathcal I^a\mathcal I^b\subset\mathcal I^{a+b}\) is a filtration
by \(\mathbf F_2\)-subspaces.
At the step under consideration put
\[
 A_n=G^n/G^{n+1}.
 \tag{2}
\]
This is additive over \(\mathbf F_2\) and central with respect to
the positive group modulo \(G^{n+1}\). Degree-zero sheet permutations
or changes of block basis may still act on it.

Suppose a flat wall presentation has already been specified modulo
\(G^n\), and choose actual lifts of its wall maps to the next level.
Use inverse maps on oppositely oriented crossings. Their products
around the dual two-cells lie in \(A_n\). They are the order-\(n\)
defects.

There are two distinct coefficient objects here.

* A calibrated root label \(\alpha=(\gamma,i,j)\) has a flat
  coefficient line, or a specified flat coefficient block, and carrier
  \[
  M_\alpha=\{\operatorname{Im}(e^{-i\theta}
             (\gamma+S_i-S_j))=0\}.
  \tag{3}
  \]
  Changes of calibration and degree-zero transport must identify
  these labelled data, including their carrier refinements.
* Its realization on an allowed collar is an actual section of the
  acting automorphism layer \(A_n\). This layer can be a constructible
  sheaf, rather than a local system. In particular a flat labelled
  coefficient can have zero action at a cutoff.

Transport in the first object is never allowed to turn a nonzero
flat vector into zero. Vanishing at the cutoff means that its
realized map is identity on a whole terminal collar in the actual
finite quotient being used.

If the given filtration quotients act on actual finite-stage local
sheaf models, the conclusion below is ordinary sheaf descent at that
stage. If they are only abstract quotients of an automorphism group,
the intermediate conclusion is a flat quotient torsor. In that
implementation ordinary sheaf descent follows at the final step of
a finite filtration of the actual finite-model automorphism group.
An arbitrary abstract quotient is not assumed to act on a sheaf.

## 2. The exact labelled source-cycle condition

Record all the order-\(n\) defects as a finite codimension-two chain
\[
 C=\sum_\sigma c_\sigma[\sigma],
 \tag{4}
\]
with each panel \(\sigma\) in its specified carrier and with its flat
root coefficient. This must faithfully record the actual meridian
defects, including seams, endpoints, and spatial boundary data.

Closedness is required in the *labelled carrier coefficient complex*.
Explicitly, at each codimension-three face \(\rho\),
\[
 \sum_{\sigma\supset\rho}
    \operatorname{tr}_{\sigma\rho}(c_\sigma)=0.
 \tag{5}
\]
The terms are compared using the supplied degree-zero transport and
the identifications of the labelled carrier pieces. All incidence
signs are one over \(\mathbf F_2\).

Equation (5) is not merely cancellation after forgetting the labels
or after specializing several labels to the same \(t\)-power.
The chosen flowout must preserve these cancellations. For example,
two identified boundary panels cannot be sent along unrelated flows
and then simply declared to cancel.

One can instead work relative to a fixed spatial boundary. In that
case all chain identities below are relative identities, the flowout
must preserve that boundary, and its specified gluing data must be
retained there.

Here is a precise sufficient flowout input:

1. The labelled panels and all their faces admit compatible proper
   analytic, or compact piecewise analytic, flowout maps within their
   carriers. There are finitely many pieces at this cutoff. The
   coefficient is transported by the given flat coefficient system.
2. The maps on common faces agree after the specified label
   identifications. Thus the prism construction defines a linear
   operator \(H\) on this labelled chain complex and a terminal
   operator \(T\).
3. Every realized root map along the flowout belongs to \(G^n\) on an
   entire collar. In the lattice model this requires the appropriate
   uniform positive-gain inequalities, not just a pointwise inequality
   on the support.
4. Every terminal label acts as identity modulo \(G^{n+1}\) on a
   neighborhood of its whole terminal panel. Any spatial boundary
   is either preserved with its prescribed data or contributes the
   same kind of identity panel. There is no omitted boundary entering
   the interior.

The compact analytic data can be replaced by a finite compatible
subdivision throughout. All statements below concern this supplied
finite source and flowout problem.

For a source panel, push forward its product with the oriented time
interval, using mod-two chains and flat coefficient transport.
The prism boundary identity gives
\[
 \partial H(C)+H(\partial C)=C+T(C).
 \tag{6}
\]
This is an equality before forgetting the labels. By (5), the second
term on the left vanishes. By the terminal hypothesis the last term
has zero realized action. Consequently, in the acting coefficient
complex,
\[
 \partial H(C)=C.
 \tag{7}
\]

Finite tangencies cause no exception to (6). In a flow box on a
carrier with smooth source \(\{p=0\}\), the top-dimensional coefficient
is the source coefficient times
\[
 \mathbf1_{\{p(\mathrm{end})>0\}}+
 \mathbf1_{\{p(\mathrm{entry})>0\}}.
 \tag{8}
\]
This includes higher contacts and cusps, by
[the finite-contact calculation](finite_contact_central_wall_response.md).
For several panels use linearity and a common subdivision. Proper
pushforward commutes with boundary; critical values of the flow map
do not produce extra source terms. Set-theoretic counting of a
singular fiber must not replace its top-dimensional degree.

## 3. Repairing the actual transition maps

Refine the finite presentation by the flowout chain \(H(C)\), all its
incidences, and the chosen collars. Give every new artificial facet
of the old presentation the identity transition.

For an oriented dual edge \(e\), let \(b_e\in A_n\) be the sum of
the coefficients of \(H(C)\) crossed by that edge, transported to
the frame at its target. Equivalently, on a subdivision adapted to
the chain, it is just the coefficient on the crossed facet. It has
an actual representative on the collar: multiply the given root
maps there. Their products realize addition in \(A_n\).

If the old lifted transition is \(g_e\), replace it by
\[
 g'_e=(1+b_e)g_e.
 \tag{9}
\]
Here \(1+b_e\) denotes the supplied representative in the next
quotient; no arbitrary lift of an abstract cohomology class is being
asserted. On the reversed edge use the inverse of (9). Thus its
additive correction is
\[
 b_{\bar e}=-\operatorname{Ad}_{g_e^{-1}}b_e.
 \tag{10}
\]
The minus sign is immaterial over \(\mathbf F_2\), but the transport
is essential.

At a dual two-cell \(f\), the old holonomy is \(c_f\in A_n\).
Expanding its corrected product gives exactly
\[
 c'_f=c_f+(\delta_\rho b)_f,
 \tag{11}
\]
where \(\rho\) is the degree-zero action on the coefficient system.
Positive factors have no further conjugation action on \(A_n\);
commutators of a correction with such factors lie in \(G^{n+1}\).
Intersections of two new corrections also have no extra term at this
stage, since \(2n\ge n+1\).

The cellular boundary of a codimension-one wall chain is dual to
this coboundary: the contributions of the small meridian around
each codimension-two panel are exactly its incidence coefficients.
This is a local incidence statement in the common collar model,
with the same transport as in (5). Therefore (7) says
\[
 \delta_\rho b=c,\qquad c'_f=0
 \tag{12}
\]
for every two-cell, as identities of the actual quotient maps on
their collars. In particular the terminal faces have no residual
meridian: their maps were required to be identity as collar germs.

## 4. Why this gives sheaf descent

The collar requirement is substantive. Chain coefficients known
only at generic points would not imply sheaf descent at a joint.
Here all incident factors are actual maps of a common local model,
and (12) is an identity of those maps, including restrictions toward
lower-dimensional strata.

Take a sufficiently small cell neighborhood and choose a reference
chamber. Transport its frame to the other chambers by the corrected
maps (9). This transport is independent of the path: backtracking
uses inverse maps, and every relation in the two-skeleton is (12).
Equivalently, a generic homotopy of chamber paths passes the
codimension-two strata, whose meridians have identity holonomy.
Higher-codimension strata introduce no additional fundamental-group
relations. The common collar model therefore extends the chamber
presentation over the entire neighborhood.

These constructions use finite products of the actual collar maps.
They can be made on a finite refinement carrying those collars and
then compared on overlaps using the same transports. For clarity,
the resulting overlap calculation is the following ordinary descent
calculation. Write \(g_{ij}\) for a lifted map from model \(j\) to
model \(i\), and
\[
 a_{ijk}=g_{ij}g_{jk}g_{ik}^{-1}\in A_{n,i},\qquad
 \rho_{ij}(a)=g_{ij}ag_{ij}^{-1}.
 \tag{13}
\]
The transports \(\rho_{ij}\) satisfy their cocycle equality: the
failure of \(g_{ij}g_{jk}=g_{ik}\) lies in \(A_n\), whose inner action
on \(A_n\) is trivial. Changing a lift by an element of \(G^n\)
does not change this transport.
The wall products just constructed give genuine correction sections
\(b_{ij}\). With \(g'_{ij}=(1+b_{ij})g_{ij}\), their defects are
\[
 a'_{ijk}
   =a_{ijk}+b_{ij}+\rho_{ij}(b_{jk})-b_{ik}=0.
 \tag{14}
\]
Thus the actual isomorphisms \(g'_{ij}\) satisfy the cocycle equality,
and ordinary sheaf descent applies whenever the quotient has the
finite-stage realization specified in §1. All corrections reduce
to identity at the previous level, so its given presentation and
identification are retained.

This does not use acyclicity of contractible open sets for an
arbitrary constructible sheaf, nor surjectivity of a sheaf map on
sections of an arbitrary fixed overlap. The correction sections
are explicit finite wall products on their supplied collars.
The finite refinement is part of realizing those products.

Since the repaired presentation is locally isomorphic to the common
finite local model, the added interfaces and their finite-contact
caustics introduce no new local sheaf singularities at that stage.

## 5. The next defect is closed: the twisted Bianchi identity

After this repair, choose actual lifts to one further level, wherever
such lifts are supplied. The new face products lie in
\(A_{n+1}=G^{n+1}/G^{n+2}\).
Associativity forces their cocycle equation.

Indeed, for four local frames, compare the two parenthesizations of
\(g_{ij}g_{jk}g_{kl}\). Using (13), now at the new order, gives
\[
 a_{ijk}+a_{ikl}
   =\rho_{ij}(a_{jkl})+a_{ijl}.
 \tag{15}
\]
This is the twisted Čech two-cocycle identity. In a cellular wall
presentation it says that the transported face holonomies sum to
zero around each three-cell: the boundary of the complete
codimension-two defect chain is zero. It is often called the
Bianchi identity. It is an algebraic consequence of actual edge
maps and their inverses, not an additional vanishing theorem.

The identity always holds in the realized automorphism coefficient
layer. To conclude that it holds in a more refined action-labelled
carrier complex, the lifts and coefficient comparisons must themselves
be present in that labelled complex. Cancellation only after the
specialization to ordinary \(t\)-coefficients does not provide that
stronger conclusion.

The complete new defect list includes seams that were invisible
at the preceding precision, including old cutoff panels if their
maps cease to be identity at the new precision. Discarding those
terms can make a partial list fail the cycle identity.

## 6. What the lemma leaves for the global construction

The finite-order repair is therefore explicit:
construct the compatible labelled flowout, take its mod-two
top-dimensional coefficients, insert the corresponding order-\(n\)
root maps, and use (12)--(14) for descent. All finite-contact caustics
are included.

The remaining geometric work is to supply the complete labelled
cycle and a proper flowout that respects its boundary identifications,
retains allowable collar maps, and ends with genuine quotient
identities. Degree-zero transport must be included rather than
treated as central. Near ramification one must additionally supply
the local models and the comparisons with the unramified collars.
Associativity proves that the next obstruction is closed; it does
not make that obstruction a boundary or supply these flowout data.
