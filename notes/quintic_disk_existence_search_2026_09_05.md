# Bounded search for a shortest quintic disk

Date: 2026-09-05.

This pass did not establish existence or nonexistence of a disk on the
remaining nonzero moment level. In particular it did not prove that
the conditional coefficient \(N(r^2+r^3)\) has \(N\ne0\).

## 1. An exploratory holomorphic ansatz

The script `tmp/quintic_disk_collocation.py` enforces the holomorphic
moment equation identically on the unit disk. With \(w\) the disk
coordinate and its boundary puncture at one, it uses

\[
 F(w)=e^{i\pi/8}(1-w)^{-1/4},\qquad
 Z=F e^{\sqrt{1-w}P(w)},\qquad
 C=-i\sqrt{5/3}\,F e^{\sqrt{1-w}R(w)},
\]
\[
 \zeta=\frac18+ib+(1-w)S(w)
             +\ell(1-w)\log(1-w),\qquad
 W=\zeta/Z,\qquad B=(1-5\zeta)/(3C).
\]

The phase of \(F\) is important: it gives active endpoint phases
zero and \(\pi/4\), which belong to the chosen shortest-chord
circle. The square-root terms permit the first slow asymptotic mode;
the logarithm permits the resonance forced by the boundary tail.
The functions \(P,R,S\) are finite polynomials in the experiment.

On a boundary grid the script reconstructs the original coordinates
\(a,b,c,d\), and minimizes the two complex residuals

\[
 c/a-(b/a)^4,\qquad d/a-(b/a)^5.
\]

These residuals vanish exactly on the chart \(a\ne0\) of the
quintic cone. The exact moment equation makes one real boundary
constraint redundant; the solver simply treats the two complex
residuals by least squares. Evaluation on a denser, distinct boundary
grid is included. This is a finite collocation experiment with no
validated numerics or compactness statement.

Polynomial orders four and twelve, with symmetric initial data,
stalled at independent-grid maximum residuals approximately 0.58 and
0.34. Several randomized starts were worse. No near-solution was
obtained. These outcomes have no nonexistence implication: a finite
ansatz, an insufficient asymptotic expansion, and a failed nonlinear
iteration can all miss a genuine disk. The current script is retained
only as an exploratory starting point.

## 2. What the available geometric references do provide

[Konstantinov's thesis, Theorem 4.1.22](https://mpkonst.com/uploads/momchil_thesis.pdf)
constructs a minimal immersed Lagrangian from a holomorphic Legendrian
curve by the opposite-equator construction. Section 4.1.6 treats the
twisted cubic and an explicit degeneration. This supplies a geometric
framework for the degree-five curve, but does not by itself count its
one-corner shortest disks.

The evident hemispheres in a twistor fiber bounded by its equator
have area one half when a projective line has area one. They therefore
cannot supply the quintic disks of area one eighth considered here.
This differs from the separate latitude-cap calculation in the Reeb
note, whose two areas are three eighths and five eighths.

[Evans--Lekili, Lemma 3.5.2 and Corollary 3.5.3](https://homepages.math.uic.edu/~lekili/chiang.pdf)
obtain axiality using a homogeneous Lagrangian orbit and additional
complexified-orbit hypotheses. The circle action on the monomial
quintic is not transitive on its three-dimensional Lagrangian
projection. Those results consequently do not give a shortest-disk
classification here.

The rigorous reductions remain the quadratic moment constraint,
zero-level exclusion, strip bound, nonvanishing of the holomorphic
coordinates, fixed loop labels, and conditional orientation comparison
in the accompanying notes. The remaining existence and signed-count
problem is a nonlinear holomorphic boundary problem on \(Q=1\).
