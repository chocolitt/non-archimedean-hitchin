# A uniform gallery lift over a generic parameter disk

5 September 2026.

**Subsequent strengthening.** The
[coherent Puiseux-family theorem](bidisk_puiseux_gallery_coherent_witt_lifts.md)
now handles different pairwise exponents and arbitrary packet
multiplicities, and extends across the real wall-order loci excluded
below. Only discrete complex exceptional parameters are removed to
make the pairwise orders constant. The added input is
[path-independent integral braid transport](positive_braid_gallery_coherence_over_Z.md).
The proof below is retained as the earlier stable-order special case.

The one-variable gallery construction extends to a bidisk family
after excluding a nowhere-dense real-analytic locus in the smooth
parameter. This exclusion need not be complex analytic. The result
therefore gives local lifts at a dense ordinary-open subset of a
divisor, not a lift outside finitely many complex points.

## 1. Precise local input and conclusion

Let \(B=\Delta_z\times S\), where \(S\) is a complex disk,
and let \(D=\{z=0\}\). Consider an actual central norm-phase
residue, with fixed ambient residue space \(V=k^r\),
\[
             \mathcal F\subset V_{B\times(-\epsilon,\epsilon)}.
 \tag{1}
\]
Remove its common scalar height. Assume that on the finite cover
\(z=w^e\) its actual height branches are \(\operatorname{Re}H_i\),
where
\[
 H_i(w,s)=c_i(s)w^n+O(w^{n+1}),\qquad H_i(0,s)=0,
 \quad c_i(s)-c_j(s)\ne0\quad(i\ne j),\qquad n\ge e.
 \tag{2}
\]
The functions are holomorphic jointly in \((w,s)\), and deck
transformations permute the branches. There are no identical
repetitions among these \(r\) branches. We use the actual norm
properties proved in the
[clean-support note](clean_harmonic_norm_microsupport_arbitrary_spectra.md):
apartment regularity away from the reduced spectral discriminant,
locally constant residue flags on strict-height-order regions,
and the common partial flag at an equal-height wall.

After initially shrinking \(S\), there is a finite union \(E\)
of proper real-analytic zero sets in \(S\) with this property:
for every \(s_0\notin E\), some parameter disk \(S_0\ni s_0\)
and transverse disk \(\Delta_{z,0}\) admit a constructible lift
\[
 \widetilde{\mathcal F}\subset
       W(k)^r_{\Delta_{z,0}\times S_0\times(-\epsilon_0,\epsilon_0)},
 \qquad \widetilde{\mathcal F}\otimes^L_{W(k)}k\simeq\mathcal F,
 \tag{3}
\]
with finite free stalks and the actual attachment maps after
reduction. The generic characteristic-zero fiber has no extra
microsupport and retains the generic microranks. The result
holds in every residue characteristic.

If (1) is initially specified along \(D\) using its actual norm,
that central norm is constant after the stated scalar removal.
Indeed \(\partial_sH_i=O(w^n)\) uniformly. On \(w\ne0\),
the full apartment differential bounds the variation in the
\(s\)-direction by \(C|w|^n\). Integrating along paths in a
smaller parameter disk and taking \(w\to0\) proves constancy
by continuity. This justifies a single central norm-phase
ambient model when it was not already included in (1).

## 2. Uniform ordering of the actual walls

Write \(w=\rho e^{i\vartheta}\). For each pair set
\[
 G_{ij}(\rho,\vartheta,s)
   =\rho^{-n}\operatorname{Re}(H_i-H_j)
   =\operatorname{Re}((c_i(s)-c_j(s))e^{in\vartheta})+O(\rho).
 \tag{4}
\]
The expression extends real analytically to \(\rho=0\).
Every angular zero there is simple. The real-analytic implicit
function theorem gives finitely many jointly real-analytic
wall-root functions
\[
                    \vartheta=\vartheta_a(\rho,s).
 \tag{5}
\]
Choose a local angular cut and real lifts of the roots, including
their translates where needed. Uniform convergence in (4)
excludes any further roots for sufficiently small \(\rho\).

Consider every pair of root functions that can meet. If their
difference at \(\rho=0\) is not identically zero on \(S\),
exclude its zero set. If that leading difference is identically
zero, expand their difference as
\[
       \vartheta_a(\rho,s)-\vartheta_b(\rho,s)
                         =\sum_{j\ge1} b_{ab,j}(s)\rho^j.
 \tag{6}
\]
Either the two roots agree identically, or there is a first
coefficient \(b_{ab,j}\) that is not identically zero. Exclude
its zero set. All these coefficients are real analytic in the
two real coordinates of \(s\). There are only finitely many
root pairs, so their proper zero sets form the claimed \(E\).

At \(s_0\notin E\), shrink to a relatively compact parameter
disk on which every selected nonzero coefficient has fixed
sign and is bounded away from zero. Taylor remainder estimates
are uniform there. After one transverse shrinking, each pair
of actual roots is therefore either identical or strictly
ordered for all \(0<\rho<\rho_0\) and all \(s\in S_0\).
Their cyclic order is constant. This argument retains the thin
sectors produced by higher-order separation of equal leading
rays.

For leading roots belonging to two different differences, a
persistent equality means
\((c_i-c_j)/(c_k-c_l)\) is real-valued on an open parameter
set. This holomorphic ratio is then a constant real number.
Such identities cause no difficulty: equation (6) either
separates the actual roots at a finite order or keeps them
identical. A merely nonconstant ratio is handled by excluding
its real-value locus, not by treating it as an identity.

## 3. One actual closed gallery on the whole parameter disk

The ordered-wall sectors in
\((0,\rho_0)\times S_0\times S^1\) are connected: each is
parametrized by the radius, the parameter, and the fraction
of the angle between its two bounding root functions. The
actual residue flag is locally constant there and hence
constant on the entire sector. The partial flag at each
wall is likewise constant. These assertions descend to one
turn of the original \(z\)-circle; they do not require a
Witt-equivariant choice on the Puiseux cover.

The two opposite half-turns used in
[the curve gallery theorem, Section 6](higher_rank_homogeneous_gallery_residue_lifts.md)
can be chosen uniformly. Put \(\alpha=n/e\). Choose a base
angle \(\theta_0\) regular for all leading differences at
\(s_0\) at the three angles
\[
 \theta_0,\qquad \theta_0+\pi/\alpha,
                    \qquad\theta_0+2\pi/\alpha.
 \tag{7}
\]
They remain regular after shrinking \(S_0\). Every pair of
leading weights changes order exactly once in each half-turn;
the uniform simple-root description gives the same assertion
for the actual weights. Since \(\alpha\ge1\), both half-turns
fit in a single base circle.

At an off-divisor crossing, apartment regularity gives a
common splitting basis, whose reductions form a basis of the
central residue space. A single crossing is therefore an
unfolded adjacent flag exchange. At a simultaneous crossing,
refine each reversed equal-weight block by a minimal gallery
inside its fixed partial flag. Each half-turn is a reduced
gallery of opposite endpoint flags. The entire family thus
has one closed gallery satisfying the two-opposite-half-turn
lifting lemma of the cited note.

Lift that one finite gallery to \(W(k)\), and use its same
lifted flags on all sectors over \(S_0\). Keep the actual
height functions in (4). The strict-threshold condition and
the common surviving partial flags define a subsheaf of the
constant \(W(k)^r\)-sheaf. At \(D\) its stalk is zero for
\(t\ge0\) and the full ambient module for \(t<0\).
Every assigned stalk occurs locally, and all maps are actual
inclusions into the same ambient module. This proves (3),
including its compatibility throughout the parameter disk.

All domains used here are subanalytic and admit a finite local
triangulation. Every local Morse test is a perfect Witt complex
whose derived reduction is the corresponding test of
\(\mathcal F\). Derived Nakayama preserves vanishing tests
and tests with one residue copy in one degree. This proves
the stated microsupport and microrank conclusions.

## 4. Why the topology of the exceptional set matters

Even leading coefficients can change angular order along a
real curve. For example, take
\[
                H_1=0,\qquad H_2=w^n,
                     \qquad H_3=s w^n
 \tag{8}
\]
near a real parameter \(s_0\ne0,1\). The coefficients are
pairwise distinct, but the three leading heights have a
simultaneous angular crossing when \(s\) is real. The
resolved angular order changes on opposite sides of that
real axis. Thus no complex-analytic exceptional subset of a
disk removes every such coincidence.

Example (8) itself is diagonal and lifts over the entire
bidisk using its fixed basis. It is not an obstruction to
Witt lifting. It shows only that the stable-gallery argument
does not cover all parameter points. Extending across the
excluded real-analytic loci would require checking the
compatibility of gallery changes in two parameters. Neither
contractibility of \(S\) nor the existence of all individual
curve lifts supplies that compatibility automatically. The
construction above makes no Fano-incidence or nonliftability
claim at those exceptional parameters.
