# Unrestricted spectral realization: current proof status

Updated 6 September 2026.

## Objective and scope

Let X be a smooth projective complex surface and V a semisimple local
system over a p-adic local field. Prove that its building spectral datum
is the Hitchin datum of a semisimple complex local system. The datum
includes all generic multiplicities. No normality, reducedness, or
singularity restriction on the spectral surface is permitted, and the
objective imposes no large-prime restriction.

The objective is not proved. In particular, none of the conditional
quantization results below is being treated as an arithmetic construction.

## Current focused continuation: the isolated quintic cone

The user asked to resolve the specific whole reduced multiplicity-one
quintic germ \(Y_5=(u^5,u^4v,uv^4,v^5)\). The
[combined proof](quintic_cone_exclusion.md) now establishes two results.

1. **There is no clean complex rank-one microlocal extension on the
   whole quintic cone.** The weight-one action \((3,2,-1,-2)\)
   supplies the real-to-complex contact enhancement. The commuting
   symplectic torus \((5,3,-3,-5)\) acts on its canonical regular
   lattice. Its orbit circle lifts to a nullhomotopic loop on
   \(\mathbf C^2\setminus\{0\}\), so the equivariance has no
   unaccounted return. Completion gives one free
   \(\mathbf C[[Z,h]]\)-module in every torus weight, where \(Z=ad\).
   The Weyl relations force the exponent \(\epsilon_k\in\{0,1\}\)
   of \(Z\) in the \(a\)-action to satisfy
   \(\epsilon_{k+3}=\epsilon_k\) except at at most one integer.
   Every finite-colength symbol inside a normalization character
   module has \(\epsilon_k=0\) at the positive end and
   \(\epsilon_k=1\) at the negative end. At least two residue
   classes modulo three cannot make that change. This is a
   contradiction. The proof covers non-CM symbols and avoids
   both a Hodge-enhancement assumption and an exponential-module
   algebraization argument.

2. **The fixed polarized quintic model cannot arise from an actual
   building norm map in sufficiently large residue characteristic.**
   Its one-phase residue is an ordinary subsheaf of a constant
   five-dimensional space, with the fixed positive-front support.
   A fixed finite triangulation and integral perfect Morse tests
   give a finite-type existence problem over \(\mathbf Z\).
   Its complex fiber is empty by item 1, so only finitely many
   positive characteristics can occur. The exceptional set is
   uniform over finite residue-field extensions and germ radii.
   No explicit prime bound or assertion about the exceptional
   primes is supplied. Uniformity under arbitrarily varying
   nonlinear symplectic identifications or polarizations is not
   included in this fixed-front statement.

The [equivariance and completion proof](quintic_torus_equivariance_and_weight_lattices.md)
and [elementary recurrence](quintic_torus_weight_obstruction.md)
were independently cross-audited. The
[fixed-front arithmetic argument](quintic_fixed_front_large_prime_exclusion.md)
is a separate input; a chosen character of the smooth finite-field
microline is not treated as a lift of the singular object.

This resolves the fixed-model large-prime quintic test. It does not
prove the unrestricted all-prime projective objective. In particular,
intersecting additional components and higher multiplicities are not
covered by this rank-one local argument.

## Previous continuation: mixed-character quantization and all transverse degree-three components

The preceding goal turn made **progress**: the local mixed-character
phase construction and the relative half-form audits were saved.
This continuation checked those files against the primary source,
established a relative conductor test, and then proved a stronger
local analytic quantization theorem which does not require product
splitting. The unrestricted projective objective remains active and
unproved.

1. **Every immersed transverse normalization component has a formal
   quantization on its whole divisor tube, for arbitrary ramification.**
   After the normalization-label cover, write \(z=u^e\), and
   subtract the closed invariant mean. Immersion gives a normalized
   primitive with divisor \((e+1)\widetilde D\). Consequently
   \[
     S=\mathcal O_\Sigma(-\widetilde D),\qquad
     S^2\simeq\omega_{\Sigma/B}.
   \]
   The [primitive construction](smooth_normalization_primitive_halfcanonical_quantization.md)
   and [independent half-form audit](relative_half_form_untwisted_simple_quantization.md)
   check the actual relative gerbe cancellation and the order-zero
   transition maps in D'Agnolo--Schapira. These maps glue a coherent
   integral lattice, not only a Laurent object. Finite projection
   gives a formal connection with central symbol \(\pi_*S\).
   Several primitive deck characters are allowed. A separate
   [explicit local phase](local_mixed_character_phase_quantization.md)
   has critical equation \((z-u^e)p_u=0\); when \(p_u\) is a
   unit, fixed-neighborhood holomorphic division proves that its
   formal twisted de Rham cokernel is free of rank \(e\).

2. **A new analytic matrix construction quantizes nonimmersed
   normalization components of arbitrary degree when their centered
   normal order is \(em+1\).** The
   [cyclic-coefficient theorem](cyclic_residue_normalization_quantization.md)
   retains the exact normalization Higgs module. Its matrices have
   \(A=z^mC\), \(B=z^{m+1}D\), with \(C\) cyclic even at
   \(z=0\). Closed eigenforms make
   \(F=(B_z-A_s)/z^m\) trace-orthogonal to the centralizer of
   \(C\). The constant-rank commutator map therefore solves
   \([C,Q]=-F-[P,B/z^m]\) holomorphically for \(Q\) as an
   affine function of \(P\). Cauchy--Kovalevskaya solves the
   remaining equation \(P_s=Q_z+[P,Q]\). Thus
   \[
       \nabla_\hbar=\hbar(d+P\,dz+Q\,ds)+A\,dz+B\,ds
   \]
   is exactly integrable and linear in \(\hbar\), with analytic
   base coefficients. This is a local analytic theorem, not just
   a finite-order formal calculation. Its two-variable Cauchy
   problem uses the surface hypothesis.

3. **Every transverse degree-three component is now locally
   quantizable, including arbitrary mixed characters and nonplanar
   singular edges.** The first centered normal order is either
   \(3m+1\) or \(3m+2\). The former is covered by item 2.
   In the latter case, put \(c=p/z^m=u^2a\) and use the
   intermediate rank-three algebra
   \(R[c]=R[u^2]\subset\mathcal O_{u,s}\), where
   \(R=\mathcal O_{z,s}\) and \(u^3=z\). Its conductor is
   \(u^2\mathcal O_{u,s}\). Closedness places
   \(q/z^{m+1}\) in that conductor, so both Higgs operators
   preserve this algebra. Multiplication by \(c\) is cyclic
   in its monogenic basis, and item 2's matrix criterion applies.
   The symbol in this second case is the intermediate algebra,
   rather than the normalization module. Its generic field and
   multiplicity are unchanged. Direct sums handle all local
   components and all prescribed generic multiplicities. No
   descent of these Cauchy solutions around the whole divisor
   has been proved.

4. **The relative conductor also gives an explicit splitting test,
   and its failure has been separated from quantization failure.**
   In the [conductor note](relative_conductor_divisorial_quantization_criterion.md),
   for \(A=R[p]\subset B=\mathcal O_{u,s}\), the exact
   trace-dual formula is
   \[
      (A:B)=\frac{P_\xi(p)}{e u^{e-1}}B,
      \qquad P(\xi)=\prod_{\zeta^e=1}(\xi-p(\zeta u,s)).
   \]
   It proves joint analytic membership of \(q\) in the plane
   ring when its order is at least the conductor. After normalizing
   the leading coefficient, a coprime leading pair \((e,k)\)
   splits whenever \((e-2)(k-2)\le4\). The family
   \(p=u^7+su^8\), \(q=3u^{11}/11\), \(z=u^3\)
   has embedding dimension four along its singular edge and
   fails that splitting test, despite an actual descended
   holomorphic primitive. Item 2 nevertheless quantizes its
   normalization module, providing an explicit nonsplit example
   beyond the older product construction.

5. **Matching a fixed smooth microline requires its actual meridian.**
   The [matching note](immersed_divisor_fixed_microline_matching.md)
   identifies the coefficient relative to the primitive-defined
   extending reference. Its meridian is
   \(\rho_S=(-1)^{e-1}T^{\mathrm{raw}}\), so separate simple
   extension requires \(T^{\mathrm{raw}}=(-1)^{e-1}\).
   The actual clean arithmetic object forces this if its entire
   local support is one smooth component. It does not imply a
   splitting over intersecting smooth components. An explicit
   clean complex four-line gallery has finite normalized
   meridians \(\zeta,\zeta^{-1}\ne1\) on two intersecting
   graphs. This is a verified microlocal example; arithmetic
   occurrence is not claimed. The note keeps changes of
   half-form reference and the characteristic-two sign explicit.

The half-form, conductor, and matrix arguments were independently
audited. In particular the matrix proof uses the ambient trace
pairing and constant rank; it never inverts the degenerate trace
pairing on a nilpotent centralizer. Both curvature equations and
the Cauchy theorem's analytic hypotheses were checked separately.
The degree-three conductor identity and its elementary change of
basis were checked independently as well. Direct checks of all
eight new or changed notes passed for local links and anchors,
actual TeX math delimiters, spacing-command escaping, and
whitespace; the checks read the untracked files themselves.

The remaining problem is still to construct a compatible global
complex quantization and integral lattice for the actual spectral
cycle. The local results do not identify their microlines with the
arithmetic ones or glue them to one smooth-complement object.
General higher ramification outside the cyclic-coefficient condition,
the exceptional surface points, and global matching remain
unresolved. The new direct constructions use closedness of the
spectral forms; their algebraic and analytic steps do not themselves
use a p-adic representation.

## Previous continuation: direct holomorphic quantization near generic divisors

The preceding goal turn made **progress**: the saved divisor descent,
cyclic semisimplification, and small line-gallery constructions were
completed and independently audited. This continuation closes the
remaining line-gallery monodromy case and, more directly, constructs
holomorphic connection families near a larger class of generic
spectral divisors. The unrestricted projective theorem remains active
and unproved.

1. **Every double line gallery now has an exact equivariant lift with
   finite transverse monodromy, in every characteristic.** The
   [even-cut theorem](even_cut_double_gallery_exact_boundary_lifts.md)
   treats all remaining even-only cuts, including wild cut order.
   With seed length \(d\), cut order \(q\), and closing matrix
   \(g^q=sI\), its exact determinant formula is
   \(T=sB^q\). An internal seed line with distinct neighbors makes
   \(B\) a fractional-linear coordinate, so one imposes
   \(\widehat B=[B]\), with no division by \(q\).

   If no such internal line exists, the seed block alternates between
   two lines and \(g\) fixes one of them. A primitive eigenvector of
   the lifted finite-order matrix supplies an invariant line with
   the required reduction after total ramification. Its eigenvalue
   has \(q\)-th power \([s]\), forcing \(\widehat T=1=[T]\).
   The residue field and original finite matrix-image relations are
   retained. The prior odd, odd-cut, and alternating constructions
   now exhaust all line-gallery cases.

   A separate [tame theorem](tame_even_cut_rank_two_prescribed_boundary_lifts.md)
   works over \(W(k)\) itself and permits any prescribed lift of
   the boundary unit when the even-cut group is prime to \(p\).
   Its averaging includes the combined matrix/cut group, retaining
   pure-cut elements with identity ambient matrix. A six-crossing
   characteristic-two example shows that odd cuts can obstruct a
   prescribed Teichmuller target while still allowing finite order.

2. **An actual holomorphic quantization can be built without arithmetic
   coefficient transfer near every generic divisor whose individual
   normalization ramification indices are at most two.** The
   [direct construction](generic_divisor_direct_holomorphic_quantization.md)
   normalizes the reduced spectral surface, labels its individual
   transverse components over the divisor, and extends that finite
   label cover to the whole tube. This allows arbitrary numbers of
   components to share a central cotangent image, arbitrary cycle
   multiplicities, and permutation of components along divisor loops.
   It does not assume a preserved norm block or phase.

   A degree-one normalization component is a graph of a closed form
   \(\lambda\), with connection \(\hbar d+\lambda\).
   On a degree-two component, subtract the closed invariant mean
   \(\alpha\). The odd primitive \(H\), normalized to vanish
   over the divisor, has a global square \(G\) with divisor
   \(ND\), \(N\ge3\) odd. Roots \(w_i^N=G\) have constant
   \(\mu_N\)-transitions. The explicit matrices
   \[
     \Phi_i=\alpha I_2+
       \begin{pmatrix}0&1\\(N/2)^2w_i^{N-2}&0\end{pmatrix}dw_i
   \]
   transform by \(\operatorname{diag}(\zeta_{ij},1)\).
   Thus \(\hbar d+\Phi_i\) glues on a genuine vector bundle
   with finite flat transition group. Its curvature vanishes
   identically and its eigenforms are the original spectral pair.

   Multiplicity copies followed by finite étale pushforward give
   an integrable holomorphic \(\hbar\)-connection on the tube,
   with exactly the original total spectral cycle. The actual
   normalization-label cover counts every component once; no
   unnecessary Galois-cover multiplicity is introduced. This is
   stronger than a clean real microsheaf existence statement and
   already supplies the formal integral connection locally.

3. **The same direct construction covers a specified higher-degree
   cyclic case.** If the entire normalized primitive orbit on a
   degree-\(e\) component is \(\mu_eH\), with
   \(H=u^nA(z,s)\), \(z=u^e\), \(n>e\), and
   \(\gcd(n,e)=1\), then \(H^e\) descends with divisor
   \(nD\). An \(e\)-by-\(e\) companion matrix has superdiagonal
   entries one and bottom-left entry \((n/e)^e w^{n-e}\).
   Multiplication by \(dw\) gives the desired eigenforms; constant
   diagonal powers of the root-of-unity coordinate transition glue
   the connection. Its rank is \(e\), before the prescribed
   multiplicity copies. Cyclic normalization alone does not imply
   this single-character primitive hypothesis.

The exact wild determinant formula and eigenline lift passed root
and independent audits. The normalization-label cover, matrix
transition law, curvature calculation, and multiplicity count passed
independent geometric and algebraic audits. The direct construction
uses closedness of the spectral forms; its remaining steps do not
use a p-adic representation. Direct file checks of local links,
section anchors, actual TeX math delimiters, escaping, and whitespace
passed in all seven new or changed notes. These checks were run on
the untracked files themselves.

No connection on all of \(X\) has been constructed. Matching these
local connection families to one smooth-complement quantization,
extending across the exceptional points, and treating higher
ramification with multiple primitive deck characters remain open.
The output need not have the original nonnormal coherent gluing or
arithmetic microlocal coefficients. These facts are not being used
to weaken the required final spectral-cycle realization.

## Previous continuation: descent around double-collision divisors

The preceding explanatory turn clarified the existing extension
criterion but supplied no new arithmetic construction; for the goal
audit it was **no progress**. Revalidation found the pending cyclic-cut
calculations in the worktree. This continuation proves their geometric
descent consequence and a new non-Schur replacement theorem. The full
objective remains active and unproved.

1. **The actual double-divisor family has an exact cyclic model.**
   In the [divisor descent note](double_collision_schur_divisor_descent.md),
   the normalized primitives satisfy \(G=H^2\),
   \(\operatorname{div}(G)=ND\). Roots \(w_i^N=G\) have exact
   constant \(\mu_N\)-transitions, unifying odd ramified and even
   two-graph collisions. The full actual norm residue is locally
   independent of the tangential coordinate; it therefore forms a
   locally constant gallery family around the divisor.

   A preserved actual central phase gives
   \(d\theta_D=\operatorname{Re}\alpha|_D\). Retraction of its
   tubular neighborhood implies integral periods and a circle-valued
   mean primitive. Integer changes between its real lifts are canceled
   by the original uniformizer isomorphisms between shifted lattice
   quotients. The residue has honest coefficient transitions in the
   relative phase window. This assumes preservation of the actual
   block and phase; descent from a cover is not silently supplied.

2. **Schur residues lift with all divisor-loop relations, in every prime.**
   Actual equivariance is a pair \((\rho,c)\), where \(c\) is a
   cyclic cut map. If common gallery endomorphisms are scalars, the
   kernel of \(c\) acts by scalars. Hence the finite matrix image
   is abelian with cyclic \(p\)-Sylow subgroup. The
   [representation lemma](cyclic_cut_actions_and_two_packet_equivariant_lifts.md#6-a-scalar-preserving-finite-representation-lift)
   lifts it over a totally ramified Witt extension, preserving the
   residue field, scalar subgroup, and every original group relation.

   Propagating one lifted subspace per cut orbit gives an exact
   equivariant gallery for arbitrary two-packet dimensions. Its
   closing power is scalar and neighboring complementarity is open.
   This glues the integral sheaf on the preserved tubular neighborhood.
   Local finite free Morse complexes and its exact clean reduction
   exclude extra microsupport, including tangential covectors. Ambient
   parameter holonomy is finite; transverse transport is uncontrolled
   in this general statement.

3. **Replacement removes the Schur hypothesis without changing ranks.**
   The [cyclic replacement theorem](two_packet_equivariant_semisimplification_and_replacement.md)
   splits the underlying gallery semisimplification into absolutely
   simple types after finite residue-field extension. Cyclic cuts
   permute these types with constant multiplicity. A return map on
   a type has scalar closing power; rescaling it over a further
   finite field extension makes that power one. Lift this stabilizer
   action, induce around the already present orbit, and take the
   original number of copies. All packet dimensions are retained,
   including when the characteristic divides the cut-group order.

   Section 7 of the divisor note consequently constructs a clean
   complex replacement around a preserved generic double divisor
   with arbitrary two-packet multiplicities, in every characteristic.
   Its new parameter holonomy factors through the finite cyclic cut
   group. It may change the original kernel-of-cut holonomy and need
   not match a specified global smooth object. Cleanliness of the
   residual replacement uses the strict-threshold cone estimate,
   not a general claim about microsupport of subquotients.

4. **Several line-packet cases also retain finite transverse monodromy.**
   For two one-dimensional packets and \(N=2,3,4\), the
   [simultaneous lifting note](small_double_gallery_equivariant_finite_boundary_lifts.md)
   retains exact residual equivariance, the original finite matrix
   relations, and finite transverse monodromy over \(W(k)\).
   Alternating galleries use monomial Teichmuller matrices. The
   three-crossing raw boundary is forced to be \(-1\); its wild
   cyclic matrix lifts using \(T^2+T+1\). For four crossings,
   \(G^2=(1-pq)I\) gives a simultaneous exact group and
   Teichmuller boundary lift, including characteristic two.

   More generally, all odd crossing numbers have the same forced
   raw boundary \(-1\). For even crossing numbers an odd cut
   interchanges reciprocal boundary units, forcing their square
   to be one on any equivariant lift. Alternating galleries of any
   even length also work. In the rigid double-divisor model, the
   finite cover killing matrix and cut monodromy makes the smooth
   microline a pullback of the transverse one. These cases therefore
   give finite monodromy for the entire smooth microline near the
   divisor. They do not prescribe every parameter character.

5. **Concrete obstructions delimit the retained coefficient data.**
   The [cut-action note](cyclic_cut_actions_and_two_packet_equivariant_lifts.md)
   gives a six-crossing gallery whose isomorphism class changes
   under a central full-twist cut. Even the natural two-step
   isomorphism for four crossings can have a nontrivial scalar
   square, obstructing a prescribed finite group relation.
   Positive braid coherence does not remove these cut constraints.

   The [modular-inertia example](two_packet_equivariant_semisimplification_and_replacement.md#2-an-equivariantly-simple-object-with-no-equivariant-lift)
   is an equivariantly simple alternating gallery with natural
   \(\operatorname{SL}_2(\mathbf F_7)\) multiplicity action.
   Its invariant rank-two summand cannot lift through that finite
   group: an order-seven matrix conjugate to its fourth power would
   require nontrivial eigenvalue orbits of size three. This obstructs
   preservation of prescribed finite coefficient data, not spectral
   realization or a lift through a larger parameter group.

A separate [tame equivariant theorem](tame_equivariant_schur_gallery_lifts.md)
proves fixed-target lifting for an actual finite integral action of
order prime to the residue characteristic. Averaging occurs inside
the square-zero torsor of lifts. The integral action and its exact
group law must be supplied in advance; finite residual monodromy alone
does not supply them.

The scalar-preserving algebra, cyclic orbit induction, actual phase
normalization, and full-family microsupport arguments passed independent
mathematical audits. The small line-gallery formulas received a separate
audit. Direct checks of local links, heading anchors, TeX delimiters,
bare spacing commands, and trailing whitespace passed in all the new
notes and the ledger; the files are untracked, so this was not inferred
from an empty Git diff. These results do not cover arbitrary three-or-more-branch
clusters, exceptional surface germs, matching every replacement with
one smooth complement object, real-to-holomorphic comparison, global
untwisting, or the required global quantization lattice. No arbitrary
singularity theorem asserting pointwise \(d_y=0\) is inferred.

## Previous continuation: finite-order coefficients with arbitrary packet multiplicities

The preceding turn made progress: it completed the prescribed-monodromy
proofs and the characteristic-two normalization comparison, and recorded
the exact scope of the global quantization criterion. This continuation
proves a new local coefficient construction for repeated spectral
packets. The unrestricted projective objective remains active and unproved.

1. **Complementary galleries form an abelian category of finite length.**
   The [strict-gallery theorem](complementary_gallery_abelian_category.md)
   applies to a fixed positive block braid admitting a reduced reversal
   after positive rewrites, in particular to a full-twist braid.
   Opposite endpoint flags make every morphism block diagonal and
   strict. Strictness then propagates across each complementary swap,
   including the required lifting from the common quotient to the
   outer filtration terms. Kernels and cokernels remain complementary
   galleries when varying and zero packet dimensions are allowed.

   Packet and boundary functors are exact. Gallery semisimplification
   preserves every packet dimension and boundary characteristic
   polynomial, but can change the original boundary Jordan forms.
   An explicit simple two-packet gallery for \(\sigma_1^6\) has
   unipotent boundary \(I+E_{12}\); simplicity of the gallery does
   not imply semisimplicity of its boundary representation.

2. **Schur packet galleries lift exact boundary matrices over a DVR.**
   The [colored matrix theorem](colored_schur_gallery_prescribed_matrix_witt_lifts.md)
   decorates every graded packet with a basis. Its crossing normal
   space is \(\mathfrak g/(\mathfrak n_F+\mathfrak n_{F'})\).
   Trace duality identifies the cyclic cokernel dual with all common
   flag-preserving endomorphisms. When these are scalars, the only
   obstruction is the trace; the exact telescoping determinant
   equation kills it at every lifting step. This works for every
   complete DVR, every residue prime, and arbitrary packet sizes.

   The required raw determinant is \((-1)^{\sum_t a_tb_t}\).
   The normalization-extending sign on a cycle of length \(e_C\)
   is the scalar \((-1)^{e_C-1}\); taking its packet determinant
   gives exactly the integral sign needed in characteristic two as
   well. Ordered matrix products and their coherent braid transport
   are retained. A two-packet \(\sigma_1^2\) example shows why
   the Schur hypothesis cannot be omitted for arbitrary targets.

3. **Every finite-field invertible matrix has a finite-order lift with
   Teichmuller determinant.** The
   [matrix lemma](complementary_gallery_abelian_category.md#8-a-finite-order-matrix-lift-with-controlled-determinant)
   uses a totally ramified cyclotomic extension of the Witt ring,
   retaining the original residue field. Replace a rational-canonical
   block \(f^d\) by a polynomial whose roots are the Teichmuller
   roots of \(f\) multiplied by distinct \(p\)-power roots in
   inverse pairs, with an extra one when needed. Their product is
   one, so the determinant is prescribed. They coalesce after
   reduction to give the original Jordan block. Frobenius descent
   gives coefficients over the claimed ramified ring.

   Apply this lemma to the boundary matrices of each simple gallery,
   using its finite endomorphism field as the Schur coefficient field.
   Lift by the matrix theorem, then restrict scalars back to one
   ramified extension of the original Witt ring. Direct sum gives a
   lift of the entire gallery semisimplification with finite-order
   normalized boundary monodromy and all original packet dimensions.
   Zero strands are removed for the Schur theorem and reinserted.

4. **These replacements have clean microsupport on the whole local
   bidisk.** The [geometric synthesis](generic_divisorial_finite_order_packet_lifts.md)
   proves this separately from semisimplification. For a genuine
   common-full-covector collision cluster, subtract the common
   primitive and its common linear transverse term. The remaining
   Puiseux functions lie in \(w^{e+1}\), and all base derivatives
   tend uniformly to zero along the divisor.

   Any coherently assigned complementary replacement gallery is a
   direct sum of graph sheaves locally off the divisor, including
   higher height coincidences. Each finite-field vector's membership
   threshold is continuous and has a Lipschitz bound tending to zero
   in shrinking tubes. A finite subspace-poset bar resolution and the
   strict-subgraph cone estimate then exclude every extra central
   microsupport direction. This includes parameter covectors.
   Thus taking a gallery semisimplification is justified by an actual
   geometric estimate, not by a false general assertion about
   microsupport of subquotients.

   The resulting finite free integral sheaf has this clean reduction;
   finite perfect Morse complexes and Nakayama give clean support in
   characteristic zero. Descending the finite diagram to a finitely
   generated field and embedding it into \(\mathbb C\) gives a
   complex replacement. On each punctured normalization component
   \(\Delta^*\times S\), the full smooth local system has finite
   monodromy. Every original generic spectral multiplicity is retained.

The algebraic strictness, finite-order matrix construction, colored
deformation calculation, and restriction of scalars passed independent
audits. A separate audit checked the common-covector derivative estimate,
the exact bar resolution, and the full-family Morse argument. The
primary sheaf cone criterion was verified directly. Local file links,
section anchors, TeX delimiters, and whitespace were checked directly
in the untracked notes.

The new theorem is local at a general point of a collision divisor and
can replace the original residual extension data. It does not solve
global compatibility along the divisor, exceptional surface germs,
real-to-holomorphic microlocal comparison, global untwisting, or existence
of the required global coherent quantization lattice. None of those
requirements is removed from the full projective objective.

## Previous continuation: prescribed monodromy and the precise extension criterion

The previous continuation made progress on full local Witt lifts along
singular divisors. This continuation adds prescribed smooth monodromy
for rank-one primitive packets and clarifies the distinction between
local correction vanishing and global spectral realization. The
unrestricted objective remains active and unproved.

1. **Full-flag galleries lift with prescribed boundary units in arbitrary
   rank.** The [decorated-gallery proof](closed_gallery_prescribed_monodromy_witt_lifts.md)
   identifies the dual of the linear lifting obstruction with the
   endomorphisms preserving every flag. A full-twist factor gives
   opposite flags, so this algebra is a split product of copies of the
   residue field. Its primitive idempotents decompose the gallery into
   Schur pieces. On each piece, the obstruction is exactly one trace,
   killed at every lifting step by the exact determinant equation.
   This argument works even when the residue characteristic divides
   the rank. Reinterleaving the pieces preserves the entire original
   residual gallery.

   Prescribed units are attainable whenever their product on each
   invariant summand is the sign of its strand permutation. These
   are sufficient conditions for a decomposition-preserving lift;
   they are not claimed necessary for every deformation. Raw
   Teichmuller units satisfy them automatically at every odd prime.

2. **The geometric sign and its convention are explicit.** The
   [half-form comparison](puiseux_normalization_half_form_monodromy_sign.md)
   uses a square-root object extending over each normalization disk.
   For a component of degree \(e_C\), the change from raw quotient
   transport is \((-1)^{e_C-1}\). These signs make the determinant
   equations hold for the prescribed normalized Teichmuller units in
   every residue characteristic. An extension using the singular
   dualizing line can give a different sign; even a node distinguishes
   the conventions. An equality of gerbe classes does not choose a
   square-root object on the punctured disk.

   For the nodal alternating four-line residue in characteristic two,
   the dualizing convention requires raw monodromy \(-1\). Every
   unramified lift has \(T=1-ab\equiv1\pmod4\), so that target
   cannot lift unramified. The choice \(a=b=\sqrt2\) realizes it
   over \(\mathbb Z_2[\sqrt2]\). This is an explicit necessity of
   ramification for the specified local diagram and convention,
   not a counterexample to characteristic-zero existence.

3. **The full local bidisk lift retains this smooth line.**
   [Section 9 of the gallery note](closed_gallery_prescribed_monodromy_witt_lifts.md#9-the-prescribed-monodromy-lift-on-a-parameter-bidisk)
   checks that integral positive braid moves preserve literal graded
   line transport. The fixed angular cut and the earlier coherence
   theorem therefore preserve the chosen boundary units in the whole
   bidisk family. Each punctured normalization component is a product
   of a punctured disk and a disk, so its cyclic monodromy determines
   the entire rank-one local system. The proof includes parameter
   covectors in its no-additional-microsupport assertion.

   This prescribed-monodromy result assumes every active primitive
   packet has rank one. Passing the finite diagram to complex
   coefficients realizes any chosen faithful character of the finite
   coefficient field's multiplicative group. It does not implement
   an arbitrary nonfaithful character.

4. **The general extension criterion has two different conclusions.**
   A global coherent flat lattice for the untwisted cotangent
   quantization gives a Chern-zero Higgs realization with arbitrary
   spectral cycle, by the [global bridge](global_dq_lattice_higgs_bridge.md).
   For normal surfaces, a fixed full smooth quantization and lattice,
   together with matching local regular extensions and pure rank-one
   lattices, suffice by [codimension-two gluing](codimension_two_quantization_gluing.md).
   Neither conclusion requires the singularities to be cubic.

   By contrast, a bare local clean extension has not been proved here
   to force the prescribed reflexive module's individual correction
   \(d_y\) to vanish at an arbitrary singularity. The cubic proof
   excludes one specific reflexive module type using its invariant
   operators. Purity, or even Cohen--Macaulayness, alone would not
   establish that numerical conclusion.

The gallery differential, determinant lifting, and component
decomposition passed independent mathematical audits. The family
transport and the half-form convention passed a separate audit.
Global descent along singular divisors, prescribed monodromy for
repeated packets, exceptional surface germs, and the required
holomorphic quantization and untwisting remain unresolved.

## Previous continuation: full twists and coherent lifts along singular divisors

The previous turn made progress through the completed full-twist and
colored-gallery calculations in the worktree. Its explanatory reply
also clarified the scope of the general quantization criterion. This
continuation independently checked those calculations, verified the
primary coherence sources, and proved the full local parameter-family
extension. The unrestricted objective remains active and unproved.

1. **Every actual Puiseux curve phase residue now has a full local Witt
   lift, with arbitrary pairwise orders and packet multiplicities.**
   The [full-twist theorem](puiseux_full_twist_actual_norm_residue_lifts.md)
   starts with actual primitives \(H_i(w)\), \(z=w^e\), vanishing at
   the center and with finite eigen-covectors. Every difference has
   order at least \(e\). The actual angular braid is positive.
   On the original based circle,
   \(\widetilde G(t)=e^{-it}H(z_0e^{it})\) has the same base
   configuration as \(H\), is positive after a generic initial angle
   choice, and gives the based identity
   \(\beta_H=\Delta^2\beta_{\widetilde G}\).
   Garside's positive-monoid embedding turns this into positive
   braid relations.

   The [integral gallery lemma](positive_braid_flag_gallery_witt_lifts.md)
   transports actual flags through those relations. One reduced
   longest-element segment suffices: remove it, lift the complementary
   open path, and fill it uniquely using the opposite lifted endpoints.
   The proof works for complementary blocks of any positive dimensions,
   without perturbing repeated primitives. Keeping all actual heights,
   narrow sectors, and strict central attachments gives a finite
   constructible Witt sheaf with free stalks and exact derived
   reduction. Finite Morse complexes give no additional microsupport
   in characteristic zero. No lifted smooth character is prescribed.

2. **Positive gallery transport is coherent over the integers,
   including unequal blocks.**
   The [coherence proof](positive_braid_gallery_coherence_over_Z.md)
   uses Deligne's 1997 Theorem 1.5, Variant 1.11, and Application 2;
   Digne--Michel--Rouquier Proposition--Definition 2.2.18 states the
   transitivity explicitly. The elementary maps over the integers
   agree over the rationals. Their open gallery source is smooth
   over \(\mathbb Z\) and their target is separated, so the maps
   agree integrally. Only afterwards are they restricted to closed
   galleries. Internal flag refinements and positive block shuffles
   prove colored coherence by faithfully flat descent.

   This removes ambiguity from different positive rewrites of the
   same based braid. It does not trivialize cyclic-cut or global
   parameter monodromy; swapping the two flags of a closed
   \(\sigma_1^2\)-gallery is already a nontrivial cyclic-cut action.

3. **The whole bidisk residue lifts at a generic divisorial cluster,
   with no normality or prime restriction.**
   The [family theorem](bidisk_puiseux_gallery_coherent_witt_lifts.md)
   allows arbitrary pairwise Puiseux orders and identical packets.
   Remove only the discrete zeros of the first nonidentically-zero
   holomorphic coefficient of each primitive difference. The orders
   are then constant on a parameter disk. A fixed regular angular
   cut identifies every diagram with the same based positive braid.
   Actual wall changes are positive braid relations, and higher or
   persistent coincidences are reduced block reversals in an actual
   common apartment. Coherent integral transport lifts all these
   diagrams and their surviving partial flags simultaneously.

   The resulting object is a single sheaf on the full bidisk times
   the height interval. Its free stalks and full derived reduction
   make Morse--Nakayama apply also to covectors in the parameter
   direction, including at the central divisor. This improves the
   earlier dense-real-open result: the real wall-order loci are now
   included.

   The [geometric reduction](generic_divisorial_norm_residue_puiseux_reduction.md)
   checks that actual generic divisorial spectral clusters satisfy
   these hypotheses. A common Kummer cover splits the reduced
   sheets; finiteness extends both cotangent coefficients, and
   closedness gives primitives with a common restriction along the
   divisor. Subtracting that restriction makes
   \(H_i,\partial_sH_i\in(w^e)\). The actual fixed norm-block
   splitting and the \(O(|z|)\) tangential variation bound make
   the central block norm constant along the divisor. The phase
   packet ranks are retained separately from total cycle
   multiplicities.

4. **Rank-two local lifts can retain prescribed raw Teichmüller
   monodromy, with the ramification sign made explicit.**
   The [boundary-monodromy calculation](rank_two_gallery_fixed_boundary_monodromy.md)
   uses the literal maps \(L_i\to V/L_{i+1}\) and
   \(V/L_i\to L_{i+1}\) at crossings. For an even cyclic word
   of length \(m=2\ell\), its two monodromies are \(T,T^{-1}\),
   where
   \[
   T=(-1)^\ell
     \frac{D_0D_2\cdots D_{m-2}}{D_1D_3\cdots D_{m-1}},
   \qquad D_i=\det(v_i,v_{i+1}).
   \]
   If some line has distinct neighbors, varying that line gives a
   fractional-linear coordinate and any unit lift of \(T\) can be
   imposed. Otherwise the diagram alternates between two lines and
   lifts with \(T=1\). Thus the raw Teichmüller target is attainable
   for every even diagram in every residue characteristic.
   An odd diagram has one boundary component with raw monodromy
   exactly \(-1\). Its raw Teichmüller lift agrees in odd
   characteristic, but not in characteristic two.

   This sign calculation is not a counterexample for the normalized
   smooth microline: an integral half-form or spin comparison can
   change the target sign. The note separates that comparison
   explicitly. The elementary limitation \(T=1-ab\) near an
   alternating four-crossing gallery also shows that arbitrary
   prescribed units need not lift over the unramified DVR.

The root independently audited the analytic full-twist proof, the
integral block formulas, the published coherence statements, and the
full-family sheaf construction. A second audit checked the geometric
divisor reduction and the applicability of the coherence theorem.
One displayed multiplication typo in the angular crossing formula
was corrected. The rank-two determinant formulas and prescribed-unit
argument passed a separate root audit, with their microlocal
transport citations checked against the primary papers. Local file
links, section anchors, whitespace, and TeX delimiters were checked
directly in the new notes. These are local coefficient-lifting
results, not a global complex quantization construction.

The remaining objective still requires compatible global complex
microlocal data, including their twisting and an integral holomorphic
quantization, or a different arithmetic realization argument.
The present lifts do not prescribe the smooth complex microline,
solve descent around a singular divisor, or handle every exceptional
surface germ. None of these requirements has been removed from the
objective.

## Previous continuation: assembling representations and lifting gallery residues

The latest explanatory reply checked the scope of the microlocal
sufficient criterion but supplied no new arithmetic construction; for
the present no-progress audit, that reply is classified as no progress.
This continuation revalidated the current files and changes the proof
state as follows. The unrestricted objective remains active and unproved.

1. **Independent factor realizations give an unconditional new
   arithmetic case without retaining all projective central classes.**
   The [representationwise assembly theorem, Section 5](type_a_representationwise_spectral_assembly.md#5-direct-products-of-almost-simple-groups-with-arbitrary-root-systems)
   proves realization when the algebraic monodromy is connected, its
   derived group is an actual direct product of almost-simple groups,
   and each unbounded simple factor has complex building differential
   rank at most one. Root systems and isogeny types are arbitrary.
   Each irreducible representation of a derived factor extends to the
   whole group after a central character twist. The existing
   adjoint-simple factorization and all-rank orbicurve theorem then
   realize these genuine linear representations separately. Subtract
   their scalar Higgs forms, tensor them, and restore the original
   central forms. This preserves the original rank and every weight
   multiplicity. Different factors can have independent cotangent
   directions, so the original surface differential can have rank two.

   The type-A Schur-functor lemma in the same note gives a more explicit
   conditional version. It does not manufacture linear realizations of
   arbitrary projective factors. A rank-two determinant obstruction on
   the orbicurve of signature (2,2,2,3) explicitly prevents that shortcut.
   Diagonal central quotients of several derived factors still require
   additional work.

2. **An adjoint Hitchin section gives exact projective realization on
   orbicurves without a reference class.**
   The [projective-section note](projective_orbicurve_hitchin_section.md)
   verifies the stable companion construction for every PGL_m datum,
   including reducible and multiple spectra. Sections 5--6 give the
   corresponding theorem for every adjoint simple root system using
   the equivariant Hitchin section. The comparison of arithmetic
   invariant tensors takes place in the intrinsic group building,
   using Deng--Mese's common-apartment translation theorem; it does
   not reconstruct group invariants from a possibly ambiguous matrix
   characteristic polynomial. A representation of the adjoint group
   can be applied directly. No claim of preserving the original
   projective topology is made.

3. **The fixed-class obstruction is now proved at every nonzero cubic
   coefficient.**
   On the six-order-two orbicurve in rank four, the
   [strengthened obstruction, Section 6](six_involution_rank_four_fixed_class_obstruction.md#6-the-exclusion-holds-for-every-nonzero-cubic-coefficient)
   excludes class \(c_-=\sum D_i\) whenever \(q_3\ne0\).
   Irreducibility of the cubic is automatic because a rational root
   would extend to a nonexistent holomorphic orbifold one-form.
   When \(q_2\) vanishes at a cone, the support is still a node, and
   its glued fiber has basis \(1,\lambda,\lambda^2,\lambda^3\), with
   inertia (2,2). Thus odd inertia forces global component separation
   and the degree-parity contradiction in every case.

   The [multiplicative-reflection reduction](six_involution_multiplicative_reflection_reduction.md)
   identifies the corresponding absolutely irreducible arithmetic
   tuples with rank-two tuples having six order-four projective local
   monodromies and squared trace two. This is an algebraic equivalence,
   verified against Crawley-Boevey--Shaw; compatibility with harmonic
   spectral data is not proved. The complex obstruction is therefore
   not an arithmetic counterexample.

4. **Full local Witt lifting now holds for regular spherical-gallery
   germs, and a class of actual nonhomogeneous curve germs, in every
   rank and prime.**
   The [higher-rank gallery theorem](higher_rank_homogeneous_gallery_residue_lifts.md)
   lifts a closed flag gallery by removing two consecutive opposite
   minimal subgalleries, lifting the complementary open path, and
   reconstructing the removed paths from opposite endpoint flags.
   The actual strict height functions then give a finite constructible
   subsheaf with free Witt stalks and the original derived reduction.
   Local Morse complexes preserve clean microsupport and generic
   ranks. This covers actual homogeneous cone germs whose link is
   regular except at finitely many crossings, including simultaneous
   crossings by refinement. It does not identify a general germ with
   its tangent map, prescribe its lifted smooth character, or produce
   the global untwisted complex quantization.

   Section 6 removes exact homogeneity when the actual Puiseux
   primitives are \(H_i(w)=c_iw^n+O(w^{n+1})\), \(z=w^e\), with
   pairwise distinct \(c_i\). Finiteness of spectral covectors gives
   \(n\ge e\). The analytic wall arcs stabilize, retaining all narrow
   sectors. Each of two consecutive angular intervals of length
   \(\pi e/n\) crosses every pair exactly once, so the actual gallery
   has two opposite reduced subgalleries. The lift is constructed on
   the base disk, without an assumed equivariant descent from the
   Puiseux cover. Different leading exponents in nested clusters
   remain outside this result.

The representationwise theorem and homogeneous gallery theorem passed
independent mathematical audits; the primary-group Hitchin comparison
and reflection formulas were checked against their stated sources.
The nonhomogeneous extension was proposed and checked independently
by the root and the gallery agent. Local file links, section anchors,
and TeX delimiter pairs in the new notes were checked.

The remaining unrestricted cases include a simple-factor differential
of complex rank two, general singular residue diagrams and their global
complex comparison, diagonal central coupling not covered by the
existing special cases, and disconnected-group descent in arbitrary
type. No singularity assumption has been added to the objective.

## Previous continuation: actual curve factorization, local coefficient lifts, and central classes

The previous goal turn made progress: it independently verified the
even-degree gluing construction and corrected the scope of the clean
extension criterion. This continuation re-read the worktree and proved
the following additional results. The unrestricted objective remains
active and unproved.

1. **Every actual compact-orbicurve factorization is now covered in
   every rank and residue characteristic.** The
   [combined theorem](orbicurve_factorization_spectral_realization.md)
   includes hyperbolic, Euclidean, and spherical targets and permits a
   smooth modification of the source. Finite-equivariant minimization
   constructs the orbifold building map; common-apartment translation
   identifies its full standard spectral tensors with the original
   ones after pullback. Thus descent of the harmonic datum is verified
   from representation factorization. In the Euclidean case a
   diagonal harmonic bundle on an elliptic cover descends by an
   honest permutation linearization in every rank.

2. **Rank-one differentials force actual curve factorization in the
   connected adjoint-simple projective setting.** The
   [factorization and realization proof](rank_one_building_differential_orbicurve_factorization.md)
   applies to dense PGL_r monodromy, and to the stated adjoint-simple
   projectively irreducible extension. Pairwise wedge-zero spectral
   forms on a smooth splitting cover give an algebraic leaf space by
   Simpson's integral-leaf theorem: otherwise the period kernel has
   bounded normal image, hence trivial image, forcing abelian
   monodromy. Equivariant quotient descent and the gcd fiber
   multiplicities give the actual orbicurve quotient. Independent
   audits checked the full chain, including spectral descent and the
   removal of the modification. This proves realization in this
   case without spectral singularity or multiplicity assumptions.

3. **Actual two-dimensional residue diagrams admit full local
   characteristic-zero lifts.** The
   [double-cluster and residue-lift note](divisorial_double_clusters_and_rank_two_residue_lifts.md)
   lifts a constructible subsheaf of the constant k^2 by lifting its
   line subspaces to W(k)^2. An explicit two-term sheaf resolution
   verifies the entire diagram and derived reduction. Finite
   microlocal Morse complexes and derived Nakayama give no additional
   microsupport and the same generic microranks. This lift does not
   prescribe the characteristic-zero smooth monodromy. The same note
   proves an exact one-variable normal form for generic two-sheet
   divisorial collisions and splitting of their actual norm maps.
   Its explicit diagonal three-sheet harmonic example shows that
   complex differential rank two does not force planar divisorial
   singularities.

4. **The full central lifting class can be retained in every generic
   composed-pencil branch.** The
   [common-quotient theorem](common_quotient_gluing_with_prescribed_central_class.md)
   realizes every quotient length between zero and d times the
   uniformizing zero order. Its Picard/r calculation matches the
   remaining coarse class as well as the cone restrictions. The
   [complete pencil classification](composed_pencil_classification_and_central_gluing.md)
   reduces all composed pencils to six signature/rank rows.
   Equal-image gluing of three factors handles the sole three-block
   row, and the odd-degree pair row has a direct class computation.
   These are generic fixed-class statements; they do not silently
   invoke properness of an orbifold stable moduli space.

The negative adjusted determinant-degree branch still discards the
reference central class in the existing zero-eigenvalue/odd-rank
construction. It is therefore a remaining input for simultaneous
principal-group assembly, even though unmarked GL realization through
an orbicurve is already proved. In the direct microlocal route,
matching local lifted smooth monodromy, holomorphic comparison, and
global untwisted quantization are also still required. An arbitrary
surface representation can have a simple-factor building differential
of complex rank two; no curve reduction or general coefficient
transfer for that case is asserted.

## Previous continuation: even-degree gluing and the scope of clean extension

The preceding continuation made progress. The even/even pencil gap in
the historical section below is now closed by
[pairwise spectral gluing](even_degree_pencil_spectral_gluing.md).
For even d, two distinct integral degree-d binomials with common
determinant divisor D are glued by the kernel of their difference
evaluation to O_D, then tensored by K^(d/2). The result has trivial
determinant; either possible proper invariant saturation has degree
-d deg(K)/2. This completes the previously remaining hyperbolic
orbicurve-factorization case. The hypotheses still include an actual
projective factorization and descent of the harmonic spectral datum.

The same construction works
[directly on a surface](even_degree_surface_pencil_gluing.md) for a
nonzero line morphism L -> Omega_X^1. Its second Chern class is
-d(d^2+2)c_1(L)^2/12. It gives a complex realization when L^2=0,
without assuming curve factorization. No argument that the arithmetic
data force this square-zero condition is implicit here.

The answer to the current clean-extension question retains two distinct
statements. A global good module over the untwisted complex cotangent
quantization, with the desired generic cycle, is sufficient for
realization for arbitrary singularities by the
[formal-connection bridge](dq_semistable_reduction_arbitrary_cycles.md).
For isolated locally irreducible rank-one singularities, compatible
local regular extensions and a fixed integral lattice on the
complement suffice by
[codimension-two gluing](codimension_two_quantization_gluing.md).
Neither statement is a general theorem that a local clean microsheaf
forces d_y=0 for a prescribed reflexive spectral sheaf. Nor does a
character of the residue field's multiplicative group transfer the
entire singular object to characteristic zero.

The unrestricted arithmetic objective remains unproved. In particular,
these results do not supply a general arithmetic construction of the
required global complex quantization.

## Previous continuation: arithmetic norm support and arbitrary-rank curve factorizations

The immediately preceding response clarified the clean-extension question
but made no new progress toward the unrestricted theorem. The current
continuation revalidated the worktree, completed the pending near-balanced
argument, and proved additional curve-factorization results. This
continuation is **progress**; the unrestricted objective remains unproved.

1. **The actual arithmetic norm sheaf has clean finite spectral
   microsupport without a singularity or multiplicity restriction.**
   The [complete norm-sheaf proof](clean_harmonic_norm_microsupport_arbitrary_spectra.md)
   uses actual Gromov--Schoen product containment, a Lipschitz cone
   estimate, and weak primitives. Its central phase residues are
   ordinary constructible finite-field sheaves with zero central stalk
   and finite cosphere fiber. The
   [regular-summand theorem](nonzero_spectral_cluster_inertia_bound.md)
   proves that a nonzero spectral cluster of degree d at an order-m cone
   supplies an integral regular representation summand of rank d/m.
   In particular d <= m min(n_a), and a wholly nonzero fiber forces
   the original inertia to be regular. This includes wild inertia.
   It does not transfer the full singular object to complex coefficients.

2. **All actual orbicurve factorizations with positive coarse genus are
   covered in every rank and residue characteristic.**
   The [near-balanced theorem](near_balanced_orbicurve_spectral_realization.md)
   replaces inertia while preserving its central lifting class. If m
   divides r and balanced inertia has the wrong determinant exponent,
   moving one character changes only the determinant's required order.
   The arithmetic theorem in item 1 forces precisely this extra
   vanishing. The [genus-one proof](genus_one_orbicurve_spectral_realization.md)
   resolves the unavailable degree-one coefficient evaluations by
   explicit local polynomials; its single rank-four exception has
   diagonal coarse elliptic realization. These proofs impose no
   smoothness, normality, or generic-reducedness assumption on the
   prescribed spectral cycle. Their exact hypothesis includes descent
   of the actual trace-free harmonic datum.

3. **There is an explicit local and global companion construction for
   every allowed parabolic polynomial.**
   The [weighted-companion note](weighted_companion_parabolic_realization.md)
   orders the flag labels in reverse level order. A tail of k labels
   has exactly gamma_k-1 weakly decreasing transitions. Putting w on
   those subdiagonal entries and dividing the corresponding last-column
   coefficient by w^(gamma_k-1) produces a strongly parabolic matrix
   whenever ord(b_k) >= gamma_k. The matrices glue on explicit line
   bundles. Integral spectral curves give stability for all specified
   weights, and Cartier-point modifications plus Picard divisibility
   give any coarse determinant. Thus a matched-class constrained base
   needs only one integral spectral curve; no generic Newton
   ramification hypothesis is required. Two independent mathematical
   audits and a separate clarity audit checked these steps.

4. **The genus-zero factorization case reduces to a specific even-block
   pencil problem.**
   The [genus-zero proof](genus_zero_near_balanced_spectral_realization.md)
   handles positive determinant degree by Eisenstein and negative
   degree by removing a zero eigenvalue and using the odd-rank
   theorem. At degree zero, a Kummer test or Bertini gives integral
   spectra unless the coefficients are powers of one primitive
   differential q_d, with r=e d. The generic polynomial then splits
   into e degree-d binomials. If d is odd, the odd-rank construction
   realizes the factors; if e is odd, the original determinant class
   reduced modulo d supplies their compatible linear lifts. The
   whole adjusted coefficient space, rather than a possibly zero
   actual determinant, supplies the needed vanishing in this argument.
   Consequently hyperbolic-orbicurve factorizations are covered in all
   ranks not divisible by four. The remaining case for this method
   has d and e both even. Signature (2,3,7), rank 12, with polynomials
   lambda^12+c_1 q_6 lambda^6+c_2 q_6^2 is a verified geometric example
   of that residual pattern, not an arithmetic counterexample.

The [odd-rank orbicurve construction](odd_rank_orbicurve_hitchin_section.md)
also gives genuine complex SL_r realizations of every odd-rank
holomorphic orbifold datum in every coarse genus, without retaining
the reference inertia. Its hyperbolic companion bundle has genuine
equivariant harmonic-metric descent; nonhyperbolic cases are treated
separately there.

None of these arguments proves that an arbitrary surface representation
factors through an orbicurve. Higher-rank surface monodromy without that
factorization remains outside these results. The global
quantization-to-Higgs theorem is still a sufficient condition whose
arithmetic construction has not been supplied in general. The objective
is therefore active and unproved; no pointwise d_y theorem for arbitrary
singular spectral varieties is being inferred.

## Previous continuation: monodromy of type A1 and exact local extension hypotheses

The preceding continuation is **progress**. The unrestricted objective
remains unchanged and unproved. The following results extend the proved
subcases and clarify which microlocal hypotheses are sufficient.

1. **All monodromy groups with only A1 simple factors in their identity
   component are covered, in arbitrary representation dimension.** The
   [fixed-topological-type PGL2 proposition](pgl2_spectral_realization_with_topological_type.md)
   preserves the entire reference projective bundle, including bounded
   factors and the elliptic one-cone case. The
   [new monodromy theorem](a1_monodromy_arbitrary_spectral_realization.md)
   combines these realizations with the central torus through a finite
   covering of groups. Its disconnected extension uses induction on
   orbit-stabilizer covers, with topological identifications over the
   identity of the fixed component cover. A virtually-torus construction
   retains the compact reference representation and inserts the desired
   finite-monodromy-valued holomorphic one-form. The existing topological
   lift then lifts the assembled flat connection. On the component cover,
   the weight formula verifies the complete spectrum, including all
   multiplicities. Independent reviews checked the connected argument,
   the noncentral finite covering and induction, and the virtually-torus
   construction. There is no condition on spectral singularities or the
   residue prime. A simple factor of rank at least two remains outside
   this theorem.

2. **An arbitrary-rank orbicurve criterion isolates the missing inertia
   condition.** For a genuine projective orbicurve factorization with
   coarse genus at least two, inertia block sizes give a transpose
   partition mu and bounds ord(b_k) >= gamma_k, where gamma_k is the
   least h for which mu_1+...+mu_h >= k. The
   [criterion and proof](arbitrary_rank_orbicurve_local_inertia_criterion.md)
   use normalized parabolic BNR with the actual weights and determinant,
   retain the projective topological bundle, lift on X, and use properness
   on X for special cycles. Balanced cyclic inertia makes these bounds
   equal the bounds supplied by orbifold invariance, giving a positive
   all-prime subcase. Independent review corrected and checked the
   monodromy sign convention, repeated weights, and the generic spectral
   locus. Section 6 also proves a Sato-triangle splitting lemma for
   actual equivariant zero-stalk sheaves with finite central microsupport:
   free permutation of these points forces a regular inertia module on
   a lower collar. Application to arithmetic objects retains those exact
   hypotheses; zero spectral clusters and the general unbalanced case
   remain unresolved.

3. **Two shortcuts to uniform microlocal transfer fail geometrically.**
   The [relative-height audit](local_contact_height_uniformity_audit.md)
   gives a projective spectral degeneration with nonzero periods on
   shrinking loops, precluding one primitive on a fixed neighborhood of
   all nearby fibers. The
   [cross-ratio calculation](singular_spectral_contact_cross_ratio_obstruction.md)
   gives a compact family of actual diagonal rank-four complex spectra
   with infinitely many C1 contact germ types. Consequently a finite
   topological stratification cannot be promoted to a finite contact
   isotopy classification. Neither example excludes finite categorical
   models or establishes an arithmetic counterexample. The
   [uniformity note](uniform_spectral_microlocal_transfer.md) now records
   both distinctions.

4. **The clean-extension question has a general global answer with exact
   hypotheses.** A fresh independent review confirms the
   [codimension-two gluing theorem](codimension_two_quantization_gluing.md):
   a fixed untwisted complex quantization and pure rank-one lattice on
   the smooth part of a normal spectral surface, together with matching
   local clean regular extensions, give a global lattice. Its original
   coherent symbol is CM and its pushforward is a Chern-zero Higgs bundle.
   For arbitrary cycles the
   [formal-connection theorem](dq_semistable_reduction_arbitrary_cycles.md)
   uses semistable reduction and may change the spectral sheaf. Neither
   theorem proves each prescribed local d_y vanishes. In particular a
   finite-field clean extension still requires coefficient transfer and
   a verified comparison with the untwisted quantization category.

The [constant-trace supplement](constant_traces_integrality_and_vertical_valuations.md)
also records the precise integrality consequences of weak integrality and
the rank-two integral-density theorem, and a valuation test showing why
integral density alone does not transfer arbitrary marked valuations.

This continuation is **progress**. The existence theorem for arbitrary
arithmetic monodromy is still unproved. The constructions here neither
establish a general pointwise defect theorem nor provide the missing
complex microlocal object for an arbitrary arithmetic spectral cycle.

## Previous continuation: arithmetic approximation and the rank-two curve audit

The previous continuation is **progress**: it separated direct formal
quantization from the stronger regular-contact comparison and proved the
contact-primitive constraint for a prescribed symbol. The unrestricted
objective remains unchanged and unproved.

1. **Finite length tests control the normalized rank-two differential
   to any prescribed accuracy.** Culler--Morgan's finite normalization
   and compactness theorem, together with the continuity theorem of
   Daskalopoulos--Dostoglou--Wentworth, give a finite test list and a
   tolerance for each accuracy. This applies to all projective tree
   length functions, including abelian ones. The
   [new finite-test note](finite_length_tests_hopf_approximation.md)
   combines it with the earlier finite-coordinate tropical lemma:
   outside a finite prime set depending on the accuracy, every
   normalized arithmetic quadratic datum is that close to the complex
   Hitchin image. Every accumulation point as the primes tend to
   infinity therefore lies in that image. Including trace-algebra
   generators in the test list prevents a subsequent Morgan--Shalen
   limit from introducing a faster untested scale. The argument received
   an independent audit. It does not interchange the accuracy and
   exceptional-prime quantifiers or prove exact realization at one
   uniformly large prime.

2. **The existing exact rank-two theorem has an independent orbifold
   and linear-lifting verification.** The
   [September 5 audit](rank_two_dm_curve_spectral_realization.md)
   confirms the Zariski-dense unbounded SL2 case already treated in
   the September 4 rank-two note. A reference complex projective
   representation retains the topological lifting information. The
   vanishing of the effective orbicurve's integral H3 gives a genuine
   orbifold U2 lift: the proof uses local cyclic-inertia lifts and the
   smooth U1 lifting gerbe, avoiding an identification of arbitrary
   classifying-space bundles with genuine orbifold bundles. Exact
   rational weights and the coarse determinant are retained in the
   generic spectral norm construction. Nasatyr--Steer's existence
   theorem supplies the flat projective connection; its pullback to X
   lifts through the known topological SL2 lift. Properness is used on
   X to reach special quadratic differentials, and the small genus
   cases are explicit. This audit removes the stale orbifold gap from
   the boundary note. It introduces neither a residue-prime restriction
   nor a new higher-rank theorem.

Neither result proves the local assertion that every clean rank-one
complex microlocal germ has a prescribed reflexive symbol with
\(d_y=0\). The global sufficient condition remains an actual untwisted
good complex formal quantization with a coherent lattice; its construction
from arbitrary arithmetic spectral data is still missing. In particular,
the rank-two curve proof realizes the spectral cycle without transferring
the arithmetic spectral line or proving its local defect vanishes.

This continuation is **progress**. The objective for arbitrary rank,
singularities, multiplicities, and residue primes remains unproved.

## Previous continuation: contact primitives and the limits of contact comparison

The previous continuation is **progress**: it supplied actual local
and quiver lifting results and an exact calculation of allowed smooth
variations. The worktree was revalidated before the following advances.

1. **The actual real-category comparison is verified in the CKNS
   setting.** For a Liouville-null support, Definition 4.25 identifies
   the symplectic category with the height-zero real Legendrian category,
   integrally and with the full derived Hom. Under the weight-one
   action and invariant-heart hypotheses, the concluding Hom in
   Theorem 1.6 is the Euclidean internal Hom in that real category.
   The [comparison note](real_contact_symplectic_same_category_comparison.md)
   therefore applies the effective Witt-lifting theorem outside the
   discrete second-Ext support in this setting. An arbitrary nonconic
   spectral object has not been put in that setting.

2. **The geometry of nonnormal contactification is now explicit.**
   D'Agnolo--Kashiwara's Lemma 2.5.1 and Proposition 2.5.3 provide
   continuous weakly holomorphic primitives and analytic contact graphs
   for arbitrary Lagrangian singularities. The graph is homeomorphic
   to the original support but can have a strictly larger finite
   local ring. The [primitive note](weak_primitives_and_contactification_of_singular_lagrangians.md)
   checks the nonnormal descent proof. The degree-four branch
   \(a=u^4,b=u^5+u^7\), times a line, has primitive
   \(f=4u^9/9+4u^{11}/11\notin R\); its real part has no ambient
   \(C^3\) extension. Thus an ambient smooth translation to the
   height-zero support is not an available general shortcut.

3. **There is a new coherent-symbol condition, and a verified strictness
   example for a prescribed quantization.** If a Laurent W module has
   a torsion-free rank-one lattice symbol \(F\), and comes from a
   clean multiplicity-one microdifferential object, then
   \(R[f]\subseteq\operatorname{End}_R(F)\). The canonical
   microdifferential lattice is a module over the contact graph ring;
   finite pushforward and pure-lattice uniqueness prove the condition
   for the original \(F\). For the preceding branch the polynomial
   \(b^4-4a^3b^2-a^5(a-1)^2\) gives an explicit companion formal
   connection with symbol exactly \(R\). Since \(f\notin R\),
   that particular clean rank-one W object has no clean
   microdifferential lift. The [new proof](contact_primitive_constraint_on_quantization_symbols.md)
   received two independent audits, including the exact finite-lattice
   pushforward source. This is not a spectral counterexample: it does
   not exclude other objects on the support. It shows that a direct
   formal-connection construction could avoid a genuinely stronger
   regular-contact requirement. The global sufficient bridge remains
   valid and has been annotated accordingly.

4. **The all-prime matrix lift now allows handles.** An invertible
   pair \((A,B)\) is an ordinary multiplicative-preprojective loop
   on an open locus via \(x=A,y=(B-I)A^{-1}\), since
   \((1+xy)(1+yx)^{-1}=[A,B]\). The
   [genus note](genus_decorated_multiplicative_witt_lifting.md)
   uses this integral coordinate change to prove the derivative and
   Witt-lifting results with arbitrary handle commutators. Schur
   objects lift, and arbitrary semisimplifications lift with their
   dimension vector. Bezrukavnikov--Kapranov's Theorem 5.3 identifies
   this model for compact nodal curves with arbitrary normalization
   genera, removing the earlier rational-component restriction in
   that application. It is not a model theorem for arbitrary spectral
   surfaces or their arithmetic objects.

5. **A direct nonconic Riemann--Hilbert route has been checked for
   applicability.** Kuwagaki's arXiv:2202.04400, Theorem 14.1, uses
   compatible complex sectorial sheaf quantizations with analytic
   Novikov coefficients. It avoids an initial E-contactification lift,
   but its se/de coefficient algebra already inverts \(h\). Its
   inverse does not automatically provide a global strict asymptotic
   lattice. Remark 5.7 gives a narrower W(0) construction from such a
   strict input. General characteristic/microsupport equality is
   Conjecture 13.21, with the summable-flat-connection case explicitly
   verified immediately afterward. The
   [bounded source audit](hbar_riemann_hilbert_direct_bridge_audit.md)
   records the extra input and exact limits; it does not treat the
   paper's abstract as a formal-lattice or arithmetic-transfer theorem.

This continuation is **progress**. The unrestricted objective is still
unproved, with no restrictions removed from its scope. The next
construction must supply an actual complex object from the arithmetic
data and a compatible global untwisted lattice. Neither a homeomorphism
of contact supports nor the matrix lifting theorem supplies that
construction for arbitrary singularities and multiplicities.

## Previous continuation: actual lifts in local and quiver models

The previous continuation is **progress**: it identified the stratified
obstruction sheaves and separated the integral-model questions. The
following results now sharpen the coefficient-transfer step.

1. **One-step boundary variation and all-orders character variation are
   different.** For \(J=\operatorname{fib}(C\to D)\), changing an
   arbitrary one-step smooth lift removes the image of
   \(H^1D\to H^2J\); the resulting quotient is
   \(\ker(H^2C\to H^2D)\). For an actual character over a complete
   mixed-characteristic DVR, deep congruence variations give only
   \(W=\operatorname{Hom}(H_1(U,\mathbf Z)/\mathrm{tors},k)\).
   The [variation note](varying_smooth_lifts_and_relative_obstructions.md)
   proves the resulting exact sequence for allowed variations and the
   all-prime logarithm bound. These formulas received independent review.
   Their deformation interpretation still requires the specified
   integral category and restriction functor; they do not identify an
   obstruction with \(d_y\).

2. **Multiplicative preprojective Schur representations lift at every
   prime.** With Teichmüller parameters, the exact determinant identity
   makes each divided lifting defect have total trace zero.
   Crawley--Boevey--Shaw's differential calculation, valid in all
   characteristics, makes every such defect correctable at a Schur
   representation. Completeness gives a free Witt lift. Decomposing
   into simples over finite endomorphism fields also proves that every
   representation's semisimplification lifts with its dimension vector.
   The [quiver note](multiplicative_preprojective_witt_lifting.md)
   records the proof and distinguishes dimension-vector preservation
   from preservation of arbitrary microsupport tests. No comparison
   identifying arbitrary arithmetic spectral objects with this quiver
   category has been proved. A separate nodal-surface sheaf example
   shows that the Verdier-dual-unit trace naturally has dualizing-complex
   target and cannot automatically be replaced by an ordinary scalar
   determinant trace.

3. **An actual finite real microlocal germ can be lifted when its own
   second self-Ext vanishes.** Real finite-front antimicrolocalization
   identifies the germ with a sheaf germ modulo constants. Normalizing
   the representative by killing its stalk, followed by constructible
   stabilization, gives one bounded ordinary sheaf complex with vanishing
   second self-Ext. An integral finite triangulation and successive
   differential corrections then give an effective Witt lift on that
   fixed complex; perfect Morse tests preserve clean support and generic
   ranks. The [local lifting note](ext_two_vanishing_microlocal_germ_lifting.md)
   supplies this object-specific model. Crucially, the Ext group must
   belong to this same real microlocal category. Identifying it with the
   descended symplectic Hom complex satisfying the perverse estimate
   remains a hypothesis; a complex projectivization can add a circle
   contribution. The result does not fix the Teichmüller smooth lift or
   remove global descent and exceptional-point obstructions.

This continuation is **progress**. The clean-extension answer remains
conditional on actual complex coefficients, the requisite category
comparison, and compatible untwisted global lattice data. A general
local implication from clean support to the prescribed identity
\(d_y=0\) is still neither proved nor refuted here. The unrestricted
arithmetic spectral-realization objective remains unproved, including
all singularities, multiplicities, and residue primes.

## Previous continuation: stratified obstructions and integral microlocal models

The preceding user-facing answer clarified the scope of clean extension
and did not advance the arithmetic construction; it is classified as
**no progress** for the continuation check. The current worktree was
revalidated, and the following work now changes the proof state.

1. **There is a reduction allowing arbitrary singular curves.** Under the
   explicit Hom-perversity and constructibility hypotheses, the internal
   endomorphism complex \(K\) of a surface microsheaf has cohomology only
   in degrees zero, one, and two. Its degree-two sheaf has finite support
   on a compact surface, so local second self-Ext vanishes at general
   points of every singular curve, without a rank or embedding-dimension
   restriction. Global second self-Ext still has contributions from
   \(H^2(\mathcal H^0K)\), \(H^1(\mathcal H^1K)\), and
   \(H^0(\mathcal H^2K)\), through a spectral-sequence filtration.
   The [new stratified note](stratified_microlocal_deformation_obstructions.md)
   proves these statements and keeps the arithmetic category comparison
   explicit.

2. **The relative lifting problem is more precise.** If the smooth lift
   and its identification are fixed, its endomorphism fiber is
   \(R\Gamma_S(Y,K)\), with \(S=\operatorname{Sing}Y\).
   Writing \(\mathcal Q^q=\mathcal H^q(i_*i^!K)\), its degree-two
   cohomology sits in the exact sequence
   \[
   0\to H^1(\mathcal Q^1)\to H^2_S(Y,K)
     \to H^0(\mathcal Q^2)\to H^2(\mathcal Q^1).
   \]
   For finite isolated singularities, \(H^1_S=0\) and
   \(H^2_S=\bigoplus_y B_y\). With a specified Verdier self-duality
   of \(K[2]\), on a general smooth singular-curve stratum \(C\)
   one has \(\mathcal Q^2|_C=(\mathcal H^0K|_C)^\vee\).
   Dualizing the unit supplies a quotient onto \(k_C\). Thus this
   relative obstruction sheaf is necessarily nonzero even where the
   absolute local second self-Ext vanishes. A general argument must
   control actual classes or vary the smooth lift, rather than aim for
   vanishing of every relative obstruction space. These are verified
   sheaf-theoretic formulas;
   their coefficient-obstruction interpretation uses the stated integral
   deformation model. The shifts, exact sequence, and illustrative
   punctured-disk lifting obstruction received independent review.

3. **A finite-test model removes one categorical lifting obligation.**
   Given an integral finite incidence algebra \(A\) and finitely many
   perfect tests with sum \(Q\), the
   [Morita note](finite_test_microlocal_morita_model.md) proves
   \[
     D(A)/Q^\perp\simeq D(\operatorname{End}_A^\bullet(Q)^{\rm op}).
   \]
   The dg algebra and tests commute with coefficient extension. In
   particular, one need not lift each invisible object separately.
   Identifying this presentable quotient with the actual microlocal
   category, its bounded objects, and its restriction functors remains a
   geometric task. The result does not confuse ordinary-diagram Ext
   with localized Ext or assert automatic effectivity.

4. **The actual norm lattice cannot supply a positive lift by invisible
   modifications.** In a bounded local norm chart,
   \(0\to L_+\to\mathcal P\to F\to0\) with constant \(L_+\)
   makes \(\mathcal P\) and its torsion quotient \(F\) isomorphic
   microlocally away from zero. Their generic fibers are invisible, and
   that property persists under invisible modifications and finite
   cones or summands. Derived reduction at a regular jump has two
   visible adjacent-degree microstalk groups. The
   [new obstruction note](norm_lattice_perverse_transfer_obstruction.md)
   gives an independently checked perverse disk calculation demonstrating
   their cancellation. A different free integral lift may exist; this
   is not a spectral counterexample. The
   [positive-cycle transfer criterion](perverse_cycle_transfer_and_positivity.md)
   remains useful for such a different lift, but not for the original
   lattice itself.

5. **The characteristic-zero cubic calculation now controls the full
   canonical symbol.** The
   [analytic Weyl note](cubic_analytic_weyl_self_ext.md) constructs the
   two allowed cubic CM lattices, proves their analytic Laurent self-Hom
   complexes are \(\mathbf C((h))_Y\), and hence gives \(B_0=0\)
   for these objects. The holomorphic-germ averaging argument was checked
   independently, without spatial formal completion. Codimension-two
   uniqueness and pure-lattice uniqueness then identify the original
   canonical symbol of an existing regular cubic object with the CM
   module. This is a characteristic-zero cubic result; it neither proves
   the corresponding finite-field Ext vanishing nor identifies \(B_y\)
   with \(d_y\).

6. **A cubic integral lift has a finite-cutoff construction, with the
   remaining comparisons isolated.** The
   [new augmentation note](cubic_finite_cutoff_witt_augmentation.md)
   checks the exhaustive chord inventory below each finite action cutoff:
   the degrees are \(2m-1+j\), and one can arrange exactly one
   degree-one chord. Its integral norm relation is consequently the
   only equation seen by an augmentation killing all positive-degree
   generators. Such cutoff augmentations exist over Witt quotients
   for a nontrivial order-three character when \(p\ne3\).
   A finite-set inverse-limit argument then gives a Witt augmentation
   conditional on the stated integral filtered continuation maps.
   A separate integral CE/microstalk comparison produces the lifted
   germ, with its given reduction identified by codimension-two full
   faithfulness. The complete anchored based-loop integral continuation
   and comparison package has not been verified; the note does not
   promote these conditional conclusions to an arithmetic lifting
   theorem.

This continuation is **progress**. None of these results constructs the
required complex quantization from an arbitrary p-adic representation.
The objective remains unproved with its full scope: arbitrary singular
surfaces, all generic multiplicities, and all residue primes.

## Previous continuation: coefficient lifting and its singular obstruction

The preceding user-facing turn clarified clean-extension sufficiency but
did not advance the proof, so it is classified as **no progress**. The
current worktree was rechecked. This continuation made the following
verified progress toward the actual arithmetic-to-complex gap.

1. **A pointwise coefficient-lifting criterion is now explicit.** In a
   fixed integral finite diagram model, a lift with free modules of the
   original ranks at its vertices preserves every acyclic or pure
   single-degree microstalk test automatically. The perfect test complexes
   reduce to their minimal complexes over the coefficient DVR; no
   additional flatness hypothesis on their cohomology is needed. Vanishing
   of the diagram self-\(\operatorname{Ext}^2\) is a sufficient condition
   for constructing the lift, by successive divided composition defects.
   This is a criterion at the actual prime, not an exceptional-prime
   transfer assertion. See
   [the mixed-characteristic lifting note](mixed_characteristic_diagram_lifting_criterion.md).
   It remains conditional on the integral diagram, the lift, and any
   relative normalization/descent constraints.

2. **The actual-lattice shortcut fails at first order in a concrete model.**
   The old Fano incidence obstruction was sharpened: its residue diagram
   comes from honest neighboring \(\mathbf Z_2\)-lattices, but no lift
   preserving its vertex ranks exists over \(\mathbf Z/4\). The explicit
   divided composition defect comes from
   \(v_4+v_5-v_6=2e_1\). This distinguishes lifting the residue diagram
   from realizing it by full-rank mixed-characteristic lattices. It has
   not been shown to occur in an actual clean harmonic spectral diagram,
   so it is not a counterexample to the goal.

3. **The missing local self-Ext contribution is identified.** For an
   isolated surface germ, assume the full complex-constructible microlocal
   object has internal Hom complex \(K\) with \(K[2]\) perverse and
   \(K|_U=k_U\). Recollement gives
   \[
   0\to E_y^1\to H^1(L_y,k)\to B_y\to E_y^2
      \to H^2(L_y,k)\to G_y\to0,
   \qquad
   B_y=\operatorname{Hom}_{\operatorname{Perv}(Y,k)}(k_y,K[2]).
   \]
   Here \(E_y^q=H^q(i^*K)\), and \(L_y\) is the link. For a lens
   link in characteristic coprime to its order, this yields
   \(E_y^1=0\) and \(E_y^2\simeq B_y\), not vanishing of
   \(E_y^2\). Thus the punctured line's rigidity does not remove the
   possible singular coefficient-lifting obstruction. The
   [self-Ext note](singular_microlocal_self_ext_obstruction.md) states all
   complex angular-descent and Hom-perversity hypotheses explicitly and
   does not identify this group with \(d_y\). It received an independent
   audit. Ordinary diagram Ext and localized microlocal Ext remain
   distinct unless their comparison is supplied.

4. **The approximation alternative has a sharper conditional endpoint.**
   One sufficiently ample curve with prescribed tangent jets detects the
   full finite-dimensional Hitchin base and surjects on fundamental groups.
   For \(\mathrm{SL}_2\), the DDW curve theorem then proves that a
   prescribed marked-length point in the complex Morgan--Shalen boundary
   suffices for realization on projective \(X\). The algebraic hypothesis
   is equivalent to a semivaluation of the complex character algebra,
   trivial on complex constants, matching all truncated trace valuations;
   Jonsson's hybrid openness gives an all-word complex approximation.
   The [boundary audit](global_spectral_boundary_horizontalization_audit.md)
   proves this conditional reduction and gives an unbounded smooth-curve
   countertest to automatic transfer of mixed-characteristic valuations.
   It does not assert that projective-group arithmetic spectra satisfy
   that hypothesis, or prove the higher-rank analytic comparison.

These are **proof progress**, with independent checks, but no arbitrary
arithmetic diagram has been shown to lift. The full objective remains
unproved, including all singularities, multiplicities, and residue primes.

## Previous continuation: logarithmic disk asymptotics and singular curves

The [forced-logarithm calculation](quintic_short_disk_forced_logarithm.md)
shows that a normalized quintic shortest disk, if it exists, must satisfy
\[
 \operatorname{Re}\zeta(f(iy))-\frac18
       \sim\frac{1}{225\pi}\frac{\log y}{y}.
\]
The coefficient was independently checked. This excludes a holomorphic
power-series ansatz at the puncture, but not the disk. The bounded
[existence search](quintic_disk_existence_search_2026_09_05.md), using the
required logarithm and slow fractional modes, produced neither a verified
candidate nor a nonexistence theorem. The disk count \(N\) remains unknown.

The [codimension-one audit](codimension_one_quantization_reduction_audit.md)
proves a planar-product reduction under the explicit embedding-dimension
at-most-three hypothesis, and constructs a scalar formal quantization in
that subclass. The existing embedding-dimension-four example shows why the
reduction is not automatic along arbitrary singular curves. For that
example the normalization intersection complex has characteristic cycle
equal to the desired conormal plus three copies of the point conormal;
after the finite-polarization change this extra component meets the whole
singular curve. This rules out that particular construction, not all clean
objects. These results and their limitations were independently checked.

## Previous continuation: gluing and a shortest-disk reduction

The immediately preceding goal turn answered the user's sufficiency
question and clarified existing results. It did not advance the
realization proof and is classified as **no progress**. The current
worktree and source statements were rechecked before the following new
work was carried out.

1. **The codimension-two gluing step is now proved.** The
   [new gluing note](codimension_two_quantization_gluing.md) uses Petit's
   local-cohomology vanishing to prove that a fixed complex Laurent
   quantization on the complement of codimension two, together with local
   clean extensions, glues uniquely. This part permits arbitrary supports
   and multiplicities. For locally irreducible rank-one supports, the
   pure-lattice uniqueness lemma also glues local integral lattices to a
   specified complement lattice after uniquely determined powers of
   \(h\). Codimension-one data must already be supplied.

2. **Properness strengthens the rank-one endpoint.** Under those global
   hypotheses, the original pure rank-one symbol is automatically CM:
   its finite pushforward is torsion-free and stable; the global formal
   connection forces zero Chern classes; the Higgs Bogomolov inequality
   then eliminates its reflexive-hull quotient. Thus its original Higgs
   pushforward already realizes the spectral cycle. This does not require
   proving local \(d_y=0\), and does not assert such pointwise vanishing.
   The proof and its assumptions were independently audited.

3. **A new disk obstruction was proved for every odd monomial degree
   at least five.** The
   [reflection note](monomial_cone_zero_moment_disk_exclusion.md) specifies
   an integrable holomorphic upper-half-plane model and the exact
   one-ended growth hypothesis. Its quadratic moment is constant; the
   zero-moment case is impossible. After normalizing a nonzero moment,
   a sublinear maximum principle confines one invariant to a vertical
   strip. It forces all four holomorphic coordinates to be nonzero in
   the interior, and reflection and boundary positivity exclude their
   finite boundary zeros as well. These are boundary-value theorems,
   not a claim that the CE differential has been computed.

4. **The remaining shortest quintic coefficient has only two possible
   loop labels.** With a uniform shortest-chord asymptotic, the
   [winding and symmetry note](quintic_short_disk_symmetry_and_coefficients.md)
   proves that the two moment signs have inverse labels
   \(r^{\pm(n+1)/2}\), with the stated capping conventions. For the
   quintic these are \(r^2,r^3\). If the required disk-model comparison
   and signed count are supplied, a shortest coefficient therefore has
   the form \(ar^2+br^3\). Its simultaneous root with \(r^5=1\)
   requires \(a^5+b^5=0\). The subsequent
   [orientation audit](quintic_short_chord_orientation_audit.md) checks the
   involution's positive sign under explicit EES capping and spin
   conventions: the normal punctured cap has even index, the global
   grading loop changes it by four, and the two endpoint spin signs
   cancel. The conditional coefficient shape is consequently
   \(N(r^2+r^3)\). The integer \(N\), its nonvanishing, and the
   analytic count/comparison remain unproved. The orientation calculation
   received an independent audit and is not being used as a substitute
   for those missing analytic steps.

This continuation is **progress**: it removes a gluing obligation under
explicit general hypotheses and proves new analytic restrictions and
loop labels for the first nonnormal arithmetic test. It does not yet
construct the required complex object from the p-adic representation,
and the unrestricted objective remains unproved.

## Previous audit: clean extension versus realization

The user's local sufficiency question has the following precise answer.
For the twisted cubic, clean extension forces a monodromy relation, and
the explicit coherent-module calculation converts that relation into
vanishing of the local defect. For a finite-field microline, the chosen
complex character must retain the order-three monodromy; a faithful
character does so. We have not proved or refuted the corresponding
clean-extension-implies-zero-defect assertion for arbitrary singularities.
Even a local complex regular holonomic object is not yet a proof of that
assertion. A global good untwisted complex quantization is a different,
stronger sufficient input for realization of the spectral cycle; the
general arbitrary-cycle argument can change the coherent spectral module
and does not assert pointwise vanishing of its local defects. In the
pure rank-one locally irreducible situation, the subsequent gluing
corollary strengthens this: the original symbol is already CM and its
original pushforward realizes the spectrum.

The intervening bounded audits made the following progress:

* [The lattice audit](regular_holonomic_cm_lattice_audit.md) proves that
  two good lattices in the same Laurent object with torsion-free rank-one
  symbols on the same reduced irreducible support differ locally by a
  power of the formal parameter. Thus replacing such a lattice cannot
  repair a non-Cohen–Macaulay symbol. The general existence of a CM symbol
  remains unproved and unrefuted. A Hodge enhancement of the full singular
  object supplies a conditional CM criterion; finite micromonodromy alone
  has not been shown to supply that enhancement.
* [The gamma-sheaf audit](gamma_sheaf_filtration_automaticity.md) proves
  that several ordinary-sheaf and injectivity conditions follow from
  generic data once an appropriate whole-front representative and boundary
  map exist. It does not construct those representatives or maps.
* [The Reeb-chord calculation](monomial_cone_reeb_chords.md) identifies
  the shortest chords of the odd monomial cones: their normalized action
  is \(1/(2(n-1))\), in two clean circle families. The endpoint rotations
  and contact capping calculation give perturbed chord degrees 1 and 2.
  The two axial-cap areas were also computed, including the covering
  qualification. The disk differential and its monodromy relations remain
  uncomputed, so no arithmetic exclusion follows from these calculations.

These calculations are proof progress. The answer to the user's
sufficiency question clarifies their scope and makes no additional claim
of arithmetic-to-complex transfer. The full objective remains unproved.

## Previous continuation: explicit nonnormal quantization tests

The immediately preceding user-facing answer clarified the distinction
between clean arithmetic microsheaves and global complex quantization.
It did not change the proof status and is classified as **no progress**
for the goal's continuation check. The current files were revalidated,
and the following new work was completed.

1. **An explicit nonnormal local test was completed.** For the isolated
   Lagrangian cones
   \(Y_n=(u^n,u^{n-1}v,uv^{n-1},v^n)\), the
   [geometry calculation](monomial_cone_local_defects.md) proves that
   the normalization is the scalar quotient \(\mathbf C^2/\mu_n\),
   and computes every character-module correction:
   \[
   d_j=\frac{(j-(n-2)/2)^2}{2n}+\frac{n-4}{24}.
   \]
   The conductor is isolated; its length is \(\binom{n-1}{3}\).

2. **First-order quantization was classified for degrees 3 through 8.**
   The [quantization note](monomial_cone_first_order_quantization.md)
   gives an exhaustive grading reduction to a finite rational linear
   system. All 33 cases were computed and independently audited. Only
   \((n,j)=(3,0),(3,1),(4,1)\) admit a lift; the same matrices give an
   exact all-orders flat connection in each positive case. All 30
   negative cases have checked linear obstruction certificates in
   [the output data](monomial_cone_quantization_results.json).
   In degree five, each character has a short certificate; for \(j=1\),
   three scalar equations require the same expression to equal both
   5 and 6. This is a fixed finite computation, not an extrapolation to
   every degree.

3. **A necessary restriction on complex spectra follows.** Every
   coherent rank-one Cohen–Macaulay module on these isolated germs is
   a pushforward of one of the normalization's character modules.
   The harmonic lambda-family of a complex local system would provide
   a first-order lift. Thus the whole reduced multiplicity-one germs
   \(Y_5,Y_6,Y_7,Y_8\) are excluded from complex-local-system spectra,
   in the displayed model and under linear symplectic changes.
   Finite-projection quantization preserves the classical module when
   changing polarization. This is a new concrete restriction the
   arithmetic side must satisfy if the full goal is true. No arithmetic
   example or arithmetic exclusion of these germs has been established.
   The statement does not apply separately to components meeting at the
   same phase-space point or to higher generic multiplicities.

4. **The first-order global criterion was strengthened and audited.**
   The [Atiyah-class audit](first_order_quantization_arbitrary_cycle_audit.md)
   now gives a first-jet/Baer-difference proof for coherent central
   sheaves, including the nonfree case. A flat first-order lift forces
   vanishing positive rational Chern character. Torsion-freeness and
   semistability remain separate hypotheses for the realization
   consequence. Duplicate versions of the harmonic-family converse
   in the all-orders note were merged into one proof.

The front intersection-cohomology test is recorded separately in
[monomial_cone_front_ic_test.md](monomial_cone_front_ic_test.md).
It detects extra characteristic-cycle components for the supported
IC construction, but does not classify all full microlocal objects.
It is not being used to claim an arithmetic exclusion.

This continuation is **progress**, since it adds explicit verified
obstructions, a positive nonnormal formal quantization, and a necessary
local restriction for complex realizability. The unrestricted theorem
is still unproved.

## Previously established progress

1. **Arbitrary-cycle formal criterion proved.**
   [Semistable reduction](dq_semistable_reduction_arbitrary_cycles.md)
   removes the previous integral multiplicity-one assumption. A coherent
   h-flat formal h-connection produces a zero-Chern polystable Higgs
   bundle with its original generic central cycle. The central Higgs
   exact sequences at each elementary modification prove preservation
   of joint eigenvalues and all multiplicities. Langer's Theorem 5.1 was
   checked in its stated DVR/Lie-algebroid setting; the stable-factor
   endpoint was also checked using Hodge index and Higgs Bogomolov.
   Simpson's harmonic-bundle lambda-family proves the converse. Thus
   the formal criterion is an equivalent existence target, with the
   coherent spectral specialization allowed to vary.

2. **Finite microsupport tests proved and independently critiqued.**
   [The fixed-triangulation lemma](finite_microsupport_tests_for_fixed_triangulation.md)
   reduces microsupport containment to one integral perfect microstalk
   test per connected component of the smooth conormal Legendrian.
   The bounded ordinary-sheaf parameter presentation is finite type.
   Its exceptional-prime bound is uniform over all allowed supports
   inside that fixed conormal set. This does not give the required
   uniform ambient models for varying periodic fronts.

3. **The approximation alternative was made more precise.**
   [The rigidity and tropical audit](rigidity_integrality_spectral_realization.md)
   proves finite-coordinate complex logarithmic approximation outside
   finitely many primes, using a finite rational tropical basis.
   A trace-cancellation example explains why this does not yet control
   all building lengths. The zero-Hitchin-image case is an existing
   all-prime positive case by integrality; it is not an obstruction
   coming from the general rigid-integrality conjecture.

The existing DQ, uniform-transfer, and arbitrary-surface summaries were
updated in that continuation to reflect item 1. The delivered
normal-surface TeX exposition has not been changed by this continuation.

## Completion audit against the full objective

| Requirement | Evidence and status |
| --- | --- |
| Preserve the full Hitchin datum and multiplicities | Proved for the formal-connection reduction, including every lattice modification and polystabilization. |
| Allow arbitrary singularities | The formal-connection reduction makes no assumption on them. The arithmetic construction is still missing. |
| Allow reducible and repeated components | Now covered by the formal-connection reduction through semistable reduction. |
| Produce a complex local system with zero Chern classes | Proved after the global formal object is supplied; not yet constructed from arbitrary V. |
| Start with the given p-adic representation | The needed global complex quantization has not been derived from its norm/lattice data. |
| Treat every residue prime | Not established. Finite-type and tropical transfers alone leave exceptional primes. |
| Prove pointwise vanishing of prescribed local defects | Not required for this global route and not asserted. |
| Address singularities beyond the normal case concretely | The four-monomial cone computations above give new local necessary conditions and one positive nonnormal quantization; they do not cover arbitrary singularities or construct the arithmetic comparison. |

## Next proof obligations

The direct route must construct a global coherent h-flat formal
h-connection with the prescribed central cycle from the arithmetic data.
A good global module over the untwisted cotangent DQ algebra is a
sufficient input. A finite-field microline or a twisted Laurent object
is not yet that input.

The whole multiplicity-one quintic comparison has now been settled
for the fixed model in sufficiently large residue characteristic by
the focused continuation at the top of this ledger. Its exceptional
primes, uniformity under varying symplectic identifications, and the
other excluded cones still require attention. An actual p-adic
representation producing a germ excluded from complex spectra would
refute the full goal; a local algebraic cone alone is not such a
representation. The supported-IC front calculation alone still cannot
replace the full singular microlocal argument.

For the coefficient-transfer approach, the new finite-test lemma suggests
constructing relative integral Morse kernels for finitely many ambient
front models, including their descent and period data. Such a construction
must prove specialization to the actual fibers and the bounds on the
ordinary representatives. The relative characteristic-cycle results of
[Fernandes--Kudomi--Takeuchi, Section 3](https://arxiv.org/html/2603.14821)
provide useful relative microlocal tools, but their stated
characteristic-zero cycle comparison is not this integral, all-coefficient
finite-model theorem.

The pointwise mixed-characteristic alternative now has an explicit
obstruction complex. One may try to lift the actual fixed-rank diagram
directly, or prove its successive composition-defect classes vanish. For
isolated singularities, the new microlocal self-Ext calculation identifies
the possible point term in the full internal Hom. Establishing its
vanishing for actual arithmetic objects would require the corresponding
complex-constructibility and integral deformation comparisons; topology
of the smooth microline alone does not supply these statements.

For the approximation route, finite coordinate valuations must be upgraded
to enough building data to identify the prescribed harmonic spectral
differential, with control of the exceptional primes. No such upgrade is
claimed here.

There is no verified counterexample to the objective in these notes.
The goal remains active; the present pass made proof progress but did not
complete the arithmetic-to-complex construction.
