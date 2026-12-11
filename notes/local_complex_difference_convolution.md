# A local complex difference-value object without Thom--Sebastiani

September 2, 2026.

Two supplied normalized Milnor value sheaves determine an actual
constructible complex on the complex difference-value plane. Its
stationary covectors occur at full complex difference values, without
quadrant edges. Half-plane sections recover the normalized finite
difference sheaf from the one-dimensional convolution. The
construction is local and functorial for supplied actual comparisons;
it does not supply missing global descent maps.

## 1. Normalized duality

Put \(k=\mathbf F_2\), \(n=\dim_{\mathbf R}U\), and
\(p:U\times\mathbf C\to U\). Use finite constructible complexes
whose singular values lie in a uniformly bounded disc and which
are local-system complexes on its exterior in both base and value
coordinates. These are the regular collars from
[the reduced Gauss--Manin note](reduced_gauss_manin_and_quadratic_stabilization.md).

Define
\[
 P_{\mathbf C}(A)=
 \operatorname{Cone}(p^{-1}Rp_*A\longrightarrow A),\qquad
 D'_{\mathbf C}A=D_{U\times\mathbf C}A[-n-2].
 \tag{1}
\]
All maps are evaluation maps and all cones can be formed in
relative cochain complexes. Since the value plane is contractible,
\(P\) kills objects pulled back from \(U\), and \(Rp_*P(A)=0\).
On the acyclic subcategory \(Rp_*C=0\), put
\[
 \boxed{\delta C=P_{\mathbf C}(D'_{\mathbf C}C).}
 \tag{2}
\]
This is a duality: \(\delta^2C\simeq C\). Indeed, dualize the
triangle defining \(P(D'C)\) and apply \(P\). Biduality gives
\(C\), while the dual of its normalization term is again pulled
back from \(U\) and is killed by \(P\).

The complexes \(Rp_*D'C\) are finite local systems on \(U\) here.
Radial compactification proves this: interior nonzero singular
covectors have nonzero value component; the regular outer collar
has only its boundary-normal covectors. Neither can contribute a
nonzero covector pulled back from \(U\).

For a graph value \(a(x)\), let
\(J_a=j_!k_{(U\times\mathbf C)\setminus\Gamma_a}\). Then
\[
 \delta J_a\simeq J_a.
 \tag{3}
\]
In fact \(D'J_a=Rj_*k\), and the codimension-two local-cohomology
triangle is
\[
 k_{\Gamma_a}[-2]\longrightarrow k_{U\times\mathbf C}
       \longrightarrow Rj_*k.
\]
Applying \(P\) kills the middle term, while
\(P(k_{\Gamma_a}[-2])=J_a[-1]\). With a local-system coefficient
\(V\), the dual replaces \(V\) by \(V^\vee\).

## 2. Self-duality of the actual Milnor model

For an admissible proper Milnor family with \(m\) phase variables,
\[
 C_S=P_{\mathbf C}(RS_*k_M)[m-1].
\]
There is a canonical relative-duality isomorphism
\[
 \delta C_S\xrightarrow{\sim}C_S.
 \tag{4}
\]
Remove the artificial value boundary by the regular collar.
The remaining phase boundary is a proper submersion over the
value plane. The total phase space has real dimension \(n+2m\),
so proper Verdier duality gives
\[
 D'_{\mathbf C}(RS_*k_M)
        =RS_*k_{\operatorname{int}M}[2m-2].
\]
Dualizing the shift \(m-1\) leaves the shift \(m-1\).
The map \(k_{\operatorname{int}M}\to k_M\) has a boundary cone
whose direct image is a value-local-system complex. It is killed
by \(P\), proving (4).

This is relative Poincare duality for the actual phase domain.
Its pairing on opposite cap ends is the associated relative,
or Seifert, pairing. It does not choose an arbitrary
identification of an end vector space with its dual.

## 3. Construction and graph normalization

Use ordinary direct-image convolution over \(U\):
\[
 A*_{\mathbf C}B=Rm_*(A\boxtimes_U B),\qquad
 m(x,u,v)=(x,u+v).
\]
For \(\operatorname{rev}(x,z)=(x,-z)\) and a locally constant
complex action label \(\gamma\), define
\[
 \boxed{
 C_{\mathrm{diff},\gamma}
 =T_\gamma\bigl(
       (\operatorname{rev}^{-1}\delta C_s)
                    *_{\mathbf C}C_t\bigr)[1],
 \qquad (T_\gamma F)(x,z)=F(x,z-\gamma).
 }
 \tag{5}
\]
It is again acyclic over the value plane. Product Kunneth and
ordinary direct-image Fubini identify its global value cohomology
with the tensor product of the two zero complexes. The regular
collars provide finite compactifications for this calculation.

For \(J_0=j_!k_{\mathbf C^*}\), the triangle
\(J_0\to k_{\mathbf C}\to k_{\{0\}}\) gives, for acyclic \(F\),
\[
 (F*_{\mathbf C}J_0)[1]\simeq F,
 \tag{6}
\]
because \(F*k_{\mathbf C}=p^{-1}Rp_*F=0\).
Consequently graph phases \(a,b\) give
\[
 \boxed{
 C_{\mathrm{diff},\gamma}
   =\operatorname{Hom}(V_s,V_t)\otimes
          j_!k_{\mathbf C\setminus\{b-a+\gamma\}}.
 }
 \tag{7}
\]
The shift is \([1]\); there is no further shift by the real
dimension two. The output has zero stalk at the full complex
difference value and no half-plane edges.

## 4. Radial infinity and singular support

On a bounded output window, write \(v=z-u\). For \(|u|\)
sufficiently large both inputs, including the normalized dual,
are local-system complexes. Their tensor product is a local
system on
\[
 U\times(\text{output window})\times\{|u|>R\}.
\]
It may have angular monodromy in \(u\), which creates no local
singular support. Radially compactify \(u\), using \(Rj_*\) at
the outer circle for ordinary convolution. The extension has
only boundary-normal conormals there, and none is pulled back
from \((x,z)\). Thus infinity contributes no nonzero output
covector. Unlike the quadrant construction, it has no infinity
face retaining a one-dimensional Milnor filtration.

At finite \(u,v\), the normalization in (2) adds no nonzero
singular support. Duality and reflection give the source
covectors
\[
 (\xi_s,\ell_s)=(\ell_s(\lambda_s),\ell_s),
\]
and the target contributes
\((-\ell_t(\lambda_t),\ell_t)\).
The fibered tensor product is noncharacteristic: opposite
covectors would force both separate value components, and
then both base components, to vanish. Addition requires
\(\ell_s=\ell_t=\ell\). The proper estimate after the radial
compactification therefore gives
\[
 \boxed{
 SS(C_{\mathrm{diff},\gamma})\setminus0\subset
 \left\{\begin{array}{l}
 z=S_t(y_t)-S_s(y_s)+\gamma,\quad
       \pi(y_s)=\pi(y_t)=x,\\
 0\ne\ell\in(\mathbf C_{\mathbf R})^*,\quad
 \xi=\ell(\lambda_{y_s}-\lambda_{y_t})
 \end{array}\right\}.
 }
 \tag{8}
\]
The compactification also proves local constructibility and
finite cohomology.

For a pure value covector \(\xi=0\), complex linearity and
\(\ell\ne0\) imply
\[
 \lambda_{y_s}=\lambda_{y_t}.
 \tag{9}
\]
If both models belong to the same smooth embedded spectral
Lagrangian, this means the endpoints coincide. With actual
relative action labels, the value in (8) is the corresponding
full complex period. This is a period point, not a ray issuing
from one.

A base pushforward still requires properness or independently
controlled spatial boundary conditions. Radial value control
does not supply those conditions. The sheaf-calculus estimates
are the noncharacteristic tensor and proper direct-image
estimates in
[Schapira, Section 3.2](https://perso.imj-prg.fr/pierre-schapira/wp-content/uploads/schapira-pub/Newspaces.pdf#page=23).

## 5. Cap sections are a real-line projector

Fix a nonzero real-linear functional \(h:\mathbf C\to\mathbf R\),
such as the original real part or the rotated eta coordinate.
Put
\[
 H(C)=Rh_*C,\qquad
 \mathsf L(F)=F*_{\mathbf R}K_+,\qquad
 K_+=k_{[0,\infty)},\qquad
 W_h(C)=\mathsf L(H(C)).
 \tag{10}
\]
The real convolution is initially ordinary direct image.
Its stalk description is
\[
 W_h(C)(x,a)=R\Gamma(\{z:h(z)\le a\},C_x).
 \tag{11}
\]
For bounded \(a\), restriction to a sufficiently large finite
cap is an isomorphism: its exterior retracts through the
regular collar without crossing a critical value. Thus (11)
recovers the actual finite Milnor model, including the closed
cap and open jump endpoint convention.

The product and Fubini maps can be checked by compactifying
the imaginary fibers to intervals. Their two infinite ends
are local systems, so proper base change and Kunneth apply.

Let \(K_-=k_{(-\infty,0]}\). Ordinary real convolution gives
\[
 K_+*K_+=K_+,\qquad K_-*K_-=K_-,\qquad
 K_+*K_-=k_{\mathbf R}.
 \tag{12}
\]
For \(Rp_{\mathbf R*}F=0\), the triangle at zero and
the two half-line triangles give a canonical splitting
\[
 F\simeq(F*K_+)\oplus(F*K_-).
 \tag{13}
\]
Indeed \(k_{\mathbf R\setminus0}\) is the sum of the two
open half-lines, and \(F*k_{\mathbf R}=0\).
The first summand has nonnegative real-height singular
support and the second nonpositive. \(\mathsf L\) keeps
the first and kills the second. The finite collars justify
these kernel identities, including their infinite ends.

## 6. Duality of the finite cap filtration

Write \(D'_{\mathbf R}=D_{U\times\mathbf R}[-n-1]\),
and let \(P_{\mathbf R}\) be the real-line version of (1).
For \(F=Rh_*C\),
\[
 Rh_*\delta C\simeq
           P_{\mathbf R}(D'_{\mathbf R}F)[-1].
 \tag{14}
\]
Indeed Verdier duality gives
\[
 Rh_*D'_{\mathbf C}C=D'_{\mathbf R}(Rh_!C)[-1].
\]
The cone of \(Rh_!C\to Rh_*C\) consists of the two regular
imaginary-end complexes, constant in real height. Its dual
is killed by \(P_{\mathbf R}\). Also
\(Rh_*P_{\mathbf C}=P_{\mathbf R}Rh_*\), because the
imaginary line is contractible. This proves (14).

Apply (13) and reflect real height. Duality and reflection
together preserve the sign of its singular-support
component. Taking the positive summand gives
\[
 W_h(\operatorname{rev}^{-1}\delta C)
 \simeq
 P_{\mathbf R}\bigl(
      \operatorname{rev}^{-1}D'_{\mathbf R}W_h(C)\bigr)[-1].
 \tag{15}
\]
Let \(W_s=W_h(C_s)\) be an ordinary finite model, with
lower end \(V_s\), upper end zero, and specified inclusion
\(W_s\to V_s\). Since \(Rp_{\mathbf R!}W_s=V_s[-1]\),
relative duality identifies the normalization in (15)
with \(V_s^\vee\). Thus (15) is the actual triangle
\[
 W_h(\operatorname{rev}^{-1}\delta C_s)
   \longrightarrow V_s^\vee
   \longrightarrow
      \operatorname{rev}^{-1}D(W_s)[-n-1].
 \tag{16}
\]
The last map is the dual of the specified inclusion
into the lower end. It is an epimorphism of ordinary
sheaves: finite-flag splitting checks this on vertical
fibers, and noncharacteristic vertical restriction
justifies the check at ramification. The first term
is therefore the ordinary kernel, the canonical dual
opposite finite filtration.

## 7. Identification with the earlier real difference sheaf

Ordinary direct-image Fubini for the linear maps gives
\[
 H(A*_{\mathbf C}B)=H(A)*_{\mathbf R}H(B).
\]
The identity \(K_+*K_+=K_+\) consequently gives
\[
 W_h((A*_{\mathbf C}B)[1])
   \simeq
   \bigl(W_h(A)*_{\mathbf R}W_h(B)\bigr)[1].
 \tag{17}
\]
For finite cap models the two real-height supports are
bounded above. Addition is proper on their product
support over bounded output windows, since each input
coordinate is then also bounded below. The right side
of (17) is therefore exceptional \(!\)-convolution too.

Apply (17) to (5), and convolve (16) with \(W_t=W_h(C_t)\).
Using \(Rp_{\mathbf R!}W_t=V_t[-1]\) gives the canonical
triangle
\[
 \boxed{
 W_h(C_{\mathrm{diff},\gamma})
   \longrightarrow\operatorname{Hom}(V_s,V_t)
   \longrightarrow K_{\mathrm{real},h(\gamma)},
 }
 \tag{18}
\]
where
\[
 K_{\mathrm{real},h(\gamma)}
  =T_{h(\gamma)}Rm_{\mathbf R!}
    \left(\operatorname{rev}^{-1}D(W_s)[-n]
                         \boxtimes_U W_t\right).
 \tag{19}
\]
This is precisely the object and map of
[the real difference-convolution note](local_difference_sheaf_convolution.md).
That map is an epimorphism of ordinary sheaves. Hence
\[
 W_h(C_{\mathrm{diff},\gamma})
  =\ker\bigl(\operatorname{Hom}(V_s,V_t)
                    \longrightarrow K_{\mathrm{real},h(\gamma)}\bigr).
 \tag{20}
\]
This compares actual sheaf maps, not only ranks or
pointwise flags. For a graph action \(g\), it gives
\(k_{\{a<h(g)\}}\), with zero at equality.

## 8. Endpoint and descent limits

Equation (20) concerns the normalized finite difference
sheaf. It does not unconditionally identify it with
\(I_a\), the sheaf of flat ambient maps preserving a
periodic lattice after translation of its height.

If a graph action satisfies \(h(g)\equiv a\), the cap
sheaf at level \(a\) is zero, whereas the corresponding
root map can belong to \(I_a\) throughout the open set.
At a regular crossing of \(h(g)=a\), a constant root
map cannot satisfy the gain inequality on an entire
neighborhood, and its germ is zero; this matches (20).
Constant-action, especially diagonal period, terms
must therefore be treated separately when passing
to the periodic lattice Hom ideals.

Away from critical values, a cap boundary is
noncharacteristic and these comparisons commute
with its continuation. At a critical value, the
actual derived cap functor and its endpoint
convention remain the definition; a pointwise
inequality does not replace sheaf germs.

Actual supplied value-sheaf comparisons induce
comparisons of (5), (18), and (20). On the source
one uses the inverse comparison before applying
the contravariant duality. All supplied cocycle
identities are respected. The construction does
not supply missing comparisons between unrelated
centers or their global compatibility.

