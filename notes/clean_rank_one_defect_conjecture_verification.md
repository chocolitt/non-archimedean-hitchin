# Checking the line-compatible local defect conjecture

6 September 2026.

The general numerical conjecture remains unproved and unrefuted in this
work. The coherent extension part can be proved once an actual complex
regular microlocal object is given. There is also a new uniform exclusion
for the four-monomial cones of every degree at least five, extending the
quintic calculation. This note separates these conclusions.

## 1. The statement being tested

Fix an isolated reduced integral Lagrangian surface germ
\[
 i:(Y,y)\hookrightarrow T^*X
\]
finite over a smooth complex surface germ. Put \(U=Y\setminus\{y\}\)
and let \(j:U\hookrightarrow Y\) be the inclusion. A clean object means
an object with support exactly the specified Lagrangian germ, including
the singular point, and with microlocal rank one in a single degree on
\(U\).

For the coherent arguments below, the input is an actual complex-contact
microlocal object, equivalently its regular holonomic microdifferential
realization after a shift. A real microsheaf with complex coefficients
needs the appropriate complex enhancement before this argument applies.
The issue is separate from changing the coefficient field of an
arithmetic microsheaf.

Let \(L\) be the holomorphic spectral line on \(U\) supplied by the
smooth comparison, with the relative half-form normalization included.
The conjecture is
\[
 M=j_*L\text{ is coherent and Cohen--Macaulay},
 \qquad d_y(M;i)=0.
 \tag{1}
\]
The defect here is the resolution correction of
[the numerical note](finite_order_spectral_local_defects.tex), extended
to an isolated nonnormal image with a specified CM module as in
[the cone calculation](monomial_cone_local_defects.md#5-the-local-correction).
In particular it depends on the embedding as well as the module.

## 2. The coherent part follows from the canonical symbol

The canonical regular lattice supplies a coherent torsion-free rank-one
symbol \(G\) over \(Y\), with \(G|_U=L\). It is not known here in
general that \(G\) is Cohen--Macaulay. The precise canonical-lattice
statements are reviewed in
[the lattice audit](regular_holonomic_cm_lattice_audit.md).

Let \(\nu:\widetilde Y\to Y\) be the finite normalization. Set
\[
 \widetilde M=(\nu^*G/\mathrm{torsion})^{\vee\vee},
 \qquad M=\nu_*\widetilde M,
 \tag{2}
\]
where the double dual is over the normal surface \(\widetilde Y\).
It is coherent and CM. Finite pushforward preserves the depth-two
condition, so \(M\) is CM on \(Y\), and restriction identifies it
with \(L\) on \(U\). Torsion-freeness gives an exact sequence
\[
 0\longrightarrow G\longrightarrow M\longrightarrow T_y
 \longrightarrow0,
 \tag{3}
\]
with \(T_y\) of finite length. Depth-two Hartogs extension identifies
\(M=j_*L\), and proves uniqueness among CM extensions of this line.
Thus the coherent assertion in (1) is established under the stated
complex realization hypothesis.

This does not claim coherence of the pushforward of an arbitrary
analytic line on a punctured surface; the coherent symbol \(G\) is
used in (2). Nor does (2) construct a quantization lattice with symbol
\(M\).

## 3. What the index comparison still has to prove

Extend the notation for the coherent Riemann--Roch correction to the
torsion-free module \(G\) by additivity with finite-length quotients.
Equation (3) gives
\[
 d_y^{\mathrm{RR}}(G;i)
   =d_y(M;i)+\operatorname{length}(T_y).
 \tag{4}
\]
Consequently even a hypothetical relative index vanishing for the
canonical symbol \(G\) would first give
\(d_y(M;i)=-\operatorname{length}(T_y)\). To obtain (1) by that route,
one would additionally need CM of \(G\), suitable nonnegativity of
the hull defect, or a comparison that directly computes the hull
correction. None of these is inferred merely from (3).

The standard supported index classes lose the relevant point data.
For a sufficiently small ambient open ball \(V\) of real dimension
eight, duality gives
\[
 H^8_{\{y\}}(V;\mathbb C)=\mathbb C,
 \qquad H^8_Y(V;\mathbb C)
       =H^{\mathrm{BM}}_0(Y;\mathbb C)=0.
 \tag{5}
\]
Here \(Y\) denotes a connected noncompact representative closed in
\(V\). Thus enlarging supports from the vertex to \(Y\) kills the
point class. The Bressler--Nest--Tsygan comparison and the
Kashiwara--Schapira Euler-cycle theorem do not, as stated, supply the
relative normalization that would recover it. The primary-source
check and this support calculation are recorded in
[the local index audit](local_microlocal_index_and_cm_hull_audit.md).

There is a second concrete warning: the bad cubic line \(M_2|_U\)
has an all-orders smooth half-form quantization on the punctured
germ, but its CM extension has \(d_y=1/3\). Thus extending only the
classical line cannot substitute for extending the full quantization.
See [the punctured quantization audit](local_quantization_relative_rr_audit.md).
This is a counterexample to that shortcut, not to (1).

## 4. A uniform test beyond the quintic

For every \(n\ge3\), consider
\[
 Y_n=(u^n,u^{n-1}v,uv^{n-1},v^n)\subset\mathbb C^4_{a,b,c,d},
 \qquad
 \Omega=da\wedge dd-\frac{n}{n-2}\,db\wedge dc.
\]
These are integral Lagrangian cones with isolated singularity and
normalization \(\mathbb C^2/\mu_n\), for the scalar action. Their
rank-one CM modules are the normalization character modules \(M_j\),
\(0\le j<n\), and
\[
 d_0(M_j;i)=
 \frac{(j-(n-2)/2)^2}{2n}+\frac{n-4}{24}.
 \tag{6}
\]
In particular every such correction is positive for \(n\ge5\).

**Theorem.** For every \(n\ge5\), the whole reduced germ \(Y_n\)
admits no clean complex-contact microlocal extension of rank one.

The proof and categorical scope are in
[the uniform cone exclusion](monomial_cones_clean_complex_exclusion.md).
Its new ingredient is to use determinants when \(n\) is even.
Briefly, the symplectic torus has weights
\((n,n-2,-n+2,-n)\). Put \(g=\gcd(n,2)\), \(Z=ad\), and let
\(h\) be the quantization parameter. Each occurring weight space of
the completed lattice is free of rank \(g\) over
\(\mathbb C[[Z,h]]\), even when its symbol is not CM. If \(A_k\)
represents multiplication by \(a\), the Weyl relations give
\[
 \det A_k=\text{unit}\cdot Z^{\epsilon_k},
 \qquad 0\le\epsilon_k\le g,
 \qquad
 \epsilon_{k+n-2}=\epsilon_k
 \tag{7}
\]
except at at most one occurring weight. The classical normalization
module forces \(\epsilon_k=0\) for \(k\gg0\) and
\(\epsilon_k=g\) for \(k\ll0\). There are
\((n-2)/g\ge2\) independent chains of occurring weights in (7),
so at least one has no exceptional edge and cannot have these two
tails. This is the contradiction.

For even \(n\), the full torus has an ambient \(\mu_2\) kernel.
Retaining it allows the microlocal line to have nontrivial kernel
action, and the occurring weights form one parity class. No assertion
that this action descends to the effective quotient torus is used.

The theorem verifies that this entire family of positive corrections
is incompatible with the clean-extension hypothesis. It does not
produce a general implication from cleanliness to a numerical index.

## 5. A separate local model

The isolated open Whitney umbrella
\[
 (u,t)\longmapsto(t^2,u,ut,2t^3/3)
\]
has smooth normalization and a unique CM extension of its smooth
finite-order line. Its correction is \(1/24\). After a linear
symplectic change of polarization it is the conormal of the cusp
\((t^2,2t^3/3)\). A generic linear function has two nearby fibers,
whose monodromy exchanges their rank-one spaces. Clean extension
would force vanishing cycles to be zero, hence this monodromy to be
the identity, a contradiction. Details, including the full
zero-covector scope, are in
[the umbrella test](open_whitney_umbrella_microlocal_defect_test.md).

Thus this positive-defect example also fails the clean-extension
hypothesis. No counterexample to (1) has been obtained.

The remaining general assertion is exactly
\[
 \text{clean complex singular object}\quad\Longrightarrow\quad
 d_y\!\left(\nu_*(\nu^*G/\mathrm{torsion})^{\vee\vee};i\right)=0.
\]
The existence and uniqueness of the module have been settled; the
displayed numerical implication has not.
