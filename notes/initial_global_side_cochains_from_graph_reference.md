# Initial side cochains from the global graph reference

September 2, 2026.

The initial spatial-anchor problem can be avoided. On the
unramified graph locus there is one explicit global reference
sheaf, with its genuine period transports. Comparing every
ancestor to that same reference gives a strict pointwise
cocycle on every common graph chamber. Its initial error
cochain has actual closed-side extensions. Those extensions
agree on spatial overlaps by uniqueness, so their triple
identities require no independent choice of an anchor.

This statement concerns the initial narrow positive band. It
does not supply current-order reference agreement after an
arbitrary sequence of corrections. It also does not identify
different ancestors' full complex-value sheaves.

## 1. The initial data and precision

Use the finite actual ancestor presentation of
[the initial Stokes note](initial_finite_stokes_presentation.md).
In particular the local models have actual finite cohomology
descriptions, specified endpoint maps on their Milnor domains,
and the prescribed primitive and circle recuts. We use preferred
full-star extensions as the lifted comparison maps. An arbitrary
ordinary higher-order comparison is not substituted for them.

Decrease the positive comparison bound if necessary, and choose
\[
             0<a<b<1,\qquad b\le 2a,
             \qquad b-a<\delta,\qquad a\le\epsilon_0.
\tag{1}
\]
Here \(\epsilon_0\) is the uniform bound comparing preferred
chamber maps, and \(\delta\) is a positive bound for the
retained inter-block factors on the complete packet stars.
Internal zero-gap changes are retained inside their whole
Milnor blocks. Such a narrower initial band is allowed by
the finite-cover construction. Taking, for example,
\(\epsilon_0<1/3\) ensures that its first doubling remains
below the first integer.

The restriction \(b<1\) has a precise use. At an equal
spectral endpoint, the genuine real action is an integer.
There are consequently no active equal-endpoint terms in
this band. Every nonzero central coefficient needing a
ramified extension belongs to a pair of distinct source
points. Periodic and diagonal terms of the actual matrices
are still retained; this observation only locates their
classes outside the present gain subquotient.

## 2. A global graph reference retaining the period line

Write \(X^\circ=X\setminus D\) and
\(Y^\circ=\pi^{-1}(X^\circ)\), so
\(\pi:Y^\circ\to X^\circ\) is finite etale. Put
\[
 \Gamma=\operatorname{Per}(\lambda_Y)+\mathbf Z,
 \quad \Gamma_0=\ker(\operatorname{Re}:\Gamma\to\mathbf Z),
 \quad A=k[\Gamma_0],\quad
 \mathsf R=A[[T]],\quad \mathsf K=A((T)),
 \qquad k=\mathbf F_2.
\tag{2}
\]
We write \(e^\gamma=T^{\operatorname{Re}\gamma}
e^{\gamma-\operatorname{Re}\gamma}\). All deck monomials
are units in \(\mathsf K\). No purely imaginary difference
\(1-e^\kappa\) is inverted.

There is a rank-one flat \(\mathsf K\)-sheaf on
\(Y\times S^1\) with monodromy
\[
       (\ell,m)\longmapsto
              e^{\int_\ell\lambda_Y-m}.
\tag{3}
\]
Here \(m\) is the increasing-circle winding number. For
clarity, on an abelian cover with primitive \(H\), a deck
transformation acts on flat coordinates by
\[
 (\widetilde y,s,v)\longmapsto
 \bigl(\ell\widetilde y,s+m,
                    e^{m-\int_\ell\lambda_Y}v\bigr).
\tag{4}
\]
Its parallel monodromy is the inverse factor, namely (3).
The lattice
\[
       T^{\lfloor s-\operatorname{Re}H(\widetilde y)\rfloor+1}
                         \mathsf R
\tag{5}
\]
is equivariant for (4). Indeed its exponent changes by
\(m-\operatorname{Re}\int_\ell\lambda_Y\), and the
remaining factor in (4) is a unit of \(A\). Thus (5)
descends to an ordinary rank-one staircase lattice
\(\mathcal L\) on \(Y\times S^1\).

Define the reference only on the unramified base by
\[
       \mathcal M=(\pi\times1)_*
                   (\mathcal L|_{Y^\circ\times S^1}).
\tag{6}
\]
This is the global direct sum of graph models, with the
actual sheet permutations and period factors. Its geometric
period is \(T\), and its increasing-circle holonomy is
\(T^{-1}\). It is not asserted to be a quantization across
the branch divisor.

Its normalized coefficient line on the lifted spectral
graph has monodromy
\[
       \ell\longmapsto
          e^{\int_\ell\lambda_Y
                     -\operatorname{Re}\int_\ell\lambda_Y}.
\tag{7}
\]
This is the same residual action line used in the local
coefficient Milnor construction. In particular the graph
reference has not trivialized imaginary period transport.

## 3. The initial comparisons and their gain bound before specialization

Trivialize the line (7) on each retained contractible source
ball. The actual local Milnor model over \(\mathsf R\) is
then its finite \(k\)-cohomology model extended to these
coefficients, followed by the prescribed periodization.
The endpoint maps and homotopies in
[the universal-label construction](universal_action_labels_for_local_comparisons.md)
identify this description on common central critical
neighborhoods. Quadratic comparison, critical excision,
and the regular cap restrictions retain those coefficient
transports.

Remove from \(X^\circ\) the finite union of the actual
retained ancestor wall lists, and call the complement
\(G\). On a common fine chamber \(C\subset G\), the
full finite cap decomposition supplies an actual map
\[
       B_{i,C}:\mathcal M|_{U_i\cap C}
                         \xrightarrow{\sim}F_i|_{U_i\cap C}.
\tag{8}
\]
It includes the constant bottom and every original-real
height, and therefore is an isomorphism of full circle
lattices. It is not just a microlocal or vanishing-cycle
identification. Changes in its graph coordinates are the
permutations and genuine monomials of (6).

The uniform central-residue estimate also holds before
specialization to ordinary \(k[[t]]\). To see this, apply
the actual central critical comparison with the coefficient
line (7). The preferred maps have the same map on every
central active residue, with its prescribed monomial
transport. Their relative matrix is therefore the identity
on those residues over \(A\), not only after augmenting
\(A\to k\). In an adapted central chain basis, every
remaining monomial has strictly positive real gain. The
same finite minimum of integer-translated central height
differences and the same min--max estimate as in
[central value excision](central_cluster_value_excision_and_uniform_comparisons.md),
Sections 7--8, give the uniform bound.

Thus choose the actual maps \(g_{ij}\) on the finite pair
overlaps among the preferred full-star extensions. With
the indicated genuine transports they satisfy
\[
 g_{ij}g_{jk}g_{ik}^{-1}-1\in I_{\epsilon_0},
 \qquad
 g_{ij}h_{ij,C}^{-1}-1\in I_{\epsilon_0},
\tag{9}
\]
over the labelled coefficients, where
\[
                         h_{ij,C}=B_{i,C}B_{j,C}^{-1}.
\tag{10}
\]
The finite pair-overlap refinement is the one in the cited
central-value note. The specified source-ball coefficient
transports are essential to this argument. Ordinary
equality after specializing two different imaginary labels
would not prove (9).

No full complex-value comparison between different
ancestors was used here. The maps (8) come from each
ancestor's own full cap cochains. Equality on the common
central active residues is what extends their preferred
real-lattice matrices and proves (9).

## 4. A strict physical-chamber cocycle has no spatial anchor

Because the domain of every map in (8) is the SAME sheaf
\(\mathcal M\), the maps (10) obey
\[
                  h_{ij,C}h_{jk,C}=h_{ik,C}
\tag{11}
\]
on every common chamber. The identity is literal before
taking any quotient. In local graph frames it reads
\[
 h_{ij,C}=B_{i,C}P_{ij}B_{j,C}^{-1},\qquad
                        P_{ij}P_{jk}=P_{ik},
\tag{12}
\]
where \(P_{ij}\) retains all genuine period recuts.
Thus (11) is invariant under sheet permutations, phase
recuts, and changes of local trivialization of (7).

There is consequently one physical-chamber cochain on the
original spatial overlap cover:
\[
 u_{ij}|_C=[g_{ij}h_{ij,C}^{-1}-1]\in I_a/I_b,
 \qquad
 c_{ijk}=[g_{ij}g_{jk}g_{ik}^{-1}-1].
\tag{13}
\]
It is not a collection of independently anchored star
cochains. Equation (9) makes every value in (13) a genuine
current-gain coefficient, with an actual full-star lift.
Since products of two such errors lie in \(I_{2a}\),
(11) gives on \(G\)
\[
                              \delta_\rho u=c,
\tag{14}
\]
where \(\rho\) is the descended coefficient transport.
All equations hold in genuine coefficient frames before
specialization. Finite matrices, their actual inverses,
and the given reference transports retain the full period
terms in these equations.

## 5. The actual side extensions glue

For a fixed genuine mode, the exact panel calculation in
[the closed-side extension note](bandwise_closed_side_extension_for_complete_wall_data.md),
Section 2, applies to (13). The current coefficient has
no inhomogeneous jump across another mode's wall. Across
its own wall the jump is the actual complete zero-bin
coefficient. Internal changes act on the whole Milnor
spaces with their actual cohomological comparisons.
All needed maps and higher-gain relations are restrictions
of the finite whole-star maps in (9) and (13).

The coefficient sheaves used here are the actual base
gain-band quotients
\[
 \mathcal C=I_a/I_b,\qquad
 \mathcal E_\pm
   =I_a/\bigl(I_b+(I_a\cap\mathscr H_\mp)\bigr).
\tag{15}
\]
For the finite supplied labelled system, use
[the angular band-descent theorem](global_angular_band_descent_from_current_walls.md),
Sections 2--4. On a fine graph chamber the adjoint
transports of \(g_{ij}\) and \(h_{ij,C}\) agree in the
current band. Consider the ACTUAL map from a source
strict-negative kernel, through \(\operatorname{Ad}_{g_{ij}}\),
to the target positive-side quotient. Its target already
exists locally. On every complete positive-side graph
test cone it is zero, because the matched graph transport
preserves the genuine complex action. Strict-side detection
therefore makes this map zero through ramification too.
Use the other sign and the inverse comparison to identify
both kernels. The same detection argument extends the
labelled graph cocycle for the given coefficient maps.
Thus their quotients glue as the BASE sheaves (15).
This uses (9) before specialization; it neither asserts
that all full ancestor projectors intertwine nor glues
complexes on \(X\times\mathbf C\).

On each complete packet star apply the closed-side
extension theorem to the physical-chamber values (13).
Its direction has the required imaginary sign and
strictly negative real derivative. Its complete final
face has \(I_a=H\), \(I_b=0\), and all critical pairs
on the chosen strict side. The terminal value is already
the value of (13), and higher-gain relations transport
backwards. This gives actual extensions
\[
                        \beta_{\pm,ij}\in
                                  \mathcal E_\pm(U_{ij}).
\tag{16}
\]
Where further local refinements are used, the extensions
agree on overlaps: both extend the same physical-chamber
cochain, and an actual side germ is detected on its
complete strict-side test cone. In the present band all
active source pairs are separated by Section 1, so this
argument includes ramification and the threshold faces.
The resulting cochains (16) are therefore globally
indexed on the original overlap cover.

Apply the same detection statement to (14). Both its
extended sides are actual sections of the same side
sheaf on every triple overlap, and they agree on the
complete strict-side graph tests. Hence
\[
             \boxed{\quad
             \delta_\rho\beta_+=q_+c,\qquad
             \delta_\rho\beta_-=q_-c .\quad}
\tag{17}
\]
These are the actual initial side neutralizations. No
primitive of \(c\), global ambient quantization, or
global full-value object was assumed in constructing
them.

## 6. How this cancels the old spatial-anchor term

The nonzero loop from independently chosen anchors has
not become a literal identity. There is instead an
explicit comparison to the cochains just constructed.

On a packet star \(U_s\), retain its old fixed reference
\(r^s\) and an available local anchor \(j_s\). For a
physical chamber \(C\), set
\[
 v_i^{C,s}=
   [h_{i j_s,C}(r^s_{i j_s})^{-1}-1].
\tag{18}
\]
This is again a finite family of actual whole-star
initial-gain maps. The current-sector ratio identity
gives
\[
                  \delta_\rho v^{C,s}=u|_C-u^s.
\tag{19}
\]
Extend its two side classes by the same procedure,
obtaining \(w_{\pm,s}\). Uniqueness and (19) imply
\[
       \delta_\rho w_{\pm,s}
                   =\beta_\pm|_{U_s}-\beta_\pm^s.
\tag{20}
\]
Then on overlaps of packet stars put
\[
                   s_\pm^{ts}=w_{\pm,s}-w_{\pm,t}.
\tag{21}
\]
These satisfy exactly
\[
 \delta_\rho s_\pm^{ts}=\beta_\pm^t-\beta_\pm^s,
                \qquad \delta_{\rm spatial}s_\pm=0.
\tag{22}
\]
The second equality telescopes in actual side sheaves.
Thus, for the old anchor classes \(a^{ts}\) and
\(k=\delta_{\rm spatial}a\),
\[
           z_\pm^{ts}=s_\pm^{ts}-q_\pm a^{ts},\qquad
           \delta_{\rm spatial}z_\pm=-q_\pm k.
\tag{23}
\]
This retains, and cancels by a specified homotopy, the
loop in Section 5 of
[the current-sector note](current_sector_neutralizations_and_packet_defect.md).
It does not assert that the independently anchored loop
was already zero.

## 7. Period and later-order scope

A genuine diagonal loop of real action one remains a
real action-one term of the full matrices. The graph
reference transports (3)--(4) do not replace it by the
identity. It is absent from the band in (1) only because
that band lies strictly below one. At a band meeting
the first integer, diagonal cap residues require their
actual equations; their vanishing does not follow from
this initial proposition.

Likewise, at a later order the original preferred
\(h_{ij,C}\) need not agree with the corrected \(g_{ij}\)
modulo the current \(I_a\). Formula (13) then fails to
be a current-order cochain. The proof above must not be
reused by resetting the reference after a correction.
Later use requires the corresponding updated physical
chamber reference and its actual side and boundary
homotopies at that precision.

The positive result is therefore specific: the initial
preferred finite presentation supplies coherent global
strict-side data, with genuine period transport, without
making independent spatial anchor choices. Availability
and compatibility of later corrected references remain
separate from this initialization.
