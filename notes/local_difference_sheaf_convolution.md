# A local difference-value sheaf from ordinary sheaf convolution

September 2, 2026.

Two supplied finite Milnor sheaves determine a sheaf on the full real
difference-value line. Its construction uses Verdier duality and
addition of real height coordinates. No comparison with the
sublevel pair of a difference generating function is needed.

The construction is local on the base and is functorial for actual
comparisons of the supplied models. It does not construct comparisons
between unrelated Milnor centers, or a sheaf on the full complex
action plane.

## 1. Inputs and conventions

Let \(U\) be a real manifold of dimension \(n\), and put
\(k=\mathbf F_2\). In the application \(U\) is an open subset of a
complex surface and \(n=4\). Fix an angle \(\theta\), and write

\[
 \eta(\zeta)=\operatorname{Im}(e^{-i\theta}\zeta).
\]

For \(b=s,t\), suppose we are given a normalized ordinary finite
Milnor sheaf \(W_b\) on \(U\times\mathbf R_r\). Its lower constant
tail is a finite local system \(V_b\), its upper tail is zero, and
there is a specified inclusion

\[
 W_b\longrightarrow p^{-1}V_b,\qquad
 p:U\times\mathbf R\longrightarrow U.
 \tag{1}
\]

On each vertical fiber this is a finite decreasing filtration,
with the open endpoint convention

\[
 W_b(x,r)=H^{m_b}
   \bigl(M_{b,x},\{\eta(S_b)\le r\};k\bigr)\subset V_{b,x}.
 \tag{2}
\]

Thus a graph of height \(a(x)\), with coefficient space \(V\),
has sheaf \(V\otimes k_{\{r<a(x)\}}\). The finite model is extended
by its constant and zero tails outside its chosen height window.
Tail bounds are uniform after shrinking \(U\).

We use the supplied quantization property of these models:

\[
 SS(W_b)\setminus 0\ \subset\
 \left\{
 \begin{array}{l}
 (x,r;\xi,\tau):\
 r=\eta(S_b(y)),\quad \tau>0,\\
 \pi(y)=x,\qquad
 \xi=-\tau\,\eta(\lambda_y)
 \end{array}
 \right\}.
 \tag{3}
\]

Here \(\lambda_y\in T_x^*U\otimes\mathbf C\) is the spectral
covector, and \(\eta(\lambda_y)\) denotes its real imaginary-part
covector. The normalized covectors on the right are locally
bounded. In particular, \(SS(W_b)\) contains no nonzero covector
with \(\tau=0\). Property (3), including the absence of phase-boundary
contributions, is part of the existing admissible Milnor model; it
does not follow from a list of critical values alone.

Let \(P_\gamma\) be a locally constant complex period label and put
\(q_\gamma=\eta(P_\gamma)\).

## 2. The convolution and its exact shift

Let \(D\) denote Verdier duality on \(U\times\mathbf R\), let
\(\operatorname{rev}(x,u)=(x,-u)\), and let

\[
 m:U\times\mathbf R_u\times\mathbf R_v
       \longrightarrow U\times\mathbf R_z,\qquad
 m(x,u,v)=(x,u+v).
\]

Define

\[
 A_s=\operatorname{rev}^{-1}D(W_s)[-n],\qquad
 K_0=Rm_!\bigl(q_s^{-1}A_s
                     \mathbin{\otimes}^{L}q_t^{-1}W_t\bigr),
 \qquad
 K_\gamma(x,z)=K_0(x,z-q_\gamma).
 \tag{4}
\]

The projections \(q_s,q_t\) retain \(u,v\), respectively. Over
\(\mathbf F_2\) all orientation lines used below are canonically
trivial.

For graph sheaves with heights \(a,b\),

\[
 D\bigl(V_s\otimes k_{\{r<a\}}\bigr)[-n]
       =V_s^\vee\otimes k_{\{r\le a\}}[1],
 \qquad
 A_s=V_s^\vee\otimes k_{\{u\ge-a\}}[1].
\]

The addition fiber has coordinate \(u\), with conditions

\[
 u\ge-a,\qquad u>z-b.
\]

For \(z<b-a\) this is a closed half-line, whose compactly supported
cohomology vanishes. For \(z\ge b-a\) it is an open half-line,
whose compactly supported cohomology is \(k[-1]\). The latter
shift cancels the shift \([1]\) above. In particular, equality
belongs to the nonzero side:

\[
 \boxed{\quad
 K_\gamma=
 \operatorname{Hom}(V_s,V_t)\otimes
 k_{\{z\ge b-a+q_\gamma\}}.
 \quad}
 \tag{5}
\]

No phase-variable dimension occurs in (4), since the input Milnor
sheaves have already been normalized to degree zero.

## 3. An ordinary sheaf and a canonical quotient

The same degree-zero assertion holds at ramified fibers.

Indeed, the inclusion \(i_x:\{x\}\times\mathbf R\hookrightarrow
U\times\mathbf R\) is noncharacteristic by (3). Noncharacteristic
inverse image and duality give

\[
 i_x^{-1}D(W_s)[-n]\simeq D_{\mathbf R}(W_{s,x}).
 \tag{6}
\]

Exceptional direct image commutes with the base change to this
fiber. A finite decreasing filtration of a finite vector space
splits, for the purpose of this calculation, as

\[
 W_{b,x}\simeq\bigoplus_\alpha k_{(-\infty,a_{b,\alpha})}.
\]

Applying (5) to each pair shows that \(K_{\gamma,x}\) is
concentrated in degree zero. Consequently \(K_\gamma\) is an
ordinary sheaf, including at collisions of critical values.
These splittings are not used to define it.

Put \(\mathcal H=\operatorname{Hom}(V_s,V_t)\).
There is a canonical epimorphism

\[
 p^{-1}\mathcal H\longrightarrow K_\gamma.
 \tag{7}
\]

To construct it, dualize (1) for the source. After reversal and
the shift in (4), this gives

\[
 p^{-1}V_s^\vee[1]\longrightarrow A_s.
\]

Convolve with \(W_t\), using the canonical isomorphism

\[
 Rp_!W_t\xrightarrow{\sim}V_t[-1].
 \tag{8}
\]

The map in (8) is induced by (1); it is an isomorphism by the
vertical interval calculation. The resulting source of (7) is
the constant-in-height sheaf \(\mathcal H\). On graph fibers,
(7) is the usual quotient
\(k_{\mathbf R}\to k_{[b-a+q_\gamma,\infty)}\), so (7) is an
epimorphism on every stalk.

Thus

\[
 0\longrightarrow W_{\mathrm{diff},\gamma}
 \longrightarrow p^{-1}\mathcal H
 \longrightarrow K_\gamma\longrightarrow0
 \tag{9}
\]

defines another ordinary finite sheaf. It has lower constant
tail \(\mathcal H\), upper zero tail, and at a graph pair is
\(\mathcal H\otimes k_{\{z<b-a+q_\gamma\}}\).

The output (7) is intrinsically a quotient. An idempotent of
\(\mathcal H\) splitting that quotient is additional structure
unless the complex-value cap data of Section 7 are retained.

## 4. Singular support and the nonproper height fiber

One cannot apply the proper direct-image estimate to \(m\)
without checking its infinite ends. They are harmless here for
a specific reason.

Use coordinates \((x,z,u)\), so \(v=z-u\), and restrict \((x,z)\)
to a relatively compact window. For \(u\ll0\) the integrand in
(4) is zero. For \(u\gg0\) both factors are in their constant
tails, and the integrand is the pullback of \(\mathcal H[1]\).
Compactify the \(u\)-line and extend by zero at its two ends.
The resulting projection is proper. At the positive end its
nonzero singular-support covectors are purely normal to that
end; \(\mathcal H\) is locally constant in \((x,z)\). Such a
covector cannot be pulled back from \((x,z)\). The negative end
has zero stalks in a neighborhood. Hence the compactification
introduces no nonzero output covector.

At finite \(u,v\), duality reverses the input covectors and
height reversal reverses the height component again. Thus the
source factor contributes

\[
 (\xi_s,\tau_u)
   =(\tau_u\eta(\lambda_s),\tau_u),\qquad \tau_u>0,
\]

while the target contributes

\[
 (\xi_t,\tau_v)
   =(-\tau_v\eta(\lambda_t),\tau_v),\qquad \tau_v>0.
\]

The tensor product is noncharacteristic: opposite covectors
from the two factors would force both their separate height
components to vanish, and (3) would then force both covectors
to be zero. The addition map imposes
\(\tau_u=\tau_v=\tau\). It follows that

\[
 \boxed{\quad
 SS(K_\gamma)\setminus0\ \subset\
 \left\{
 \begin{array}{l}
 z=\eta(S_t(y_t)-S_s(y_s)+P_\gamma),\quad \tau>0,\\
 \pi(y_s)=\pi(y_t)=x,\qquad
 \xi=\tau\,\eta(\lambda_{y_s}-\lambda_{y_t})
 \end{array}
 \right\}.
 \quad}
 \tag{10}
\]

The same estimate holds for \(W_{\mathrm{diff},\gamma}\), by
(9). Constructibility follows from the proper compactification
just used and the constructibility of the supplied finite models.

The sheaf-calculus ingredients here are the proper direct-image
estimate, noncharacteristic inverse image with its dualizing
shift, and the noncharacteristic tensor-product estimate; see
[Schapira, Sections 3.2, Theorems 3.9--3.10 and Corollary 3.11](https://perso.imj-prg.fr/pierre-schapira/wp-content/uploads/schapira-pub/Newspaces.pdf#page=23).
The compactification and the hypotheses on its tails are what
permit using the proper estimate in this particular convolution.

## 5. What base projection can and cannot contribute

For the projection \(q:U\times\mathbf R_z\to\mathbf R_z\), an
interior nonzero vertical covector requires \(\xi=0\) in (10).
In the holomorphic setting this implies

\[
 \lambda_{y_s}=\lambda_{y_t}.
 \tag{11}
\]

Indeed, a complex-linear covector is determined by the imaginary
part of any fixed nonzero complex multiple of it, viewed as a
real covector. This remains true at a branch point: the
covectors in (11) belong to the ambient cotangent fiber.

If the base projection is proper on the relevant support, or
one has supplied spatial boundary data with no additional
vertical contribution, the ordinary proper direct-image
estimate proves the corresponding assertion for \(Rq_!K_\gamma\).
For an arbitrary open chart \(U\), (10) proves the interior
statement only. Extending a chart by zero and then integrating
can create boundary contributions; the height compactification
in Section 4 does not settle that separate issue.

## 6. The false Airy critical point is absent

For a graph target \(W_t=V_t\otimes k_{\{r<b(x)\}}\) there is
also a useful exact formula:

\[
 K_\gamma\simeq
 \phi^{-1}D(W_s)[-n-1]\otimes p^{-1}V_t,\qquad
 \phi(x,z)=(x,b(x)+q_\gamma-z).
 \tag{11a}
\]

To see this, first set \(b=q_\gamma=0\). The source \(A_s\) in
(4) satisfies \(Rp_!A_s=0\), as is checked on its closed upper
interval fibers. Moreover the natural map
\(A_s*k_{[0,\infty)}\to A_s\) is an isomorphism: on each such
interval fiber its defining compact interval has cohomology
\(k\). Convolving the triangle
\(k_{(-\infty,0)}\to k_{\mathbf R}\to k_{[0,\infty)}\)
therefore gives \(A_s*k_{(-\infty,0)}\simeq A_s[-1]\).
Translation gives (11a). This argument uses functorial maps;
the interval splittings only verify that those maps are
isomorphisms.

Take

\[
 S_s(x,u)=xu-u^3/3,\qquad
 S_t(x)=b_0+cx,\qquad c\ne0.
\]

The source critical locus is \(x=u^2\), and the source and
target spectral covectors are

\[
 \lambda_s=u\,dx,\qquad \lambda_t=c\,dx.
\]

Restricting the value difference to the ramified source curve
gives

\[
 S_t(u^2)-S_s(u^2,u)
    =b_0+cu^2-\tfrac23u^3.
\]

Its derivative \(2u(c-u)\) vanishes at \(u=0\). This is the
spurious critical point of the finite critical-value map.

For the convolution, (10) instead gives at \(u=x=0\)

\[
 \xi=-\tau\,\eta(c\,dx)\ne0.
\]

Thus the local sheaf-Morse group for the test covector \(dz\)
at \((0,\eta(b_0)+q_\gamma)\) vanishes. There is no interior
vertical stationary contribution there. This agrees with the
full stationary equations \(u=c,\ x=u^2\), without invoking a
comparison with the full difference generating function.

The vertical source filtration at \(x=0\) has a jump of
dimension two. Accordingly the vertical fiber of \(K_\gamma\)
has a rank-two closed jump. Replacing the Milnor coefficient
sheaf by the constant sheaf on the finite endpoint curve loses
precisely the spatial extension data needed for the preceding
microlocal cancellation.

## 7. Comparison with the existing bin projector

This comparison can be made using a single block at a time.
It requires the actual admissible complex Milnor tubes, not
only their abstract filtered vector spaces.

For one block let \(p_x:M_x\to D\subset\mathbf C\) be its proper
Milnor tube, including the boundary fibration conditions used
in the existing finite model. Retain a far-left original-real
cap

\[
 L=p_x^{-1}\bigl(D\cap\{\operatorname{Re}\zeta\le s_-\}\bigr)
\]

which has no critical points and meets every rotated imaginary
slice of the critical-value window. Put

\[
 A(r)=p_x^{-1}\bigl(D\cap\{\eta(\zeta)\le r\}\bigr).
\]

Choose the lower eta cap \(B=A(r_-)\) so that \(B\cap L\ne
\varnothing\); all critical eta heights are above \(r_-\).
For every relevant \(r\ge r_-\), the inclusion of pairs gives
an isomorphism

\[
 R\Gamma(M_x,A(r)\cup L;k)
    \xrightarrow{\sim}R\Gamma(M_x,A(r);k).
 \tag{12}
\]

To prove (12), excision identifies its obstruction with
\(R\Gamma(L,L\cap A(r);k)\). The cap is a trivial fibration over
a contractible critical-free base, and the base of \(L\cap A(r)\)
is also nonempty and contractible. Its inclusion into the cap
is a homotopy equivalence. Hence this relative cohomology is
zero. The maps in (12) are functorial in \(r\) and in the base.

At the lower end the corner union \(B\cup L\) gives canonical
isomorphisms

\[
 R\Gamma(M_x,B;k)
 \ \xleftarrow{\sim}\
 R\Gamma(M_x,B\cup L;k)
 \ \xrightarrow{\sim}\
 R\Gamma(M_x,L;k).
 \tag{13}
\]

The same argument proves both arrows are isomorphisms. Thus
(13) identifies the eta-model end with the original-real end.

Now choose a regular separator in the eta-value plane. Its
overlap strip has no critical values. Within that strip,
\(A(r)\cup L\) has a nonempty contractible base, because \(L\)
meets every slice. Relative Mayer--Vietoris therefore splits
the entire eta-height sheaf in (12) across the separator.
At the lower end, under (13), this splitting is exactly the
bin splitting of the original-real end.

Consequently the bin idempotents \(E_{b,I}\) from
[the intrinsic projector note](intrinsic_value_cut_projectors.md)
are actual endomorphisms of the eta-height input sheaves,
using the corner identification (13). They commute with all
eta sublevel maps as well as with the original-real sublevel
maps already considered there. This is a relative-cohomology
comparison for one block, not a Thom--Sebastiani assertion for
\(S_t-S_s\).

Convolution is additive and functorial. It therefore splits
into source/target bin summands \(K_{I,J,\gamma}\).
Suppose every occupied rectangle has constant nonzero sign
for \(b-a+q_\gamma\), where \(a\in I,b\in J\). At \(z=0\),
(7) is an isomorphism on a negative rectangle and zero on a
positive rectangle. Indeed this is (5) after a vertical
filtration splitting, and the resulting assertion about (7)
is independent of that temporary splitting.

It follows that the quotient (7) at zero is canonically
identified with the image of

\[
 \boxed{\qquad
 \Pi_\gamma(M)=
 \sum_{\substack{I,J\\J-I+q_\gamma<0}}
       E_{t,J}\,M\,E_{s,I}.
 \qquad}
 \tag{14}
\]

The notation in the condition means that the whole occupied
rectangle has negative differences. Refining bins does not
change (14), since all maps arise from the same
Mayer--Vietoris restrictions and the same convolution.
Internal critical-point collisions inside a bin are allowed.
At an external equality wall, (5), rather than a choice of
chamber projector, specifies the closed endpoint.

## 8. Actual comparison maps and the remaining scope

Suppose actual normalized sheaf isomorphisms on an overlap
have been supplied:

\[
 C_s:W_s\xrightarrow{\sim}W_s',\qquad
 C_t:W_t\xrightarrow{\sim}W_t'.
\]

Use \(D(C_s^{-1})\) on the source and \(C_t\) on the target,
then apply reversal, tensor product, \(Rm_!\), and the matched
period translation. This gives a canonical isomorphism

\[
 K_\gamma\xrightarrow{\sim}K_\gamma'.
 \tag{15}
\]

On its upper constant tail it is

\[
 M\longmapsto C_t\,M\,C_s^{-1}.
 \tag{16}
\]

Composition and all supplied cocycle identities are preserved
by these functors. There is no additional choice of a
two-block thimble basis in (15).

If the supplied comparisons also preserve the complex
value/cap diagrams of Section 7, they intertwine (14).
This is immediate for phase-coordinate changes and admissible
common-domain restriction comparisons. For a quadratic
stabilization one must use its actual whole-eta-sublevel Thom
comparison, and the compatible end-cap identification, rather
than a dimension count or a germwise identification of
isolated vanishing cycles. Once those single-block maps have
been supplied, (15) and its projector compatibility follow
formally.

Thus the construction supplies a full *real* difference-height
sheaf, its interior stationary-phase bound, and the bin
projector comparison in a common admissible cap model. It
uses \(P_\gamma\) only through \(\eta(P_\gamma)\); the original
real action and its lattice-gain condition remain additional
labels. It supplies neither missing single-block comparisons
between unrelated centers nor the global descent, proper
spatial boundary data, and complex-label compatibility needed
for a global action complex.
