# Gain bands and the packet coefficient quotient

September 2, 2026.

For a genuinely labelled pair of disjoint spectral blocks, ordinary
slices of the universal-gain packet sheaf agree with the images of
the fixed gain ideals. Quotienting two slices gives the packet
quotient of the acting central layer, including threshold stalks.
The proof uses actual coarse-bin projectors and requires no common
global lift of packet coefficients.

This also gives descent for sliding gain bands. It does not say
that the packet quotient detects an arbitrary obstruction class
in the acting coefficient sheaf. The last section states that
remaining interface.

## 1. Universal gain and fixed slices

Let \(F^b,F^a\) be periodic Milnor models for disjoint source
neighborhoods in the embedded spectral variety. Write
\[
 H=\operatorname{Hom}_k(V_b,V_a),\qquad k=\mathbf F_2.
\]
Fix a genuine action label \(\gamma\), with real exponent \(m\).
Here \(I_c\subset\underline H_U\) means the fixed homogeneous slice
\[
 I_c=\{M:t^mM(F^b_s)\subset F^a_{s+c}
                         \text{ for every }s\},
 \tag{1}
\]
as a sheaf of actual flat matrix germs on whole base neighborhoods,
not the inequality at just one point.

Let \(\mathscr I\subset\underline H_{U\times\mathbf R_d}\) impose
the same inequality with \(c=d\) on an open neighborhood in both
variables, as in [the varying-gain note](universal_gain_parameter_and_difference_caps.md).
Put \(i_c(x)=(x,c)\).

**Fixed-slice lemma.** For these disjoint spectral blocks,
\[
 i_c^{-1}\mathscr I=I_c
 \quad\text{as subsheaves of }\underline H_U.
 \tag{2}
\]

Given an \(I_c\)-germ, regard \(t^mM\) as an off-diagonal
endomorphism of \(G=F^b\oplus T_cF^a\). It preserves \(G\).
Its microlocal map is zero: the two summands have disjoint
nonzero cotangent supports because their spectral endpoints are
distinct and the cotangent embedding is injective. Real phase
translation does not change this distinction.

The positive-kernel argument applies to this local direct sum of
Milnor models. It gives some \(\delta>0\), on a whole smaller base
neighborhood, for which the off-diagonal map has gain \(\delta\)
relative to \(G\). In the original target this says
\[
 M\in I_{c+\delta}.
 \tag{3}
\]
It therefore represents a germ of \(\mathscr I\) at \((x,c)\).
Conversely a universal germ belongs to \(I_c\). Both maps are
inclusions in the same constant Hom space, proving (2).
The positive-kernel proof uses only the local minimal Milnor
properties and remains valid after the real translation \(T_c\).

More generally, the only fixed-slice exceptions are zero-margin
equal-endpoint identifications, as described in the varying-gain
note. Their action is constant and lies in the actual period
group. Generic angle excludes a nonzero positive aligned such
action. Thus these exceptions also disappear after projection to
a genuinely positive aligned packet. This uses the calibrated
period condition, not an arbitrary assigned complex constant.

## 2. Images commute with ordinary slicing

Use the actual packet quotient
\[
 0\longrightarrow K\longrightarrow\underline H
       \xrightarrow{q}A\longrightarrow0
 \tag{4}
\]
from [the packet coefficient note](intercluster_boundary_coefficient_sheaf.md).
It includes full packet and refinement relations, not just values
on resolved smooth faces. Put
\[
 J_c=\operatorname{im}(I_c\longrightarrow A),\qquad
 \mathscr B=
 \operatorname{im}(\mathscr I\longrightarrow\operatorname{pr}_U^{-1}A).
 \tag{5}
\]
Ordinary inverse image of sheaves of \(k\)-vector spaces is exact,
so it commutes with these images. Equation (2) gives
\[
 \boxed{\quad i_c^{-1}\mathscr B=J_c.\quad}
 \tag{6}
\]
For \(a<b\), monotonicity gives \(J_b\subset J_a\), and hence
\[
 \frac{i_a^{-1}\mathscr B}{i_b^{-1}\mathscr B}
       \simeq\frac{J_a}{J_b}.
 \tag{7}
\]
These are ordinary restrictions and ordinary quotient sheaves.
Extraordinary inverse image or sections of a closed cap would
be different operations.

## 3. The order of the kernel and quotient

There is always a canonical sheaf isomorphism
\[
 \frac{J_a}{J_b}
 \simeq\frac{I_a}{I_b+(I_a\cap K)}.
 \tag{8}
\]
Indeed a germ \(M\in I_a\) maps to \(J_b\) precisely when a LOCAL
germ \(N\in I_b\) has \(q(M)=q(N)\). Equivalently,
\(M-N\in I_a\cap K\). This proves (8) stalkwise, without assuming
a global choice of \(N\).

For \(N_{\rm cut}>b\), the cutoff term is redundant:
\[
 C=\frac{I_a+I_{N_{\rm cut}}}{I_b+I_{N_{\rm cut}}}=I_a/I_b.
 \tag{9}
\]
Its packet-quotient kernel is
\[
 K_C=\frac{I_b+(I_a\cap K)}{I_b}.
 \tag{10}
\]
For the ACTUAL bin construction this agrees with the kernel
defined by the full packet projection diagram on \(C\).

To see this, fix a packet point \(x\). Its coarse regular bins
give a constant idempotent \(D_x\) on a whole star, with
\[
 K_x=\ker D_x,\qquad D_yD_x=D_y
                       \text{ for every nearby packet }y.
 \tag{11}
\]
Every term of \(D_x\) is \(E_a(-)E_b\), where the \(E\)'s are
actual endomorphisms of the original filtered Milnor models.
Consequently
\[
 D_x(I_c)\subset I_c
 \tag{12}
\]
for every \(c\), and likewise for \(\mathscr I\).
Also \(qD_x=q\) on the entire star, by (11).

For \([M]\in C_x\), the full packet projection vanishes exactly
when \(D_xM\in I_{b,x}\). In that case the explicit LOCAL
higher-gain representative \(N=D_xM\) has the same packet data,
and \(M-N\in I_{a,x}\cap K_x\). The converse follows from (12).
This proves (10), including the ordinary stalk at ramification
or a gain threshold.

The full packet stratum must be retained. Testing only
generizations to resolved smooth faces can discard additional
classes supported at lower-dimensional or threshold strata.
For \(a=n\epsilon,\ b=(n+1)\epsilon<N_{\rm cut}\), we obtain
\[
 \boxed{\quad
 \frac{i_a^{-1}\mathscr B}{i_b^{-1}\mathscr B}
       \simeq C_n/K_n,
 \quad}
 \tag{13}
\]
with the actual full packet-diagram kernel \(K_n\) in
[the central-layer descent note](central_layer_packet_descent.md).

Surjectivity in (8) and (13) is sheaf-theoretic. A section on a
large open set can still have an obstruction to a single global
\(I_a\)-representative. None of these proofs chooses such a lift.

## 4. Endpoint conventions on a graph

For an unramified ordered pair put
\[
 Z=\gamma+S_a-S_b,\quad w=\operatorname{Re}Z,\quad
 \eta=\operatorname{Im}(e^{-i\theta}Z).
\]
At distinct endpoints \(dZ\ne0\). The real differentials \(dw\)
and \(d\eta\) are independent because \(\cos\theta>0\).
Thus \(w\) varies through both sides of a threshold even on
the alignment hypersurface \(\eta=0\).

The graph formulas are
\[
 I_c=k_{\{w>c\}},\qquad
 \mathscr B=k_{\{\eta=0,\ d<w\}},\qquad
 J_a/J_b=k_{\{\eta=0,\ a<w\le b\}}.
 \tag{14}
\]
Extension by zero has the indicated open and closed endpoints.
Lower equality is absent; upper equality is retained.
Although the lattice inequality at one point permits gain \(c\),
a nonzero constant matrix at \(w=c\) cannot satisfy it on a whole
spatial neighborhood. Hence the strict support in (14).

At ramification use (2) and (11)--(12), rather than differentiate
a nonexistent smooth sheet. They give the same comparison for
the ordinary packet stalks.

## 5. Sliding bands and descent

Let \(\tau_\epsilon(x,d)=(x,d+\epsilon)\).
Monotonicity gives \(\tau_\epsilon^{-1}\mathscr B\subset\mathscr B\).
Define
\[
 \mathscr Q_\epsilon=
       \mathscr B/\tau_\epsilon^{-1}\mathscr B,\qquad
 \mathscr C_\epsilon=
       \mathscr I/\tau_\epsilon^{-1}\mathscr I.
 \tag{15}
\]
The slice of \(\mathscr Q_\epsilon\) at \(d=a\) is (13).
Equations (8)--(12) apply also on \(U\times\mathbf R_d\);
thus \(\mathscr Q_\epsilon\) is the full packet quotient
of \(\mathscr C_\epsilon\).

For descent assemble the corresponding labelled blocks in the
ambient acting matrix system. Actual lattice comparisons preserve
its universal gain sheaf, since they preserve every real
translation. If \(u=1+R\), \(R\in I_\epsilon\), then
\[
 \operatorname{Ad}_u(M)-M=[R,M]u^{-1}
          \in\tau_\epsilon^{-1}\mathscr I.
 \tag{16}
\]
This holds on the whole neighborhood in \((x,d)\), not only at
a fixed gain. Hence \(u\) acts trivially on the universal acting
band. No label is assigned to the arbitrary matrix \(R\).

Use the uniform estimate in
[the central-layer note](central_layer_packet_descent.md):
\(g_{ij}h_{ij,C}^{-1}-1\in I_\epsilon\).
The preferred \(h\)'s preserve the packet diagram, and (16)
identifies their action with the given \(g\)'s on the band.
The coarse-bin argument proves compatibility at all packet
and threshold stalks. Triple defects in \(1+I_\epsilon\)
also act trivially.

Consequently (15), for the finite supplied label family and
its refinements, admits strict descent. It is an ordinary
sheaf on the real base times the REAL gain parameter, supported
on the alignment diagram. This is not descent of the full
unquotiented normalized value complex on \(X\times\mathbb C\).
On the range \(d+\epsilon<N_{\rm cut}\), no additional
finite-cutoff term is needed.

Once a local microsupport bound for the ACTUAL image sheaf
\(\mathscr B\) is proved, its band satisfies
\[
 SS(\mathscr Q_\epsilon)\subset
 SS(\mathscr B)\cup SS(\tau_\epsilon^{-1}\mathscr B)
 \tag{17}
\]
by the short exact sequence defining (15). This does not infer
the microsupport of \(\mathscr B\) merely from its two defining
maps.

## 6. The actual obstruction remains in the acting sheaf

Let \(c\in H^2(X,C_n)\) be the obstruction of the actual lifted
transition maps. There is an exact sequence
\[
 0\longrightarrow K_n\longrightarrow C_n
      \xrightarrow{q_n}A_n\longrightarrow0.
 \tag{18}
\]
Even if \(H^2(X,A_n)=0\), the class \(c\) can remain in the image
of \(H^2(X,K_n)\). After solving \(q_n(c)=\delta a\), choose local
lifts of \(a\) after cover refinement. The residual cocycle
\(c-\delta\widetilde a\) takes values in \(K_n\); its class has
not been killed by the projected solution.

This distinction occurs for actual holomorphic graph models.
Take \(\theta=\pi/6\), two graphs with primitive difference
\[
 Z=e^{i\pi/6}(1/\sqrt3+z_1),
\]
and let \(U\subset\mathbf C^2\) be a product of a sufficiently
small annulus centered at \(z_1=i/4\) and an annulus in \(z_2\).
The cotangent difference is the nonzero covector
\(e^{i\pi/6}dz_1\). All Liouville periods vanish, so the labels
are the extra circle integers. On this region
\[
 \operatorname{Re}Z\ \text{is close to }3/8,\qquad
 \operatorname{Im}(e^{-i\pi/6}(Z+m))
          \ \text{is close to }1/4-m/2.
\]
Make the annulus thin enough that the second expression never
vanishes for any \(m\in\mathbf Z\). In the acting layer
\(a=0.3,\ b=0.4,\ N_{\rm cut}=1\), the forward off-diagonal
summand is \(k_U\), and no other matrix summand has gain in this
band. There are no positive aligned packets. Thus
\[
 C_n=K_n=k_U,\qquad A_n=0,\qquad H^2(U,C_n)=k.
 \tag{19}
\]
The last equality is the cohomology of the product of two annuli.
This diagnoses loss of coefficient cohomology; it does not
assert that this example's actual quantization gerbe is nonzero.

There are two precise possible interfaces to the actual class:

1. Prove \(H^2(X,K_n)\to H^2(X,C_n)\) is zero, or a stronger
   suitable kernel acyclicity statement.
2. Supply a chain map from the aligned carrier coefficient
   complex to an actual cochain model of \(C_n\), together with
   a specified aligned cycle realizing \(c\) up to coboundary.
   A compatible contraction of this cycle then produces a
   \(C_n\)-valued correction without kernel acyclicity.

[The finite-order repair lemma, §2](finite_order_central_wall_repair.md)
explicitly assumes the second input: its labelled chain must
faithfully record all actual meridian defects, including seams,
endpoints, and spatial boundary data. Its §§3--4 then prove
the actual equation \(\delta b=c\) from the realized collar maps.
[Aligned specialization](aligned_specialization_and_bianchi.md)
proves the labelled cycle relation once those source terms are
already aligned. Neither result manufactures that faithful
aligned representative of an arbitrary approximate atlas simply
by projecting its Čech cocycle to \(A_n\).

Thus (13) and sliding-band descent settle the threshold and
quotient-order comparison. Identifying the actual obstruction
with the contracted carrier complex, or controlling the residual
kernel in (18), is a separate required step.
