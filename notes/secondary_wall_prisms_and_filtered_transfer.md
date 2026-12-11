# Secondary walls, Picard--Lefschetz transport, and finite perturbation

September 2, 2026.

There is a concrete codimension-three consistency identity: transporting
a composite root through a primary Picard--Lefschetz comparison agrees
with transporting its inputs and then composing. This identity holds in
the actual Milnor Hom spaces, with the actual connector labels. It is
not an identity obtained only after forgetting the labels.

There is also a finite homotopy-transfer construction for a supplied
carrier coefficient complex whose off-diagonal packet changes have a
uniform positive action increment. It sums finitely many compositions
of proper flow prisms and actual packet maps. Thus this input would
avoid counting individual gradient trees. The last section explains
which part of that input the current general-surface construction
still lacks.

## 1. The first secondary-wall/primary-wall move

Work in one actual common Milnor model, and use its finite cohomology
spaces \(V_0,V_1,V_2,V_3\). Let
\[
 A:V_0\longrightarrow V_1,\qquad
 B:V_1\longrightarrow V_2,\qquad
 P:V_2\longrightarrow V_3
 \tag{1}
\]
be homogeneous actual maps. Write the same letters for their
off-diagonal embeddings in the endomorphism algebra of
\(\bigoplus_iV_i\), including their \(t\)-powers. Assign genuine
connector labels \(\gamma_A,\gamma_B,\gamma_P\).

Suppose the primary comparison is \(C=1+P\). In these matrix
positions \(P^2=0\), \(AP=PA=BP=0\), and
\[
 C A C^{-1}=A,\qquad C B C^{-1}=B+PB.
 \tag{2}
\]
The secondary map produced from \(A,B\) is \(BA\). Transporting it
across the primary gives
\[
 C(BA)C^{-1}=BA+P(BA).
 \tag{3}
\]
Transporting the inputs first gives
\[
 (CBC^{-1})(CAC^{-1})
       =(B+PB)A=BA+(PB)A.
 \tag{4}
\]
The new tertiary terms agree, because
\[
                         P(BA)=(PB)A.
 \tag{5}
\]
Both sides have the connector obtained by concatenating the same
three specified connectors, with label
\(\gamma_P+\gamma_B+\gamma_A\).

These are actual Hom compositions. For example, if \(P\) is a
Picard--Lefschetz path slide between two Morse pieces of one
ramified Milnor block, it is the dual relative-cohomology path
slide, and \(A,B\) are transported in those same cohomology
frames. Holding their numerical entries fixed while changing
the frame would not be (2).

Geometrically, (3)--(5) compare the two resolutions of a family
of joints: form the \(BA\) secondary wall and pass it through
the \(P\) primary wall, or pass the \(B\) wall through \(P\)
first and then form the secondary wall with \(A\). The two
tertiary boundary contributions coincide. Over \(\mathbf F_2\)
they cancel in the boundary sum of the corresponding
codimension-three move.

This checks the coefficients of that move. Identifying the
geometric prisms on their common faces is a further geometric
requirement; the matrix identity by itself does not move a
wall support.

There is an actual prism consequence in a common unramified
root chart. Suppose the incident primary and secondary walls
are given by finitely many actual pieces, with their ordinary
collar maps, and include all the joint panels incident to the
codimension-three face in question. The tertiary defect is a
two-chain in the \(30\)-carrier. Its two contributions at the
common one-dimensional face have coefficients \(P(BA)\) and
\((PB)A\); (5) makes their sum zero.

Apply the same \(30\)-root field to every panel of that complete
tertiary chain. The two copies of the face have the same
endpoint indices, the same concatenated label, and the same
initial point on the resolved cover. Their face prisms are
therefore literally the same flow map, not two flows selected
from the different parenthesizations. The proper prism
identity cancels these faces. Finite tangencies or caustics
of the resulting flowout contribute no additional boundary.

At this step the \(30\)-block is central in the four-block
unitriangular algebra. Its flowout is consequently an actual
central wall correction on any region where the supplied
strict gain and terminal-collar conditions hold. This proves
the geometric codimension-three move for those given finite
pieces. It does not assume that two unrelated incoming faces
already have the same coefficient: their necessary difference
is the explicit tertiary term in (3)--(4).

## 2. Whole packets and common refinements

Let \(\{i_\rho p_\rho\}\) be an actual complete decomposition of
an intermediate Milnor space, supplied by regular value cuts.
Thus
\[
 p_\rho i_\sigma=\delta_{\rho\sigma},\qquad
                    \sum_\rho i_\rho p_\rho=1.
 \tag{6}
\]
For example,
\[
 PBA=\sum_\rho(Pi_\rho)(p_\rho BA).
 \tag{7}
\]
Refining another intermediate block gives a double sum. The
two orders of refinement give the same double sum, by (6)
and associativity. These are equalities of the actual relative
cohomology maps, including simultaneous packets; no individual
Morse summand is selected at a coalesced point.

For arbitrary supplied incoming matrices, the same statement
can be expressed without expanding every root:
\[
 \operatorname{Ad}_C(UV)
       =\operatorname{Ad}_C(U)\operatorname{Ad}_C(V).
 \tag{8}
\]
Factor the two sides into the same allowed ordered packet
groups. Polynomial uniqueness of finite block factorization
identifies every factor, not just their total product.
Composing several such changes gives the same conclusion.

The [incoming/outgoing transfer](cusp_incoming_outgoing_cohomological_transfer.md)
is an explicit example: it reconstructs a whole Hom coefficient
as the sum of its complete incoming projections, then projects
onto the outgoing packets. Equation (6) is precisely why
successive complete transfers and refinements agree.

Accordingly, once the incoming matrices and common Milnor
comparisons are present, codimension-three and higher
reparenthesization or refinement does not introduce a new
independent numerical coefficient. This does not assert that
arbitrarily prescribed incoming faces have a compatible total
matrix.

## 3. A precise finite perturbation theorem

The following criterion is useful because its conclusion is
an actual cochain homotopy, and its extra input is a finite
triangular matrix condition, rather than the assertion that
every cocycle is a boundary.

Fix an action band \([a,b)\) with \(a>0\). Work with the
geometric carrier cochain convention
\[
 C^q=\{\text{finite labelled chains of dimension }4-q\},
 \tag{9}
\]
or a compatible cellular model. Action at least \(b\) is
discarded in this band. All chains, all face maps, and all
coefficients here are retained before specialization of
distinct complex labels.

Assume the following concrete data have been constructed.

1. The underlying root complex \((C,d_0)\) is the direct sum
   of the flat root-coefficient complexes on their genuine
   positive action covers, relative to action at least \(b\).
   The diagonal degree-zero transports have already been
   included in these flat root systems.
2. Its forward root flows are the proper finite-source flows
   of the [resolved-cover theorem](resolved_galois_positive_action_flow.md).
   They stay in the allowed region. Their terminal maps are
   taken strictly past \(b\), and consequently act as zero
   on an entire terminal collar of the band.
3. In a supplied finite actual packet presentation, the full
   differential has the form
   \[
                              D=d_0+\Delta,\qquad D^2=0.
   \tag{10}
   \]
   Here \(\Delta\) is given by the off-diagonal entries of
   the actual packet incidence maps. The equality \(D^2=0\)
   is checked using their full Hom compositions and
   common-face comparisons, as in §§1--2.
4. Every nonzero term of \(\Delta\) raises action by at least
   one common \(\delta>0\). All these terms are actual maps
   on their indicated collars. The root prism preserves
   the action filtration.
5. Each finite composition below has a compact subanalytic
   support, with the stated common-face comparisons.
   This holds, for example, for a fixed finite sequence of
   proper analytic root prisms and the supplied finite
   subanalytic packet maps. Arbitrary unbounded-time
   analytic flowouts are not being used.

Conditions (10) and the gain bound can be read from the
finite packet incidence matrices. They are more than
knowing the dimensions of their stalks, and more than
knowing the set of candidate carriers.

**Finite perturbation theorem.** Under these hypotheses there
is an explicit action-preserving operator \(H:C^q\to C^{q-1}\)
with
\[
                         DH+HD=1.
 \tag{11}
\]
For a finite source it is a finite sum of proper prisms
and actual packet maps. One common finite subanalytic
refinement realizes all terms.

### Construction of the root contraction

Forward flow to action \(b+\rho\), with any fixed
\(\rho>0\), gives the prism identity
\[
                         d_0h+hd_0=1
 \tag{12}
\]
in the relative band. The terminal map is zero there.
The time depends on the starting action; the proper
finite-source flow theorem applies since the action
interval is bounded. The extra \(\rho\) provides the
terminal collar required for an actual lattice map.

One may normalize the contraction by replacing it with
\[
                              h_0=hd_0h.
 \tag{13}
\]
Then
\[
 d_0h_0+h_0d_0=1,\qquad h_0^2=0.
 \tag{14}
\]
For the second assertion, (12) implies \(d_0h^2=h^2d_0\);
hence
\(h_0^2=h(d_0h^2d_0)h=0\).
The normalization still preserves action and uses only
finitely many proper prism and face operations.

### The finite formula

The operator \(\Delta h_0\) raises action by at least
\(\delta\). Thus it is nilpotent in the width-\((b-a)\)
band. Put
\[
 R=(1+\Delta h_0)^{-1}
   =\sum_{j=0}^{L}(\Delta h_0)^j,\qquad
 H=h_0R,
 \tag{15}
\]
where \(L\delta>b-a\). All signs are positive over
\(\mathbf F_2\).

Here is a direct verification, avoiding any convergence
argument. Since \(Rh_0=h_0\), one has \(H^2=0\).
Using \(d_0h_0=1-h_0d_0\) and
\(R\Delta h_0=1-R\) also gives
\[
                              HDH=H.
 \tag{16}
\]
As \(D^2=0\), the operator \(P=DH+HD\) is idempotent.
By (14)--(15), \(P\) differs from the identity by a
strictly action-raising, and hence nilpotent, operator.
An idempotent with this property is the identity:
write \(P=1+E\); idempotence gives \(E^2=E\) in
characteristic two, and nilpotence forces \(E=0\).
This proves (11).

There are finitely many terms in (15), independently of
how many individual geometric histories might represent
one coefficient. Each term is a composition of the
supplied proper analytic maps. Their finitely many images
and incidences admit a common finite subanalytic refinement.
No parity of an infinite set of trees is assigned.

## 4. The actual central correction obtained from the formula

Suppose the current finite-model transition maps are flat
at the preceding filtration order. Their next defects,
faithfully recorded in the coefficient complex of §3,
form a degree-two cocycle \(c\):
\[
                                 Dc=0.
 \tag{17}
\]
For defects of actual transition maps, this equation is
the twisted Bianchi identity. Keeping the true labels
and the packet comparisons in the coefficient complex
is essential to interpreting it as (17).

Set
\[
                                 b=Hc.
 \tag{18}
\]
Equation (11) gives \(Db=c\). The terms of (18) are
actual finite wall maps on collars by the hypotheses.
Multiplying the old transitions by their corresponding
central correction factors \(1+b\) therefore removes
the defect at the next order, by
[the central repair calculation](finite_order_central_wall_repair.md).

This is the finite filtered Maurer--Cartan calculation
without exponential or logarithm series. In an
associative cochain model, curvature is
\(Dq+q^2\); its first surviving filtered part is closed,
and (18) removes it. The next curvature has higher
filtration because every product involving the
correction and a positive lower-order term gains one
more filtration step.

Repeating for a finite filtration gives ordinary descent
on the specified finite local lattice models, provided
the same concrete carrier/prism hypotheses are verified
at each step. Those hypotheses concern the coefficient
complex and the actual maps; they do not assume that
the incoming cocycle has already been neutralized.

## 5. Which part is still missing on a general surface

The source-metric geometry now proves proper finite-time
prisms for each scalar root from a compact positive-action
source. The packet calculations prove (5)--(8), including
the complete incoming/outgoing operators at a cusp.
The small-action construction also gives a
[global truncated cohomological seed](uniform_small_action_cohomological_seed.md).

These facts do not yet construct the complex and the
splitting (10) required by the perturbation theorem.
Three distinctions must remain explicit.

First, an entire Milnor packet is an actual Hom space with
coarse-bin restriction maps. Identifying it with a sum of
flat root lines and a differential across their carriers
is a further construction. At a coalescence, those
restriction maps cannot be replaced by independently
chosen scalar root values.

Second, a uniform \(\delta>0\) is available only after
the relevant packet conversions and their common compact
region have been controlled. Near ramification, primary
Stokes gains can tend to zero. Finiteness of the list of
labels does not give a positive minimum for these gains
on a nonclosed stratum approaching that zero set.
Whole-block Milnor transfer is the appropriate local
operation there, but a single such transfer does not
by itself identify the different rootwise flow prisms
on all of its faces.

Third, the geometric source has to faithfully represent
the actual next descent defect. A projected packet
class is not automatically the original class in the
actual gain quotient. Equation (17) may not be asserted
in a finer labelled carrier complex merely because it
holds after forgetting labels or projecting matrices.

Thus the first codimension-three numerical consistency
move is proved, and (15) supplies a finite coefficient
construction once a triangular carrier complex is
realized. Finite subanalytic carriers and local
factorization alone do not yet verify that realization
for every general-surface Milnor seed.
