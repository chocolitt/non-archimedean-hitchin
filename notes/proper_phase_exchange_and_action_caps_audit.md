# Proper phase exchange and the original action caps

September 2, 2026.

The implicit-function change from a phase parameter to a phase value
does identify the normalized cochain complexes on a common admissible
domain. It also gives continuation of a complete packet in the new
parameter. Identifying that packet with the original aligned,
gain-filtered packet requires an additional boundary calculation.

## 1. The common-domain identity

Write the original parameters as \((x_1,x_2)\), the phase variables as
\(q\in\mathbf C^m\), and the original complex value as \(z\). Suppose
\(H_{x_1}\) is a unit and the implicit equation is defined on the
domains under consideration:
\[
 H(x_1,x_2,q)=z
 \quad\Longleftrightarrow\quad
 x_1=T(z,x_2,q).
 \tag{1}
\]
Retain one compact auxiliary domain \(Q\) with its actual boundary
data. On a common parameter/value rectangle let
\[
 \mathcal E=
 \{(x_1,x_2,z,q):q\in Q,\ H(x_1,x_2,q)=z\},
 \qquad \rho:\mathcal E\longrightarrow (x_1,x_2,z).
\]
This is the identical incidence space for \(T=x_1\), after permuting
the named parameter and value coordinates. The map \(\rho\) is
proper. Both descriptions give the same complex and the same map
\[
 G=R\rho_*k_{\mathcal E},\qquad
 R\Gamma(Q;k)_{(x_1,x_2,z)}\longrightarrow G.
 \tag{2}
\]
The map is restriction of cochains from the constant auxiliary
domain. Consequently
\[
 C_H^Q:=\operatorname{Cone}
       \bigl(R\Gamma(Q;k)\longrightarrow G\bigr)[m-1]
       =C_T^Q
 \tag{3}
\]
canonically, including the normalization arrow. This is an identity
of proper derived direct images, not only an identification of their
stalk cohomology groups.

To identify (3) with the normalized Milnor objects, the total tubes
used in each construction must have the cohomology of \(Q\), under
the actual restriction maps. In particular this holds when \(Q\)
and both total Milnor tubes are contractible. Regularity of the
auxiliary boundary over the common rectangle is also required:
otherwise (3) still exists, but it can contain boundary singularities
absent from the asserted Milnor model.

These requirements concern suitably nested domains. They do not
require both families to be complete over the same full bidisc.
Already for \(H=x_1\), completeness over all \(|x_1|<R\) requires a
value disc \(|z|<S\) with \(R<S\), while completeness of \(T=z\) over
all \(|z|<S\) requires \(S<R\). One instead uses a smaller new
parameter disc inside a larger new value disc, retaining the larger
old value domain whenever it is needed.

## 2. Complete-packet continuation

Suppose the new \(T\)-family is an actual Milnor family over a small
\((z,x_2)\)-domain. Let \(D\) be its complete \(x_1\)-value disc and
let \(E\subset D\) be a nonempty contractible regular cap. All
critical values lie inside \(D\) and away from \(E\). For a complex
\(C\) define proper relative cochains by
\[
 \mathfrak R_{D,E}(C)=
 \operatorname{Cone}\left(
 Rp_{D*}(C|_D)\longrightarrow Rp_{E*}(C|_E)
 \right)[-1].
 \tag{4}
\]
The usual regular collars allow closed representatives in (4).
For \(C=C_H=C_T\), acyclic normalization of the complete new family
gives
\[
 Rp_{D*}C=0,
 \qquad
 \mathfrak R_{D,E}(C)[1]\simeq Rp_{E*}C.
 \tag{5}
\]
The right side is the local system of reduced cochains of a regular
Milnor fiber, with the normalization shift already included. For an
isolated holomorphic phase singularity it is concentrated in degree
zero. Thus (5) gives ordinary finite-dimensional parallel transport
through ramification of the critical locus. The entire Milnor packet
is retained; no individual ramified critical point is transported in
isolation.

All identifications arise from the same restriction maps and proper
direct images. They therefore provide derived continuation maps and
their coherences on the supplied parameter domain.

## 3. What happens to the original caps

The original condition
\[
                       \operatorname{Re}z\le a
 \tag{6}
\]
is still (6) after (1). It is a restriction on the new **parameter**
\(z\), not a sublevel condition on the new phase value \(T=x_1\).
Likewise the original alignment restriction remains
\(\operatorname{Im}(e^{-i\theta}z)=0\).

Here is a precise functorial statement. Retain the entire original
value line and its specified regular end collars. Let \(i\) be its
inclusion, parametrized by \(a=\operatorname{Re}z\), and put
\[
 P_{\mathbf R}(F)=
       \operatorname{Cone}(p^{-1}Rp_*F\longrightarrow F),
 \qquad
 \mathsf L(F)=F*_{\mathbf R}k_{[0,\infty)}.
\]
When \(C\) is the actual difference-value object with its supplied
end and cap maps, the previously proved aligned-packet formula is
\[
                    \mathscr B=\mathsf L P_{\mathbf R}(i^{-1}C).
 \tag{7}
\]
Assume \(D,E\) in (4) are fixed, and the indicated value-line direct
images and convolutions have the compatible proper compactifications
provided by those regular collars. Proper base change, Fubini, and
the exactness of cones then give
\[
 \boxed{
 \mathfrak R_{D,E}(\mathscr B)[1]
   \simeq \mathsf L P_{\mathbf R}(K_{\rm all}),
 \qquad
 K_{\rm all}:=\mathfrak R_{D,E}(i^{-1}C)[1].}
 \tag{8}
\]
The subscript emphasizes that \(K_{\rm all}\) retains the whole
original line, including portions outside the smaller parameter
domain of (5). Replacing it by a constant continuation of the local
system (5) would change (8).

A useful sufficient boundary criterion is
\[
 SS(K_{\rm all})\subset\{\tau_a\ge0\},
 \qquad K_{\rm all}=0\text{ on both distant ends}.
 \tag{9}
\]
With these actual boundary conditions, the one-dimensional closed-cap
projector gives \(\mathsf L K_{\rm all}\simeq K_{\rm all}\), and
\(Rp_*K_{\rm all}=0\). Formula (8) then identifies the original
relative packet with \(K_{\rm all}\), and hence with (5) on the
smaller central parameter domain. Local constancy in (5) alone does
not prove (9). A forward cap is relevant precisely to this check.

## 4. A linear cap test

Take \(H(x_1)=x_1\), with no phase variables, and \(\theta=0\).
The value object and original aligned gain sheaf are
\[
 C=j_!k_{\{z\ne x_1\}},\qquad
 \mathscr B=
 k_{\{\operatorname{Im}x_1=0,\ a<\operatorname{Re}x_1\}}.
 \tag{10}
\]
Let \(D=\{|x_1|\le R\}\). First choose a small closed cap
\(E_{\rm top}\) near \(iR\), disjoint from the real diameter.
For \(z\) near zero,
\[
 R\Gamma(D,C_z)=0,
 \qquad R\Gamma(E_{\rm top},C_z)=k,
\]
so the complete new packet (5) is \(k\).

For real \(a\) near zero, however, \(\mathscr B_a|_D\) is the
extension by zero of \(k\) on the half-open diameter \((a,R]\).
Its derived sections vanish: use the exact triangle from the closed
diameter segment \([a,R]\) to its endpoint \(\{a\}\). Its
restriction to \(E_{\rm top}\) is zero as well. Therefore
\[
             \mathfrak R_{D,E_{\rm top}}(\mathscr B)[1]=0.
 \tag{11}
\]
The complete new packet and the original aligned gain packet are
different even in this linear example.

The whole-line object explains the discrepancy exactly:
\[
 K_{\rm all}=k_{[-R,R]}
 \quad\text{for }E_{\rm top}.
\]
It has a negative conormal at its right endpoint and nonzero total
cohomology. The normalization and cap projector in (8) cannot be
discarded; on the central interval their output is zero.

If instead \(E_{\rm right}=D\cap\{\operatorname{Re}x_1\ge r\}\)
with \(0<r<R\), then
\[
 K_{\rm all}=k_{[-R,r)},
 \qquad
 \mathfrak R_{D,E_{\rm right}}(\mathscr B)[1]\simeq k
 \quad (|a|\ll r).
\]
This forward cap has the boundary convention required by (9).
Rotating the linear model and rescaling \(a\) gives the same test
for any \(\cos\theta>0\).

## 5. Scope

Equations (3) and (5) prove a common-domain cochain identification
and complete-packet continuation. Equation (8) is the exact
comparison with the original action transform, retaining its
background and boundary terms. The identification of an independently
constructed convolution object \(C_{\rm diff}\) with a full difference
phase \(C_H\), including its end maps, must itself be supplied before
applying (3) to that object. The convolution construction alone did
not assert a full Thom--Sebastiani comparison.

No comparison between unrelated Milnor centers, global descent, or
period-label neutralization follows from this local lemma.
