# Labelled neutralizations and the value-sheaf descent interface

September 2, 2026.

There are two independent issues in passing from the local angular
relative complex to an actual global matrix defect. Specialization
can identify opposite-side action labels. Also, coherent comparisons
of reduced central critical models do not, by themselves, compare
the full ancestor value sheaves. The second failure is already
visible in an explicit Airy example over \(\mathbf F_2\), before
questions of global period propagation arise.

## 1. Opposite-side labels can have the same specialization

Let a genuine connector have complex action \(Z_0(x)\), and suppose
a loop at its source has purely imaginary period \(ip\), \(p>0\).
Concatenating that loop or its inverse \(N\) times gives genuine
connectors with actions
\[
 Z_\pm(x)=Z_0(x)\pm iNp.
 \tag{1}
\]
Their real gains agree. On a sufficiently small fixed neighborhood,
choosing \(N\) large makes
\[
 \eta(Z_+)>0,\qquad \eta(Z_-)<0,\qquad
 \eta(z)=\operatorname{Im}(e^{-i\theta}z),
 \quad \cos\theta>0.
 \tag{2}
\]
Nevertheless the prescribed specialization gives
\[
 \chi(T^{\gamma_+}M)=\chi(T^{\gamma_-}M)=t^mM,
 \qquad \chi(T^\gamma)=t^{\operatorname{Re}P(\gamma)} .
 \tag{3}
\]
Thus the images in the ordinary acting layer of the two labelled
strict-sign subobjects can have nonzero intersection.

This phenomenon is compatible with compact projective spectral
geometry. Take
\[
 E=\mathbf C/(\mathbf Z+iT\mathbf Z),\qquad
 X=E\times\mathbf P^1,\qquad Y=\operatorname{graph}(dz)\subset T^*X.
 \tag{4}
\]
Its real Liouville periods are integral. Take
\(\theta=\arctan(T/\sqrt2)\); its ray misses every nonzero
element of \(\mathbf Z+iT\mathbf Z\). The two genuine period labels
\(1+iT\) and \(1-iT\) have opposite \(\eta\)-signs, and both
specialize to multiplication by \(t\). In, for example, the
ordinary gain band \(I_{0.8}/I_{1.2}\), both give the same
nonzero coefficient \(t\).

The example (4) is rank one and has an evident quantization.
It diagnoses label loss, not nonexistence. Formula (1) applies
equally to an interblock connector whenever the indicated
purely imaginary loop is available.

Consequently the exact sequence in
[the angular relative-complex note](mode_specific_angular_relative_complex.md)
is valid for one fixed genuine label, or for the direct sum of
distinct labelled copies. One cannot replace its labelled
strict-sign subobjects by their images in the ordinary matrix
sheaf and retain the proof that their intersection is zero.
For the two terms in (3), the labelled specialization kernel
contains
\[
 T^{\gamma_+}M-T^{\gamma_-}M .
 \tag{5}
\]
Over \(\mathbf F_2\) the minus sign is a plus sign, and the
kernel remains nonzero.

Keeping universal coefficients therefore means retaining
the labels through the cocycle and neutralization equations,
and specializing afterwards. It does not permit an angular
sign to be assigned to an arbitrary ordinary matrix term.
In particular, the augmentation along purely imaginary
periods must not be made invertible.

## 2. The local construction that does retain genuine labels

For one common central source germ, the existing comparison
construction is sufficient. Give the complete Milnor domains
their endpoint maps to \(Y\), and use the pullback of the
universal local system \(k[H_1(Y;\mathbf Z)]\).
The master-phase comparison has the explicit endpoint homotopy
of [the universal-label note](universal_action_labels_for_local_comparisons.md),
§2. It is defined on the whole chosen comparison domain.
Finite relative cellular cochains record transport along those
actual endpoint paths.

The quadratic comparison is likewise defined before discarding
labels. Its characteristic-two trace sequence is valid with
the pulled-back coefficient system, and iterated quadratic
comparisons have the stated cubical coherence. Actual coordinate
changes and restriction maps compose at the cochain level.
Choosing a common small model for finitely many such germs
and comparing through it gives coherent maps for that diagram.

Thus a comparison or a neutralization already realized by those
domains acquires an action-labelled refinement. The construction
does not assign labels retrospectively to an arbitrary
ordinary overlap matrix.

## 3. What central excision forgets

Let \(C_S\) be an ancestor's normalized value sheaf, and let
\(D_0\) be a small value disc around one of its central critical
values. Its actual recentering map is
\[
 C_S|_{D_0}\longrightarrow
 \operatorname{red}_{D_0}(C_S|_{D_0}),\qquad
 \operatorname{red}_{D_0}(G)
   =\operatorname{Cone}(p_0^{-1}Rp_{0*}G\longrightarrow G).
 \tag{6}
\]
It is not generally an isomorphism. Its fiber is the
value-constant complex \(p_0^{-1}Rp_{0*}(C_S|_{D_0})\).
These are the precise maps proved in
[central value excision](central_cluster_value_excision_and_uniform_comparisons.md),
§§2--4.

Excision identifies the reduced object in (6) with the sum
of the critical-point models. Quadratic stabilization then
compares those models, including their cap maps. Neither
operation recovers the extension attaching the reduced
object to the discarded regular background.

Applying real-cap sections to the fiber of (6) gives that
same constant background; it need not vanish. Passing to
the short active real-phase residue removes it, which
explains why the central residue comparison is canonical
and gives a uniform positive-gain estimate. It does not
upgrade (6) to a comparison of full ancestor value sheaves.

## 4. A concrete nonlift: Airy versus its two Morse models

Fix a nonzero parameter \(x\), and take
\[
 S_x(z)=xz-z^3/3,\qquad
 c_\pm=\pm 2x^{3/2}/3 .
 \tag{7}
\]
Let \(D\) contain both critical values. The cubic inverse
image of \(D\) is a connected contractible phase domain.
For its degree-three map \(\rho\), the normalized value
sheaf is the ordinary quotient
\[
 C_{\mathrm A}=\rho_*k/k_D .
 \tag{8}
\]
At a regular value its stalk is
\(V=k^3/k(1,1,1)\), and at either simple critical value it
has dimension one.

Choose the regular basis \([e_1],[e_2]\), so
\([e_3]=[e_1]+[e_2]\). Monodromies around the two critical
values are the transpositions \((12)\) and \((23)\), acting
by
\[
 P=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 Q=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
 \tag{9}
\]
These generate \(\operatorname{GL}_2(\mathbf F_2)\).

Now take the two separate normalized quadratic critical
models with those same critical values. Their sum is
\[
 C_{\mathrm{split}}=J_{c_+}\oplus J_{c_-},
 \qquad J_c=j_!k_{D\setminus\{c\}} .
 \tag{10}
\]
It has the same regular and critical stalk dimensions as
(8), and its regular value-plane monodromy is trivial.
Consequently
\[
 C_{\mathrm A}\not\simeq C_{\mathrm{split}}
 \quad\text{in the derived category of value sheaves on }D.
 \tag{11}
\]
Both are ordinary sheaves, so a derived isomorphism would
already identify their regular local systems.

The failure is visible even before combining the two
critical discs. On a small disc \(D_i\) about one critical
value \(c_i\), (8) fits in
\[
 0\longrightarrow k_{D_i}
   \longrightarrow C_{\mathrm A}|_{D_i}
   \longrightarrow J_{c_i}\longrightarrow0.
 \tag{12}
\]
The constant subobject is the invariant line of the
corresponding transvection in (9); it maps isomorphically
onto the stalk at \(c_i\). Sequence (12) is nonsplit:
a split extension would have trivial regular monodromy.
For (10), the corresponding sequence is the split
extension \(J_{c_i}\oplus k_{D_i}\).

After re-reduction, both objects become the SAME
\(J_{c_i}\), with its canonical characteristic-two
critical normalization. Thus the extension class in
\[
 \operatorname{Ext}^1(J_{c_i},k_{D_i})
 \tag{13}
\]
is precisely information forgotten by central reduction.
It is nonzero for (12) and zero for the split model.

These calculations persist in a small base neighborhood
where the two Airy critical points are unramified.
The quadratic models generate exactly the same two
spectral branches and critical primitives there.
Choose a regular angle separating their imaginary
values. Their ordinary real-cap models are then
identified by the actual cap restriction maps, despite
(11). Adding quadratic variables preserves each
normalized value sheaf by the proved stabilization
theorem, and therefore cannot repair (11).

This tests the proposed globalization mechanism directly:
even canonical comparisons of EVERY reduced critical
piece cannot be promoted to equivalences of these full
ancestor objects. Homotopy coherence cannot substitute
for an overlap equivalence that does not exist.

## 5. The remaining interface, stated constructively

One can retain the Airy ancestor's regular background and
use its actual Stokes attachments to reglue the split
models; the relative-pair construction gives this locally.
What is missing globally is a compatible selection and
transport of those attachments as the ancestor and its
center change, with the genuine endpoint paths retained.
The individual reduced germs do not make that selection.

A full homotopy coherent value-sheaf atlas with these
attachments and endpoint maps would supply the needed
labelled cochains. The proven quadratic and central
excision comparisons establish this only on common
central domains, or after the reduction (6).
Ordinary descent of the full value complexes cannot
be inferred from that reduced descent.

A weaker sufficient input at a particular central order
is already explicit:

1. A labelled coefficient complex \(\widetilde C_n\)
   with a specialization map to the ordinary \(C_n\),
   and a cocycle \(\widetilde c\) specializing to the
   actual defect, up to a specified coboundary.
2. Genuine side cochains \(\widetilde\beta_\pm\) in the
   labelled closed-side cap objects with
   \(\delta\widetilde\beta=\iota(\widetilde c)\).

The angular relative sequence then gives a labelled
packet class whose primitive produces
\(\delta\widetilde b=\widetilde c\); specialization gives
the actual matrix correction. No faithfulness of (3)
is needed once these equations hold BEFORE specialization.

What is not enough is a termwise arbitrary labelling
of an ordinary cocycle: its labelled coboundary may be
nonzero in the kernel (5). Nor is a compatible
normalization of the critical germs enough to supply
the side cochains at every later order. The explicit
extension (12) identifies the off-critical datum missing
from the proposed value-sheaf route.

A formal substitution sending t to the circle monomial
does preserve matrix identities, but by itself does not
restore genuine path transport. A purely imaginary loop
has universal transport \(T^\kappa\) and ordinary
transport 1; that substitution chooses 1 and cannot
recover the missing period degree. The specified
endpoint maps and their comparison homotopies are what
retain this information in the local construction.

This is a specific obstruction to that inference,
not an obstruction to the existence of a Floer-free
construction with additional global comparison data.
