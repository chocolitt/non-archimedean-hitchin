# Combining exterior and branch contractions by a cellular cutoff

September 2, 2026.

There is a finite-support way to combine an unramified contraction
with a whole-block branch contraction. It does not require the two
homotopies to agree on a common transverse rectangle. It does require
them to act on the same actual relative source complex, including
its cutoff and side-reference data. The latter is a geometric input,
not a consequence of the algebra below.

## 1. A cochain identity with all cutoff terms retained

Let \((\mathcal D^\bullet,d)\) be a supplied finite relative
source complex, with a specified map to the ordinary gain-coefficient
complex. Its cochains retain their genuine labels, actual coefficient
maps, and spatial supports. Let \(c\in\mathcal D^2\) satisfy \(dc=0\).

Choose a cellular subdivision and let \(P\) retain the cells on
the exterior side of a small tubular cutoff about the smooth branch
divisor. This is a linear projection on this cellular model; it is
not multiplication by a real-valued partition of unity. Include
all cells incident to the cutoff. In particular, in general
\(dP\ne Pd\).

Suppose the unramified homotopy \(H_E\) is defined on \(Pc\)
and \(dPc\), and obeys
\[
                     dH_E+H_Ed=1
\tag{1}
\]
there, relative to the actual terminal and prescribed incoming
faces. Set
\[
 b_E=H_EPc,\qquad
 c_B=c-db_E=(1-P)c+H_EdPc.
\tag{2}
\]
The second equality is (1). Thus \(dc_B=0\). The term
\(H_EdPc\) is the propagated artificial-boundary contribution.
It cannot be discarded merely because the original source was closed.

If a branch homotopy \(H_B\) is defined on \(c_B\), with
\(dH_B+H_Bd=1\) there, then
\[
                       b=H_EPc+H_Bc_B
\tag{3}
\]
satisfies \(db=c\). This is an identity in the same relative
complex, so its specified map to ordinary gain cochains gives an
actual correction of the original defect. No comparison between
\(H_E\) and \(H_B\) on their overlap is needed.

## 2. Finite propagation puts the new source inside a branch tube

On a compact allowed-mode region away from the finitely many bad
branch points, let \(\rho\) be squared normal distance to the
smooth branch divisor. The invariant-metric estimates of
[the switched-history note](finite_switched_history_compactness.md)
give, for a history of mass at most \(M\),
\[
 e^{-CM}\rho(x)\le \rho(x')\le e^{CM}\rho(x).
\tag{4}
\]
Actual primary switches do not move the spatial point. Thus (4)
also controls each finite history occurring in the unramified
homotopy, once its actual coefficient realization is supplied.

Fix an outer branch tube \(\{\rho<R\}\) on which the complete
whole-block models and the proposed branch homotopy are defined.
Choose a smaller cutoff annulus whose upper radius is less than
\(Re^{-CM}\), with a further margin for the cellular stars.
Then \((1-P)c\) is supported inside this tube. Since \(dc=0\),
the support of \(dPc\) lies in the cutoff stars. Equation (4)
puts every term of \(H_EdPc\) inside the outer tube too.
Consequently the closed source \(c_B\) of (2) is an input
supported in the branch region.

The initial exterior chain \(Pc\) has compact support at positive
distance from branch. The lower bound in (4) keeps its entire
homotopy unramified. Thus the same estimate both permits the
exterior construction and controls the location of its added
boundary term.

When \(H_B\) is constructed in a long central-action strip with
a fixed normal parameter, its normal support stays inside the
chosen branch tube. Prescribed annulus, transverse, and gain faces
must be included in its relative model; equation (3) does not
remove them.

## 3. What is still needed to apply the identity

The input \(\mathcal D^\bullet\) must be an actual relative
source model for the supplied wall presentation. The projection
\(P\), its boundary, and both homotopies must preserve the
specified side cochains and augment to the ordinary gain
coefficients. A collection of root labels with a formally written
differential is not enough.

In particular the branch input in (2) includes the full propagated
cutoff faces. A comparison only after taking cohomology on complete
forward rectangles does not identify those faces. The actual
cochain maps from the tube construction, angular Mayer--Vietoris
triangle, and local meridian comparisons must supply this common
source model. Once they do, (2)--(4) avoid an additional requirement
that two independently chosen flow boxes or homotopies agree
literally on the exterior/branch overlap.

This note is a patching lemma for those supplied geometric
contractions, not a construction of the remaining global source
model or of an ordinary completed lattice.
