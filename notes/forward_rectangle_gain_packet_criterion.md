# A forward rectangle for the actual aligned gain packet

September 2, 2026.

For two separated whole Milnor blocks, a rectangle with its full
forward collar removed satisfies the missing boundary criterion in
[the phase-exchange audit](proper_phase_exchange_and_action_caps_audit.md).
The proof uses the actual difference-value complex and a uniform
estimate on its critical values. It permits arbitrary ramification
inside either block and does not use a difference-phase
Thom--Sebastiani identification or a new generating family.

## 1. The supplied local data

Fix \(\cos\theta>0\), and write
\[
 h(z)=\operatorname{Re}z,
 \qquad \eta(z)=\operatorname{Im}(e^{-i\theta}z).
\]
Use base coordinates \((w,y)\in\mathbf C\times\mathbf C\), with
\(w=u+iv\). The two whole source blocks determine a finite proper
pair space \(q:P\to U\) and a holomorphic difference action \(Z\)
on it, with the chosen connector included. We assume its central
fiber is one central pair, or finitely many pairs with the same
central action \(z_0\), and
\[
 \eta(z_0)=0,
 \qquad
 dZ=b_1\,dw+b_2\,dy,
 \qquad
 b_1=e^{i\theta}\beta,
 \qquad |\beta-1|\le\varepsilon<\tfrac18.
 \tag{1}
\]
The equality of differentials is on the actual pair space. The
adapted coordinate is available at a separated pair because the
difference of its ambient spectral covectors is nonzero.

Retain the actual difference-value object \(C=C_{\rm diff}\), its
regular value collars, and its specified end and cap maps. Its
previously proved bound is
\[
 SS(C)\setminus0\subset
 \left\{(w,y,z;-\ell(b_1dw+b_2dy),\ell):
          z=Z(p),\quad \ell\in(\mathbf C_{\mathbf R})^*\setminus0
 \right\}.
 \tag{2}
\]
On the two distant ends of the chosen value line, \(C\) is a finite
local-system complex in the base parameters.

Let
\[
 i(w,y,a)=\left(w,y,\frac{ae^{i\theta}}{\cos\theta}\right),
 \qquad F=i^{-1}C.
\]
The line restriction is noncharacteristic: a nonzero value
functional vanishing on its tangent line still has nonzero
composition with the invertible complex-linear map \(b_1dw\).
The actual aligned gain sheaf is
\[
 \mathscr B=\mathsf L P_{\mathbf R}(F),
 \quad
 P_{\mathbf R}(F)=\operatorname{Cone}(p^{-1}Rp_*F\to F),
 \quad
 \mathsf L(F)=F*_{\mathbf R}k_{[0,\infty)}.
 \tag{3}
\]
This is the equality with \(\operatorname{im}(\mathscr I\to\mathscr A)\)
proved in [the packet microsupport note](aligned_gain_packet_microsupport.md).
In particular all original normalization terms in (3) are retained.

## 2. A value estimate valid on every ramified branch

Choose \(R>0\) so the square \(|u|,|v|\le R\) lies inside a fixed
finite representative of \(q\). Shrink the \(y\)-neighborhood so
that every point \(p_0\) over \((0,y)\) satisfies
\[
                         |Z(p_0)-z_0|\le\delta,
 \qquad \delta\le R/8.
 \tag{4}
\]
Properness of the finite representative gives this uniform choice.

For any \(p\) over \((w,y)\), lift the radial base segment from
\((w,y)\) to \((0,y)\) through \(p\). Such lifts exist by normalizing
the reduced curve \(q^{-1}(\{y=\text{constant}\})\). They are
piecewise Puiseux and remain in the proper representative. This
argument allows the original slice to be nonreduced. Integrating
(1) along the lift gives, for its endpoint \(p_0\),
\[
 |Z(p)-Z(p_0)-e^{i\theta}w|\le\varepsilon|w|.
\]
Consequently, uniformly over all branches,
\[
 \boxed{|Z(p)-z_0-e^{i\theta}w|
                  \le\delta+\varepsilon|w|.}
 \tag{5}
\]
This uses the proper finite map to the original base, not
differentiability of an individual ramified endpoint as a function
of that base.

On the horizontal faces \(v=\pm R\), (5) implies
\[
 |\eta Z(p)|\ge R-\delta-\varepsilon\sqrt2R>\tfrac12R.
 \tag{6}
\]
Thus no aligned critical value meets either horizontal face, at
any value of the original action parameter \(a\). The same is true
on a uniform neighborhood of these faces after a small shrink.
By (2), \(F\) is locally constant there in all its variables.

## 3. The relative packet and its boundary signs

Set
\[
 D=\{-R\le u\le R,\ -R\le v\le R\},
 \qquad
 E= D\cap\{u\ge r\},
 \qquad R/2\le r\le3R/4.
 \tag{7}
\]
The full collar \(E\) includes the entire forward face; it is not a
small cap at one point of that face. Define
\[
 \mathfrak R_{D,E}(G)=
 \operatorname{Cone}\bigl(Rp_{D*}(G|_D)
                       \to Rp_{E*}(G|_E)\bigr)[-1],
 \qquad K_{\rm all}=\mathfrak R_{D,E}(F)[1].
 \tag{8}
\]
All of the original value line and its collars are used in (8).

The exact triangle for the closed inclusion \(E\subset D\) gives
\[
 \mathfrak R_{D,E}(F)
   =Rp_*\bigl(F\otimes k_{D\setminus E}\bigr),
 \qquad
 k_{D\setminus E}
   =k_{[-R,r)}\boxtimes k_{[-R,R]}.
 \tag{9}
\]
The projection is proper on the support of this complex. Both
vertical faces of the half-open rectangle have conormals
\[
                              \nu\,du,\qquad \nu\ge0.
 \tag{10}
\]
The closed left boundary and the open right boundary give the same
sign. The horizontal faces and their corners can have other
conormals, but (6) makes \(F\) locally constant on their
neighborhoods.

The tensor product in (9) is noncharacteristic. It suffices to check
a vertical face: a covector of \(F\) opposite to a kernel conormal
would have zero \(a\)-component. In the notation of (2), this says
\(\ell(e^{i\theta})=0\). Its \(w\)-component is then a multiple of
\[
              \operatorname{Im}(\beta\,dw)
           = (\operatorname{Im}\beta)du+
                                  (\operatorname{Re}\beta)dv.
\]
Since \(\operatorname{Re}\beta>0\), it cannot be a nonzero multiple
of \(du\). At horizontal faces the assertion follows from local
constancy of \(F\).

Apply the tensor-product estimate and the proper direct-image
estimate to (9). An output covector can arise from a critical point
at a vertical face only if
\[
                  \ell(e^{i\theta}\beta\,dw)=\nu\,du,
                         \qquad \nu\ge0.
 \tag{11}
\]
As a functional of a complex number \(\zeta\), this means
\[
          \ell(e^{i\theta}\zeta)
                    =\nu\operatorname{Re}(\zeta/\beta).
\]
The output action covector is therefore
\[
 \boxed{\tau_a=
       \ell\left(\frac{e^{i\theta}}{\cos\theta}\right)
       =\frac{\nu\operatorname{Re}(1/\beta)}{\cos\theta}
       \ge0.}
 \tag{12}
\]
An interior contribution would require
\(\ell(e^{i\theta}\beta\,dw)=0\), hence \(\ell=0\), and gives no
nonzero output covector. Where \(F\) is locally constant, a kernel
conormal alone cannot give a nonzero output covector. This also
accounts for all horizontal faces and corners. We have proved
\[
                         SS(K_{\rm all})\subset\{\tau_a\ge0\}.
 \tag{13}
\]
The conclusion concerns the full sheaf on the remaining parameters
and the action line, not just its pointwise fibers.

There is also a useful uniform version. On a relatively compact
representative, \(b_2\) is bounded and
\(\operatorname{Re}(1/\beta)\) is bounded below by a positive
constant. Formula (11) then bounds the remaining parameter
covector by
\[
                         \|\xi_y\|\le C\tau_a.
 \tag{13a}
\]
Thus a covector with \(\tau_a=0\) is zero. In particular restriction
to a fixed remaining parameter is noncharacteristic; no
characteristic fiber restriction is needed in the following
one-dimensional cap argument.

## 4. The distant ends and the actual gain comparison

Outside a fixed action interval, \(F\) is an end local system in
\((w,y)\). The square \(D\), the collar \(E\), and their inclusion
are contractible. Relative cochains of that local system on
\((D,E)\) therefore vanish. Thus
\[
                K_{\rm all}=0
                    \quad\text{on both distant action ends}.
 \tag{14}
\]
These ends are uniform after shrinking the remaining parameter
neighborhood. In particular the support is proper over it.

For a constructible complex with proper action support and the sign
(13), the one-dimensional closed-cap restriction map is an
isomorphism
\[
                     \mathsf L K_{\rm all}\xrightarrow{\sim}
                     K_{\rm all}.
\]
This is the usual half-line microlocal cutoff, equivalently the
closed-cap Morse lemma with no negative action covectors. One can
check it on the noncharacteristic parameter fibers from (13a),
using proper base change and the one-dimensional closed-cap
restriction map. Taking a cap beyond the positive end then gives
\(Rp_*K_{\rm all}=0\), so
\(P_{\mathbf R}K_{\rm all}=K_{\rm all}\) canonically.

Proper base change and Fubini commute (8) with restriction to the
original value line, its whole-line normalization, and the
closed-cap transform. Using the actual regular collars, not a
constant replacement for a smaller value window, gives
\[
 \boxed{
 \mathfrak R_{D,E}(\mathscr B)[1]
   \simeq \mathsf L P_{\mathbf R}(K_{\rm all})
   \simeq K_{\rm all}.}
 \tag{15}
\]
This proves the forward-cap criterion for the original aligned gain
sheaf. No normalization or locally constant background has been
discarded in obtaining it.

## 5. The central complete packet

There is a smaller complex value neighborhood on which (15) is
continuation of a complete packet. Indeed if
\(|z-z_0|<R/8\) and \(Z(p)=z\), then (5) gives
\[
                 |w|\le\frac{R/8+\delta}{1-\varepsilon}
                         \le\frac{2R}{7}<\frac R3.
 \tag{16}
\]
All critical support over this value neighborhood is strictly
inside the square and disjoint from the forward collar.
Consider the complex-parameter family
\[
              \mathcal K=\mathfrak R_{D,E}(C)[1].
\]
Its proper direct image has no nonzero parameter covector on this
neighborhood. In the interior, (2) would require the invertible
\(w\)-component \(\ell b_1\) to vanish; on the boundary, (16) makes
\(C\) locally constant. Hence \(\mathcal K\) is a local system of
finite complexes there, and proper base change identifies its line
restriction with \(K_{\rm all}\).

Thus (15) identifies the relative cochains of the original aligned
gain sheaf with the same complete packet through all ramification
in the smaller central action window. Its concentration and rank
can be computed by the finite Morse-packet calculation in
[the local continuation note](local_action_packet_relative_continuation.md);
neither is an additional hypothesis needed for (13)--(15).

## 6. Naturality, gain bands, and uniform choices

Every map in (15) is a restriction, a proper direct image, a cone,
or the canonical closed-cap map. Consequently (15) commutes with
the supplied actual value/cap comparisons, and with compatible
restriction maps between forward pairs. It also commutes with
translation and the restriction maps in the original gain
parameter. For example, the actual map
\(T_s^{-1}\mathscr B\to\mathscr B\), \(s>0\), yields a canonical
comparison of its derived quotient with the corresponding cone
\[
                   \operatorname{Cone}
                         (T_s^{-1}K_{\rm all}\to K_{\rm all}).
\]
Relative cohomology need not preserve monomorphisms, so this last
statement is made as a derived cone, not as an assertion that the
output quotient is an ordinary vector-space quotient.

The construction is uniform over a small compact convex family of
adapted directions. If \(\delta\lambda_0\) is the central
difference covector, choose directions \(V\) satisfying
\[
                         \delta\lambda_0(V)=e^{i\theta},
\]
and use the fixed complementary line
\(W=\ker\delta\lambda_0\) to write base points as
\(x_0+y+wV\). Compactness and shrinking make (1) uniform in \(V\).
The initial slice \(w=0\) is \(x_0+y\), independent of \(V\), so
(4) is uniform too. The same square, collar range, and central
value window then work for this family. This supplies the uniform
boundary estimate needed for proper cap homotopies.

The theorem concerns the relative cohomology of one supplied
two-block object. It does not identify the original individual
stalks of \(\mathscr B\) along an arbitrarily selected root path,
and it does not supply comparisons between unrelated Milnor
centers or a global descent cocycle.
