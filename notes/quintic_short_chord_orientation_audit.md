# The shortest quintic chord: the sign of the holomorphic involution

Date: 2026-09-05.

This is an orientation calculation, conditional on the indicated CE
model and its comparison with a regular disk count. It does not prove
existence, regularity, compactness, or nonvanishing of that count. The
geometric notation and the involution are those of
[quintic_short_disk_symmetry_and_coefficients.md](quintic_short_disk_symmetry_and_coefficients.md).

## 1. Statement and conventions

Let \(\Lambda_5\) be the link of the quintic monomial cone. Fix one
of its shortest chord circles \(C_\varepsilon\), its degree-one
Morse generator \(c\), and the capping path along this circle used
in the preceding note. Give the Legendrian its orientation, its unique
spin structure, and the grading induced by the complex Lagrangian.
Use the EES coherent orientation convention, with trivial action on
the two auxiliary stabilization directions. Use the usual positive
orientation on radial translation and the Morse orientation at the
minimum.

The holomorphic involution \(H=H_\varepsilon\) fixes the chord
and its capping circle pointwise. On the contact tangent model it is
\(+1\) on the common real line and \(-1\) on the transverse
real two-plane. Both transverse endpoint angles are \(\pi/2\).

**Orientation conclusion.** In this model, \(H\) acts by \(+1\)
on the positive chord's orientation line. Consequently, whenever an
\(H\)-compatible regular count of the stipulated one-ended disks
computes its CE differential, \(H\) pairs the positive- and
negative-moment disks with the **same** integral sign.

The fixed-point spin representation alone does not prove this
conclusion. The punctured capping operator and the comparison of its
two endpoint spin maps are both checked below.

## 2. The actual punctured capping operator

For an \(H\)-equivariant real Fredholm operator \(D\), split
its domain and target into the \(\pm1\) eigenspaces. Since
\(H=-1\) on the negative eigensummand,
\[
 \operatorname{sign}(H\mid\det D)
 =(-1)^{\dim\ker D^-+\dim\operatorname{coker}D^-}
 =(-1)^{\operatorname{ind}_{\mathbf R}D^-}.
 \tag{1}
\]
Thus an ambient complex determinant equal to one would not by itself
settle the sign: the boundary-value Fredholm problem is real.

[EES, Sections 3.3.3--3.3.6](https://etnyre.math.gatech.edu/preprints/papers/orient.pdf)
give explicit stabilized positive capping operators. The exceptional
coordinates in the positive-even or positive-odd formula are auxiliary
stabilizing coordinates. Each of the original transverse normal
coordinates has boundary condition
\[
 s\longmapsto
 e^{-i(2\pi-\phi)s/(2\pi)}\mathbf R,
 \qquad 0\leq s\leq2\pi,
\]
on a disk punctured at \(1\), with the indicated transverse angle
\(0<\phi<\pi\). The scalar operator has no kernel and a real
one-dimensional cokernel. For the two equal normal angles, the normal
cap therefore has kernel zero and real cokernel dimension two. Its
index is \(-2\), and (1) gives sign \(+1\). This uses the
punctured operator directly; no unspecified shift from a closed-disk
index is involved.

The same conclusion can be seen from symmetry of this particular
operator. Real \(SO(2)\) rotations mixing its two equal-angle normal
coordinates preserve the boundary condition and connect the identity
to \(-I_2\). Their determinant action is continuous and starts at
\(+1\).

## 3. The global grading loop does not change this parity

The normal grading contribution must not be discarded when a global
capping path is represented by a local endpoint model. Here it can
be checked explicitly. More generally, for odd \(n\geq5\), put
\(\theta=\pi/(n-1)\) and
\(\alpha=-\varepsilon(\pi+\theta)\). The normal complex
two-plane has torus weights \(\varepsilon n\) and
\(-\varepsilon(n-2)\). Along
\(U_s=g_{-s\alpha}e^{s\theta J}\), its complex determinant is
\[
 \det(U_s\mid N_{\mathbf C})
 =\exp\bigl(2is(\theta-\varepsilon\alpha)\bigr)
 =\exp\bigl(2is(\pi+2\theta)\bigr).
\]
The normal Maslov contribution before closing is therefore
\(2+4\theta/\pi\). The two positive closing angles are
\(\pi-2\theta\), contributing \(2-4\theta/\pi\). The
resulting normal loop has Maslov index
\[
 \mu_N=4.
 \tag{2}
\]
All these paths preserve the \(H\)-eigenspace splitting, because
the torus, Reeb flow, and closing rotations commute with \(H\).

Inserting or removing this loop in a punctured normal cap changes
its Fredholm index by four, hence does not change (1). This follows
directly from the boundary-point gluing index formula in EES,
Section 3.2.2, equation (3.6): the closed normal disk has index
\(2+\mu_N\), and gluing subtracts the normal real rank two.
This is an index-*difference* calculation, not an identification of a
closed-disk index with a punctured one. The absolute index depends on
which positive or negative capping convention is used.

More generally, any remaining change between oriented normal paths
with the same oriented endpoints is an oriented Lagrangian loop and
has even Maslov index. Its contribution to (1) is also trivial.
Thus the local split computation survives the actual global grading
and capping path.

## 4. Endpoint spin compatibility

At a point of the fixed circle, the derivative on the oriented
Legendrian tangent space has matrix
\(\operatorname{diag}(1,-1,-1)\). If \(e_2,e_3\) are the
oriented normal frame vectors, its two spin lifts are
\(\pm e_2e_3\), with
\[
 (e_2e_3)^2=-1.
\]
Thus the invariant spin structure does not carry an order-two lift
of this involution. The obstruction is the nontrivial spin profile
of the order-two group; see
[Cho--Hong, Section 1.1 and Proposition 5.6](https://arxiv.org/pdf/1307.4573).

Nevertheless, an individual lift of \(H\) exists because the spin
structure is invariant. Its square being \(-1\) does not prevent
comparison of the two endpoint spin maps. Choose an oriented adapted
frame along the **fixed capping interval**, with first vector tangent
to the circle and the other two spanning its oriented normal plane.
Lift this frame to the spin bundle along that interval. Relative to
it, any chosen lift of \(H\) equals \(+e_2e_3\) everywhere or
\(-e_2e_3\) everywhere: the sign is discrete and the interval is
connected. In particular it is the same at both endpoints.

The split cap from Section 2 supplies a compatible reference. Its
normal \(SO(2)\) rotation from \(I_2\) to \(-I_2\) lifts to
\(e_2e_3\) at both endpoints. The comparison of the normal endpoint
frames is orientation preserving. Indeed the endpoint planes differ
by the same rotation in both normal complex lines; changing the
\(+i\) versus \(-i\) convention multiplies both normal frame
vectors by \(-1\), which still has real determinant \(+1\).
It therefore cannot change \(e_2e_3\) to \(-e_2e_3\) at just
one endpoint.

The actual and reference endpoint lifts consequently differ, at most,
by simultaneous central minus signs. Such a simultaneous change acts
trivially on the chord orientation line: each endpoint contributes
one sign. This endpoint rule is explicit in Cho--Hong, Remark 6.2
and Lemma 6.5. Their cocycle formula likewise shows that the two
identical spin-profile obstructions cancel on a self-chord. No
order-two spin lift has been assumed.

This verifies that the determinant action computed in Section 2 is
the one required by the stipulated brane and capping data. Changing
the orientation chosen for the chord generator itself does not alter
the scalar by which \(H\) acts on its line.

## 5. Conditional consequence for the disk coefficient

EES orient the disk operator by gluing its capping operators to a
closed boundary-value problem; see Section 3.3.5, equation (3.17),
and Section 3.4. This construction is natural under the spin-compatible
holomorphic map just considered. Postcomposition by \(H\) acts
trivially on the domain automorphism factors and preserves positive
radial translation. It also fixes the chord circle and hence the
Morse orientation factor. The sign comparison is therefore exactly
the chord-line sign \(+1\) found above.

If the regular count and its Morse--Bott comparison exist with these
conventions, write \(\partial c=P(r)\) in degree-zero based-loop
homology. Since \(H(r)=r^{-1}\) and \(H(c)=c\), naturality gives
\[
 P(r^{-1})=P(r).
\]
For the two labels established in the preceding note this says
\[
 P(r)=N(r^2+r^3),\qquad N\in\mathbf Z.
 \tag{3}
\]
The overall sign of \(N\) depends on the orientation chosen for
\(c\), but equality of the two coefficients does not. This audit
does **not** show \(N\ne0\). It also does not replace the required
analytic comparison with a CE model in the contact sphere, a coherent
regularization, or the arithmetic microsheaf comparison.
