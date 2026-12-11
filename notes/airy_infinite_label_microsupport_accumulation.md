# Airy ramification and accumulation of infinitely many action labels

September 2, 2026.

Avoiding every individual period ray does not give a uniform
noncharacteristic estimate for a sheaf containing all period labels.
An Airy branch gives an explicit example: distinct labels with the
same positive integral real part produce a pure gain covector in
the singular support of their infinite direct sum.

This concerns the proposed infinite-label construction. It is not
a counterexample to the existence of a quantization or to KPS.

## 1. The arithmetic uses only a finitely generated group

Suppose the allowed action group contains
\[
 \mathbf Z+i\Lambda,\qquad \Lambda\subset\mathbf R
 \ \hbox{dense},
\]
and choose \(\cos\theta>0\) with
\(\Gamma\cap e^{i\theta}\mathbf R=\{0\}\).
Fix \(m\in\mathbf Z_{>0}\). Choose distinct
\[
 \ell_j\uparrow m\tan\theta,\qquad
 \varepsilon_j=m\tan\theta-\ell_j>0,
 \qquad \gamma_j=m+i\ell_j.
\]
Then
\[
 \gamma_j\longrightarrow
 z_*=\frac{m e^{i\theta}}{\cos\theta},\qquad
 \eta(\gamma_j)=-\cos\theta\,\varepsilon_j\ne0,
 \quad \eta(z)=\operatorname{Im}(e^{-i\theta}z).          \tag{1}
\]
Thus no \(\gamma_j\) lies on the chosen line, although they approach
a point on its positive ray. Every label has real part exactly \(m\).

For an explicit finitely generated example take
\[
 \Gamma=\mathbf Z+i(\mathbf Z+\sqrt2\,\mathbf Z),
 \qquad \theta=\pi/3.
 \tag{2}
\]
The imaginary subgroup is dense. The equality
\(a+b\sqrt2=m\sqrt3\) with integers \(a,b,m\) forces all three
integers to vanish, so this angle misses every nonzero element
of \(\Gamma\). For example the record values of
\[
 \max_{|b|\le N}
   \bigl(\lfloor m\sqrt3-b\sqrt2\rfloor+b\sqrt2\bigr)
\]
give an explicit increasing sequence \(\ell_j\to m\sqrt3\).
This phenomenon requires neither infinitely many period
generators nor nonintegral real periods.

## 2. Actual Airy sheaves for the individual labels

Use the holomorphic generating family
\[
 S(x,w)=xw-w^3/3.
\]
Its critical points are \(w=\pm u\) over \(x=u^2\), with values
\(\pm 2u^3/3\). The ordered difference and its ambient cotangent
difference are
\[
 Z_0(u)=\frac43u^3,\qquad dZ_0=2u\,dx.                  \tag{3}
\]
The second formula is a formula on an unramified chart for
the difference of the two spectral covectors. The local spectral
curve is smooth even at \(u=0\). Taking a product with a passive
complex coordinate gives the same example over a complex surface.

There is an entirely actual complex-value model here. The cubic
map
\[
 (x,w)\longmapsto (x,S(x,w))
\]
is finite and proper. Over \(k=\mathbf F_2\), its normalized value
sheaf is
\[
 C_S=\operatorname{coker}
       \bigl(k_{U\times\mathbf C}\longrightarrow S_*k\bigr).
 \tag{4}
\]
It has regular rank two, zero total value-plane cohomology, and
the usual Airy critical-value stalks. Thus one can use the
actual normalized dual/convolution to form
\[
 C_\gamma=
 T_\gamma\bigl((\operatorname{rev}^{-1}\delta C_S)
                         *_{\mathbf C}C_S\bigr)[1].
\]
Define its packet by the safe closed-cap transform
\[
 \mathscr B_\gamma
 =\mathsf L\!\left(P_{\mathbf R}(i_\theta^{-1}C_\gamma)\right),
 \qquad
 i_\theta(x,a)=\left(x,\frac{a e^{i\theta}}{\cos\theta}\right),
 \quad \mathsf L(F)=F*_{\mathbf R}k_{[0,\infty)}.
 \tag{5}
\]
These are the actual functors of
[the local packet note](aligned_gain_packet_microsupport.md).

For each fixed \(\gamma_j\), all difference values near \(x=0\)
are
\[
 \gamma_j,\qquad \gamma_j+Z_0,\qquad \gamma_j-Z_0.
\]
Since \(\eta(\gamma_j)\ne0\), they avoid the chosen value line
on some neighborhood of \(x=0\), depending on \(j\).
Consequently
\[
 \mathscr B_{\gamma_j}=0
 \quad\hbox{on a neighborhood of }\{x=0\}\times\mathbf R_a.
 \tag{6}
\]
In particular each individual label has no singular covector
at the eventual branch limit.

Now set
\[
 u_j=\left(\frac{3\varepsilon_j}{4}\right)^{1/3}e^{i\pi/6},
 \qquad x_j=u_j^2.
\]
Then
\[
 Z_0(u_j)=i\varepsilon_j,\qquad
 Z_0(u_j)+\gamma_j=z_*,
 \qquad x_j\longrightarrow0.                            \tag{7}
\]
At \(x_j\) exactly one ordered off-diagonal pair aligns:
the reverse pair has imaginary action
\(-2\cos\theta\,\varepsilon_j\), and the diagonal pairs
have imaginary action \(-\cos\theta\,\varepsilon_j\).

On a sufficiently small unramified neighborhood of \(x_j\), choose
the holomorphic branch \(u=\sqrt x\). The actual Airy value-bin
comparison splits the two one-dimensional Morse blocks there.
The corresponding part of (5) is therefore the genuine graph
packet
\[
 \mathscr B_{\gamma_j}
  =k_{\{\eta(g_j(x))=0,\ a<h(g_j(x))\}},
 \qquad
 g_j(x)=\gamma_j+\frac43 x^{3/2},\quad h=\operatorname{Re}.
 \tag{8}
\]
Only the indicated root is present near this point. Formula (8)
is obtained from the actual Airy sheaf; it is not an extension
chosen on the ramified critical-point curve.

## 3. A pure gain covector appears in the infinite direct sum

Put \(q_j=(x_j,m)\). Since \(g_j(x_j)=z_*\), this point is on
the open endpoint of the packet in (8).
The coordinates
\[
 v=\eta(g_j(x)),\qquad r=a-h(g_j(x))
\]
are part of a smooth coordinate system near \(q_j\), because
\(g_j'(x_j)=2u_j\ne0\). In these coordinates (8) is
\(k_{\{v=0\}}\boxtimes k_{\{r<0\}}\), with constant factors
in the remaining directions. Its singular support contains
the nonzero covector \(dr\). Thus
\[
 \boxed{
 (q_j;\xi_j,1)\in SS(\mathscr B_{\gamma_j}),\qquad
 \xi_j=-\operatorname{Re}(2u_j\,dx).
 }                                                       \tag{9}
\]
Both \(x_j\) and \(\xi_j\) tend to zero.

Consider the ordinary sheaf
\[
 \mathscr B_\infty=\bigoplus_{j\ge1}\mathscr B_{\gamma_j}
                    \quad\hbox{on }U\times\mathbf R_a.
 \tag{10}
\]
It is generally not constructible for a finite stratification,
but its singular support is defined and is closed.
Each summand is a direct summand of (10), so
\[
 SS(\mathscr B_{\gamma_j})\subset SS(\mathscr B_\infty).
\]
This inclusion uses only the splitting into that summand and
the sum of the others; no interchange of an infinite direct
sum with a local-cohomology functor is needed. Taking the
limit of (9) gives
\[
 \boxed{((0,m);0,1)\in SS(\mathscr B_\infty).}             \tag{11}
\]
This is a nonzero covector purely in the gain direction.

The stalk of \(\mathscr B_\infty\) at \((0,m)\) is nevertheless
zero, by (6) and commutation of stalks with direct sums.
Equation (11) expresses the failure of any uniform
noncharacteristic neighborhood. It does not require an
assertion about the Morse group of one fixed test function
at that single point.

Equivalently, place the packets on the disjoint discrete
label cover and then apply its exceptional direct image.
That image is (10). The points \((q_j,\gamma_j)\) escape in
the discrete label direction while their images converge.
The projection is not proper on these supports. A proper
direct-image singular-support estimate cannot be used to
discard this contribution from label infinity.

The example already occurs at finite real action: all labels
have weight \(t^m\). Any coefficient truncation of the labelled
direct sum retaining that coefficient retains the entire
obstruction in (11). Merely completing
in increasing real valuation does not send this family to
higher order.

## 4. What finite-source continuation must ensure

For any finite set of these labels, (6) supplies a COMMON
neighborhood of the branch on which their packet sum is zero.
More generally, if only finitely many labels are active near
a compact local model at each fixed action cutoff, the
sequence producing (11) cannot occur at that cutoff.

This is why a causal construction must retain the labels
actually reached from its specified entrance data and prove
the required local finiteness. It cannot replace that
construction by the sheaf containing every abstract period
label. Finite entrance data alone is not a proof of local
finiteness after arbitrary continuation; a properness or
finite-action control theorem is still required.

The uniform separated-block estimate also explains the
location of the failure. If
\(\lambda_t-\lambda_s\) stays uniformly nonzero, the formula
\[
 \xi=-\tau h(\lambda_t-\lambda_s)
           +\sigma\eta(\lambda_t-\lambda_s)
\]
bounds \(\|\xi\|\) below by a positive multiple of
\(|\tau|\). Here the endpoints coalesce at the Airy branch,
and their difference \(2u\,dx\) tends to zero. No such
uniform bound survives.

Finally, the Airy germ itself has no nonzero absolute
periods. The calculation above equips it with an abstract
discrete group of allowed period actions. If it is part of
compact spectral data whose actual period image contains
these labels, each \(\gamma_j\) is a genuine period and
can be appended to the local connector, so the same local
calculation applies. This note does not construct that
compact realization. It proves that the local geometry
and the condition that a generic ray misses every
individual period are insufficient for the proposed
infinite-label shortcut.
