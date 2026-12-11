# Dependency audit of the finite-order constructible construction

September 2, 2026.

This checks the interfaces in Sections 65--70 of
[the synthesis](global_constructible_descent_attempt.md), together with
the prescribed full update and the mixed-transport bound. It does not
replace the individual proofs of the local Milnor and propagation
lemmas. The audited setup is a smooth compact complex surface \(X\),
a smooth finite holomorphic Lagrangian \(Y\hookrightarrow T^*X\),
and integral real periods of the closed form \(\lambda_Y\), with
coefficients \(k=\mathbf F_2\). In particular it includes the smooth
projective spectral setup of the original question.

With the prescriptions below, the required outputs of successive
steps match their inputs. The review found no remaining dependency
gap in this construction. In particular, it requires neither a
smooth branch divisor nor a curve-fibration reduction.

## 1. Fix finite-order parameters without using an integer endpoint

For an ordinary quotient modulo \(t^n\), choose
\[
             T=n+\tfrac12,\qquad H>T,
\]
and one larger coarse action window for the support estimates.
Curvature is corrected to \(I_T\); physical wall expressions are
retained modulo the auxiliary actual ideal \(I_H\). A central
homogeneous truncation must lie strictly beyond \(H+2\epsilon\)
on its chosen collar. A central cutoff is not silently identified
with the same actual gain cutoff.

Choose the initial positive gain \(a_0\) nonintegral. After obtaining
the uniform positive step bound, take \(h\) smaller than that bound
and than \(a_0\), and avoid the countable set
\[
 \left\{\frac{m-a_0}{j}:m\in\mathbf Z,\ j\in\mathbf Z_{>0}\right\}.
\]
Use steps of width \(h\) and a final shortened step to \(T\).
All band endpoints are nonintegral, and the strict inequalities
\(b<2a\) and \(a+\delta>b\) can be retained.

This avoids a genuine endpoint issue in a same-source period copy:
at an exact endpoint \(m\), the acting space can involve
\(\operatorname{End}(W)\), rather than the entire end-space Hom.
On the chosen grid, such a copy is either zero in the band or has
\(a<m<b\). After shrinking its central star, it then has
\(I_a=\operatorname{Hom}(V,V)\) and \(I_b=0\).
Its one strict angular sign and the actual panel identities give
the required constant representative. No exact-integer lifting
claim is needed by this algorithm.

## 2. The initial reference and the actual side sequence

The graph reference uses the genuine period local system over
\(k[\Gamma_0][[t]]\), including its residual imaginary-period line.
The local graph-to-Milnor maps have this same domain. Consequently
\[
                        h_{ij}=B_iB_j^{-1}
\]
is a strict pointwise labelled cocycle on the common chamber
complement. Initial central-residue comparisons are made with that
line before ordinary specialization, so their gain estimate is
also a labelled estimate.

For a current band, the acting adjoint maps agree with the
matched cap maps once its width is below every retained positive
frame discrepancy. Strict-side detection then descends the actual
base-sheaf sequence
\[
 0\longrightarrow C^{\rm src}
 \xrightarrow{\iota}E_+\oplus E_-
 \xrightarrow{\partial}A\longrightarrow0.
\]
This does not glue the ancestors' entire complex-value sheaves.

The physical panel identities and their complete actual collar
relations supply the closed-side extensions of
\(u=[gh^{-1}-1]\). Their uniqueness gives the global cochain
\(\beta\) with \(d\beta=\iota c\), and hence the particular
cocycle \(v=\partial\beta\). Thus the construction does not
replace an arbitrary ordinary degree-two obstruction by an
unrelated projected packet class.

These inputs are furnished by
[the initial reference](initial_global_side_cochains_from_graph_reference.md),
[angular descent](global_angular_band_descent_from_current_walls.md),
and [closed-side extension](bandwise_closed_side_extension_for_complete_wall_data.md).

## 3. The packet primitive and return to the original models

The exterior and branch calculation takes place in a common
realized cochain diagram mapping to the actual \(A\)-complex.
It keeps the cutoff incidence term:
\[
 \alpha_E=H_EPv,\qquad
 v_B=(1-P)v+H_EdPv,\qquad
 \alpha=\alpha_E+H_Bv_B,\qquad d\alpha=v.
\]
The branch relative primitive is literally zero on a thick normal
collar, so extension by zero is a cochain map. Longitudinal
coefficient collars vanish for the actual half-open gain band.
No transverse boundary is dropped, and no comparison of two
independently selected contraction operators is assumed.

Only the retained finite source, its compact continuation trace,
and its actual faces are used. The proof does not require a finite
triangulation of the full possibly accumulating \(\Gamma\)-label
sheaf.

The tube charts are auxiliary cochain charts. They do not become
new current frames. At each output star, actual critical reduction
and excision give central source and target cohomology maps
\(a_s,a_t\). A tube coefficient returns as
\[
                          M_{\rm orig}=a_tMa_s^{-1}
\]
in the original ancestor's adapted central chain, with the genuine
primitive recuts. Its strict central order \(g>a\) and the flag
sandwich imply actual gain at least \(g-2\epsilon>a\).
The maps \(a_s,a_t\) need not themselves extend to full ordinary
lattice isomorphisms.

This prescription matters: an arbitrary full tube comparison may
have a positive discrepancy \(\epsilon_T<a_0\). Conjugating current
frames by that discrepancy would introduce a new unaccounted
higher-order source. The central representative gives the correct
band class without inserting that discrepancy.

See [the actual contraction](compact_current_packet_contraction.md),
especially Sections 4, 6--8.

## 4. An actual comparison lift and an actual frame update

Given \(\alpha\), use its supplied homogeneous lifts \(M_i\) to
form the side cochain \(\lambda\). The unique current cochain
\(b\) satisfies
\[
                         \iota b=\beta-d\lambda.
\]
For the prescribed actual representatives \(m_+,m_-\) of its
two sides, the common central-bin construction gives
\[
 \widetilde b=(P_++P_0)m_++P_-m_- \in I_a.
\]
Its two side images are the required ones. Strict central bins
remain strict after shrinking; the zero-bin relation is an
actual \(I_b\)-relation. The nonintegral grid handles same-source
periods as in Section 1. Zero quotient components receive zero
new lift, while their old higher residuals retain their old
expressions.

Nonlinear angular factorization supplies \(G_i=1+L_i\), with
the prescribed first-band side lift and pure aligned physical
wall words modulo \(I_H\). Set
\[
 g'_{ij}=(1-\widetilde b_{ij})g_{ij},\qquad
 h'_{ij}=G_ih_{ij}G_j^{-1}.
\]
The exact residual identity is
\[
 1+R'_{ij}
 =(1-\widetilde b_{ij})(1+R_{ij})
   (1+\operatorname{Ad}_{h_{ij}}L_j)(1+L_i)^{-1}.
\]
Its linear part vanishes in \(I_a/I_b\); its nonlinear terms
have gain at least \(2a>b\). Thus \(g'\) is flat to the new
precision and agrees with the strict pointwise reference \(h'\).
Reverse comparisons are actual inverses. The next side-extension
step has actual current panel words, not merely additive
projector identities.

All terms in this formula retain their specified expressions.
In particular an arbitrary element of \(I_b\) is not appended
to the lift, and a nonlinear tail is not renamed as a fresh
birth-\(a\) atom.

These are the actual prescriptions in
[the full update](full_update_lifts_and_label_provenance.md)
and [nonlinear factorization](nonlinear_current_angular_factorization.md).

## 5. Uniform support and a uniform precision step

The fixed alphabet consists of the original source primitive
calibrations and the preselected smooth-stratum tube families.
A later long strip is a restriction along its actual central
continuation, not a new independently calibrated generating
family. Its nonlocal continuation is charged by branch action
length. After the label bound is proved, finitely many restrictions
of those fixed families supply the needed comparison gaps.

The actual branch output has a same-pair, same-label connection
to a nonzero input costing at most \(h/\cos\theta\): its normal
parts stay in fibers of the fixed action-preserving retraction.
The cohomology domains, thick collars, and spatial cutoffs can
all be placed in the prescribed nested profiles before \(h\)
is chosen. Exterior stopped prisms add only forward action;
cutoff incidences add no independent transport.

Direct local representative certificates have summable per-lineage
costs. This is not a bound proportional to the number of refined
cells. Existing residuals keep their certificates, and zero input
summands receive zero primitive.

For an acting word, include both positive atomic birth weights
\(e_\nu\) and native positive primary masses \(p_\mu\):
\[
                     \sum e_\nu+\sum p_\mu\le b.
\]
The native masses are not fictitious \(a_0\)-atoms. If the input
complexities satisfy the stated bounds, their total is at most
\[
 K\sum e_\nu+C\sum p_\mu\le \max(K,C)b.
\]
The full-update prescription supplies this word invariant,
including ordinary comparison corrections and retained higher
tails.

The mixed-transport theorem, with its fixed three-profile seam
and critical-vertex estimates, then gives the telescoping
complexity bound. It bounds labels before a compact allowed-mode
set is formed. Only then is the uniform noninternal primary gap
chosen. Internal small conversions remain in their full Milnor
blocks. The resulting positive width works through the fixed
target; it is not a succession of widths whose total might
converge below that target.

The argument may be applied conservatively at the auxiliary
working cutoff \(H\), while curvature correction stops at \(T\).
See [the mixed estimate](mixed_branch_transport_label_compactness.md)
and [the uniform-step argument](uniform_finite_precision_step_size.md).

## 6. Ordinary finite descent and completion

The objects being glued are still the original full-period local
Milnor lattices. For an integer \(n\), their periodicity gives
\[
 F_{s+n}=t^nF_s,\qquad
 I_n=t^n\operatorname{End}(F).
\]
Since \(T>n\), flatness modulo \(I_T\) gives a strict cocycle
on \(F_i/t^nF_i\). Specializing the genuine period coefficient
ring to \(\mathbf F_2\) therefore gives an ordinary sheaf with
free rank-\(r\) \(\mathbf F_2[t]/t^n\)-stalks and the original
local models. No flatness claim for arbitrary derived coefficient
specialization is needed: the actual isomorphisms and their
ordinary cocycle are specialized directly.

Such outputs for arbitrarily large \(n\) suffice; they need not
come with an independently constructed compatible tower.
The fixed-front finite-diagram compactness theorem chooses
compatible reductions, retaining a full-circle reference witness
on one fiber of each connected base component. The resulting
ordinary \(B\)-sheaf has free rank-\(r\) stalks and the prescribed
microlocal \(k\) in degree zero. Localization has zero nonzero
microsupport and is a rank-\(r\) \(k((t))\)-local system. The
whole-fiber witness fixes the geometric period, with increasing
circle holonomy \(t^{-1}\) in the chosen staircase convention.
The normalized microlocal coefficient line is \(k_Y\): the local
degree is fixed by the original models, their comparisons retain
the normalized microline, and a rank-one local system over
\(\mathbf F_2\) has no nontrivial scalar monodromy.

This final step is
[finite-diagram compactness from germs](finite_diagram_compactness_from_germs.md).
It is applied only after the preceding finite-order existence
argument; it is not used to assume that existence.

The result constructs the required ambient sheaf and its lattice
in a global local system. It does not construct a canonical
identification with a separate KPS object.
