# Angular localization of a descent defect: the exact extra condition

September 2, 2026.

Preferred Milnor chamber frames give an explicit aligned representative
of a central descent defect when they trivialize the CURRENT lower-order
descent data off the alignment diagram. Uniform positive gain alone
does not imply this at later orders. A connected quartic Milnor model
over a disc times an elliptic curve gives an actual higher obstruction
for which all cap comparisons are present and every relevant action
is strictly off the chosen ray.

Section 7 gives a simpler compact projective rank-one example
on an Enriques surface, with a scalar Bockstein obstruction.

The countermodel concerns a specified lower-order descent datum.
Its underlying untwisted Milnor sheaf is already global; it does not
obstruct the existence of a quantization.

## 1. The central extension calculation

Work at one additive central layer
\[
 C_n=G^n/G^{n+1}.
\]
All comparisons are actual maps of the supplied local models.
Degree-zero changes of sheet or block frames act by the specified
transport \(\rho\); positive changes act trivially on \(C_n\).

On a fine chamber \(C\), let
\[
 B_{i,C}:M_C\longrightarrow F_i|_C,\qquad
 h_{ij,C}=B_{i,C}B_{j,C}^{-1}
\]
be the preferred cohomological graph frames and comparisons. They
satisfy their cocycle equality exactly. Write the actual lifted
comparison in these frames as
\[
 U_{ij,C}=B_{i,C}^{-1}g_{ij}B_{j,C}.                       \tag{1}
\]
The positive comparison estimate says \(U_{ij,C}\in G^1\).
Flatness at the preceding stage says that its image \(\bar U\)
in \(G^1/G^n\) is a cocycle.

Choose any specified lift \(s\) of this lower-order cochain and write,
at the next stage,
\[
 U_{ij}= (1+a_{ij})s(\bar U_{ij}),\qquad a_{ij}\in C_n.
\]
The defect has the exact form
\[
 c_{ijk}
  =a_{ij}+\rho_{ij}a_{jk}-a_{ik}
       +\kappa(\bar U_{ij},\bar U_{jk}),                 \tag{2}
\]
where
\[
 \kappa(\bar U_{ij},\bar U_{jk})
 =s(\bar U_{ij})s(\bar U_{jk})
                     s(\bar U_{ik})^{-1}\in C_n.        \tag{3}
\]
Thus the preferred chamber frames do not, by themselves, provide
a Čech primitive for the current defect. They identify the ordinary
lower-order cocycle whose lifting obstruction is (3).

For example, with the \(t\)-adic filtration, let
\(U_{ij}=1+tA_{ij}+t^2D_{ij}\) and \(\delta A=0\). Then
\[
 c^{(2)}_{ijk}
   =D_{ij}+D_{jk}-D_{ik}+A_{ij}A_{jk}.                   \tag{4}
\]
The last term is an actual nonlinear contribution. Angular
factorization is not a group homomorphism and does not erase it.

## 2. The positive relative statement, including chart seams

Let \(D\) be the finite alignment diagram and \(O=X\setminus D\).
A sufficient stronger input is an actual reference cocycle
\(r_{ij}\) on \(O\) lifting the specified lower-order descent data.
In particular one can use the preferred comparison \(h_{ij,C}\)
if
\[
 g_{ij}h_{ij,C}^{-1}\in G^n
 \quad\text{or equivalently}\quad
 g_{ij}h_{ij,C}^{-1}-1\in I_{n\epsilon}.                 \tag{5}
\]
at the CURRENT order, rather than merely in \(G^1\).
To obtain actual collar maps, the corresponding uniform
whole-neighborhood estimate and supplied collar lifts are retained.

The genuine comparison
\[
 u_{ij}=[g_{ij}r_{ij}^{-1}]\in C_n|_O
\]
then satisfies
\[
 \delta_\rho u=c|_O.                                    \tag{6}
\]
Consequently \((c,u)\) is an explicit cocycle in the relative
Čech complex
\[
 \operatorname{Cone}
 \left(\check C^\bullet(X,C_n)
        \longrightarrow\check C^\bullet(O,C_n)\right)[-1].
 \tag{7}
\]
Its image in \(H^2(X,C_n)\) is the original defect class.
This is a class supported on the alignment diagram, not the
image of \(c\) under the same-degree quotient \(C_n\to A_n\).

The seam calculation can be written explicitly when the references
are the preferred frames. Across a wall, use
\[
 S_i=B_{i,+}^{-1}B_{i,-}.
\]
The same actual map \(g_{ij}\) satisfies
\[
 U_{ij,+}=S_iU_{ij,-}S_j^{-1}.                            \tag{8}
\]
Under (5), the ratio \(S_iS_j^{-1}\) is identity below the current
layer. The induced transports of \(S_i\) and \(S_j\) on \(C_n\)
therefore agree; call this transport \(\rho_W\).
Taking the current term of (8) gives
\[
 \boxed{
 v_{ij,W}:=u_{ij,+}-\rho_Wu_{ij,-}
       =[S_iS_j^{-1}-1]\in C_n.
 }                                                       \tag{9}
\]
For a regular Stokes wall this is its aligned root coefficient.
For a multiple wall it is the corresponding whole packet
coefficient, with the supplied common-refinement identifications.
Both Stokes factors are needed.

Equation (9) records a chart seam meeting the wall. Its Čech
boundary is
\[
 \delta_\rho v
       =c_+-\rho_Wc_-=0,                                \tag{10}
\]
because \(c\) is the defect of actual maps and thus is a section
of the descended coefficient sheaf. The sum of the transported
jumps around a finite joint also vanishes: it is the jump of a
single chamber cochain \(u\). These are the seam and joint terms
that must be retained in the carrier cycle.

Here is a precise resolution version. At a smooth separating wall
where \(C_n\) is a local system, let \(j_\pm\) denote its two sides.
There is the exact sequence
\[
 0\longrightarrow C_n
 \longrightarrow j_{-*}C_n|_{O_-}\oplus j_{+*}C_n|_{O_+}
 \xrightarrow{\text{difference}} i_*C_n|_D
 \longrightarrow0.                                    \tag{11}
\]
The two one-sided restrictions of \(u\) are an actual Čech
one-cochain in the middle term. Equation (6) says its coboundary
is \(c\). Its jump \(v\) is a Čech one-cocycle on the wall, and
the connecting homomorphism of (11) carries \([v]\) to \([c]\).
This is the concrete degree shift from the wall coefficient data
to the ordinary gerbe class.

For a supplied finite packet resolution
\[
 0\to C_n\to R^0\xrightarrow{\partial}R^1
                          \xrightarrow{\partial}R^2\to\cdots
\]
the same calculation is
\[
 \delta u=c,\qquad v=\partial u,\qquad
 \delta v=0,\qquad\partial v=0.                          \tag{12}
\]
In the total Čech/cellular complex, \(c\) and \(v\) differ by
the coboundary of \(u\). The cells of \(R^1\) include the wall
seams, and \(R^2\) records their joint relations. A scalar
normal crossing gives the familiar local incidence complex
\(0\to k\to k^4\to k^4\to k\to0\).

For a general constructible gain layer, (11) is not asserted
without its local-system hypothesis. Its replacement must be
the actual finite packet/cap resolution, including its threshold
and branch restrictions. Nor is an arbitrary off-ray section
being lifted to a wall-collar matrix: those lifts are part of
the comparison input in (5).

At the first positive layer, (5) is precisely the known positive
comparison estimate. At a later layer, (5), or the reference
cocycle \(r\), is additional information about the chosen
lower-order object.

On a supplied finite action-calibrated summand, the actual cap
projections split a chamber cochain as
\[
 u_{ij,C}=P^-_C u_{ij,C}+P^+_C u_{ij,C}
 \quad\hbox{off the alignment diagram}.                 \tag{12a}
\]
At a simple root wall, its two one-sided values give the two
extensions in (11); their difference is (9). This is the
rootwise cap description of the seam coefficient. Extension
of these one-sided values through a general packet must use
the actual cap/refinement maps. A cochain defined only on
the complement of the union of all walls is not automatically
a section of every mode-specific one-sided quotient.

## 3. A connected actual Milnor countermodel

Let \(E\) be an elliptic curve and
\[
 U=D_x\times E.
\]
Use the quartic generating family
\[
 S(x,w)=xw-w^4/4.
\]
Its critical locus is
\[
 x=w^3,\qquad
 S|_{\mathrm{Crit}(S)}=\frac34w^4,\qquad
 \lambda=w\,dx=d\left(\frac34w^4\right).
 \tag{13}
\]
Thus the spectral Lagrangian
\(\{x=w^3,\ \xi_x=w,\ \xi_E=0\}\) is smooth, connected,
and finite of degree three over \(U\), including the ramification
at \(x=0\). Its real periods are zero and hence integral.
A product with \(E\) does not alter its Milnor calculation.

The quartic value map is finite and proper. Its normalized value
sheaf is the actual quotient of its rank-four fiber sheaf by the
diagonal constant sheaf. The finite original-real Milnor sheaf
has bottom cohomology
\[
 V=k^3,\qquad k=\mathbf F_2.
\]
Use the resulting global periodic lattice model \(F\) on
\(U\times S^1\). On every chart of a finite good cover of \(U\)
take its restriction \(F_i=F|_{U_i}\). All preferred chamber
frames come from the SAME ancestor. Therefore
\[
 h_{ij,C}=1
\]
and every actual cap comparison and refinement is present.

Shrink \(D\) so that all critical values have absolute value
less than \(0.01\). If a coefficient \(t^\ell M\) is tested
against a real gain \(a\), the full/zero Milnor tails show:

* it is allowed for every matrix \(M\) when \(\ell-a>0.02\);
* it is forced to be zero when \(a-\ell>0.02\).

For the second assertion choose a height where the source
finite sheaf is all of \(V\) and the translated target finite
sheaf is zero. These tests are uniform and remain valid at
the ramified fiber. It follows that the actual map ideals are
\[
 I_{0.9}=t\,\operatorname{End}(V)[[t]],\quad
 I_{1.8}=t^2\,\operatorname{End}(V)[[t]],\quad
 I_{2.7}=t^3\,\operatorname{End}(V)[[t]].                 \tag{14}
\]
In particular the current layer
\[
 C_2=I_{1.8}/I_{2.7}
           =\underline{\operatorname{Mat}_3(k)}
 \tag{15}
\]
is a constant ordinary sheaf on \(U\).

Choose independent classes
\(\alpha,\beta\in H^1(E,k)\) with
\(\alpha\smile\beta\ne0\).
Represent them by Čech cocycles on a finite good cover, and
pull that cover back to \(U\). On increasingly indexed pairs put
\[
 g_{ij}
 =1+t(\alpha_{ij}E_{12}+\beta_{ij}E_{23});
 \tag{16}
\]
use the actual inverse on a reversed edge.

These are genuine lattice automorphisms. Their differences
from the preferred comparisons have uniform gain at least
\(0.9\); their inverses are finite polynomials because the
matrices are strictly upper triangular. They are normalized
on the active microstalks: near each active front, the term
\(tA\) lands in a constant finite-model tail, so its induced
microstalk map is zero. Their adjoint action on (15) is
the identity, so all the central-layer cap comparisons descend
exactly.

The first-order comparisons are flat:
\(g_{ij}g_{jk}g_{ik}^{-1}=1\bmod t^2\).
At the next order, direct multiplication gives
\[
 c_{ijk}
   =t^2\alpha_{ij}\beta_{jk}E_{13}\bmod t^3.
\]
Hence the actual obstruction is
\[
 \boxed{
 [c_2]=(\alpha\smile\beta)E_{13}
             \ne0\quad\hbox{in }H^2(U,C_2).
 }                                                       \tag{17}
\]
The constant \(E_{13}\)-coordinate detects it, even if corrections
in all the other matrix entries are allowed.

Equivalently the two elliptic generators have monodromies
\(1+tE_{12}\) and \(1+tE_{23}\) modulo \(t^2\). Any lifts to
the next order have commutator
\[
 1+t^2E_{13}\pmod{t^3},
\]
independent of the second-order corrections. They cannot be
the commuting monodromies required by \(\pi_1(E)\).
This verifies the actual obstruction without relying only
on a dimension count.

## 4. All the relevant action is off the ray

Include the circle's integer shifts in the action-label group,
so here \(\Gamma=\mathbf Z\). Choose \(\theta=\pi/4\).
This line misses every nonzero element of \(\Gamma\).

For every critical pair and for \(m=1,2\),
\[
 \eta(m+c_i-c_j)
       =-\frac{m}{\sqrt2}+\eta(c_i-c_j)<0,               \tag{18}
\]
by the small critical-value bound. These are the full calibrated
actions of the coefficients in (16)--(17). The primitive in
(13) is global on the connected local spectral cover, so
the relative actions \(c_i-c_j\) are actual relative-path
integrals; the integer shift is the specified circle lift.

Thus every relevant root is strictly on the negative side,
including near ramification. On \(C_2\) the negative cap
projection is the identity, the positive projection is zero,
and the aligned coefficient sheaf is
\[
 A_2=0,\qquad K_2=C_2.                                  \tag{19}
\]
There are no Stokes jumps to record for these labels.
Negative/positive factorization simply leaves the entire
comparison in the negative factor. It does not remove
the nonzero defect (17).

In the notation of (2), this example has a nontrivial
\(\kappa\) entirely off the ray. Preferred frames exist,
all their cap comparisons are actual, and the specified
positive estimate holds; there is nevertheless no off-ray
reference lift of this chosen lower-order cocycle.

The base here is a disc times a compact elliptic curve.
One may restrict to a compact closed disc with its analytic
collar if a finite compact cellulation is desired. This is
a countermodel to a conclusion from the stated local cap
and comparison data. It is not presented as compact
projective spectral data with the original arithmetic
representation.

Even if the primary branch locus and all primary Stokes rays
are added to the diagram, (17) remains nonzero on every
nonempty sufficiently small Morse chamber times \(E\).
The obstruction is therefore not made supported on the
diagram by that enlargement.

## 5. The initialization invariant that excludes this countermodel

The two off-ray kernel sheaves, or their one-sided direct-image
extensions, need not be Čech-acyclic. Preferred chamber frames
identify a reference model; they do not trivialize every
positive torsor over that model. Equations (16)--(19) verify
this distinction with actual Milnor sheaves and an actual
nonzero descent defect.

The induction must retain a specified identification of the
current truncated object on the off-alignment regions with
an HONEST reference object there, compatible with the
identifications at all preceding truncations. The preferred
graph object is one such reference wherever its actual
chamber comparisons are defined. A statement that the
current curvature vanishes on those regions is weaker.

With that identification, choose the chart frames so that
the current discrepancy satisfies (5). At the next order
retain the relative cocycle \((c,u)\), not only \(c\).
A relative repair consists of genuine cochains \(b\) on
the whole cover and \(a\) on the off-alignment cover with
\[
 \delta b=c,\qquad b|_O-u=\delta a.                     \tag{20}
\]
Changing the lifted comparisons by \(1-b\) kills the
curvature. The cochain \(a\) updates the specified
off-alignment frames so that the neutralization is retained
at the new order. Equation (20) is exactly the assertion
that \((c,u)\) is the coboundary of \((b,a)\) in (7).

This condition removes off-ray \(H^1\) torsors even when
the current curvature is zero. In the countermodel,
\[
 c_1=0,\qquad
 u_{ij}^{(1)}=\alpha_{ij}E_{12}+\beta_{ij}E_{23}.
\]
At order one the honest reference is the original global
Milnor sheaf. Taking \(b=u^{(1)}\), \(a=0\) removes this
torsor without changing flatness. Leaving it in place is
precisely what produces the obstruction at order two.

Thus the needed data can be expressed as:

* the current-order estimate (5), with its uniform actual
  collar realizations;
* an actual off-ray lift \(r\) of the specified lower-order
  transition cocycle, giving the cochain (6);
* a construction of mode-specific off-ray cap cochains for
  the chosen initialization, carried compatibly through
  every repair by (20).

Given such data, (7)--(12) produce the aligned representative
and retain the seam terms. The weaker estimate
\(g_{ij}h_{ij,C}^{-1}-1\in I_\epsilon\) alone does not supply
them at every order. Vanishing of \(H^2(X,A_n)\) is not a
substitute for this comparison.

## 6. The exact chain map for two cap quotients

Suppose the actual cap construction supplies strict sign
subsheaves \(C^-_n,C^+_n\subset C_n\), with zero
intersection and sum \(K_n\). Set
\[
 E_+=C_n/C^-_n,\qquad E_-=C_n/C^+_n.
\]
There is the elementary exact sequence
\[
 0\longrightarrow C_n\xrightarrow{j}E_+\oplus E_-
          \xrightarrow{p}A_n\longrightarrow0,          \tag{21}
\]
where \(j\) is the diagonal quotient map and \(p\) is
the difference modulo \(K_n\). Its relative complex
\(\operatorname{Cone}(j)[-1]\) is \(A_n[-1]\).

The mode-specific form of the neutralization data is a
pair of ACTUAL Čech one-cochains
\(\beta_\pm\) in \(E_\pm\) satisfying
\[
 \delta(\beta_+,\beta_-)=j(c).                          \tag{22}
\]
Then
\[
 v=p(\beta_+,\beta_-),\qquad\delta v=0,                \tag{23}
\]
and the connecting homomorphism
\(H^1(X,A_n)\to H^2(X,C_n)\) sends \([v]\) to the
ACTUAL class \([c]\). This is a cochain construction of
an aligned representative, with its necessary degree shift.
It does not assume that \(H^2(X,A_n)\) detects \([c]\).

It also gives a checkable correction formula. Suppose
\(v=\delta d\), and supply a genuine local lift
\(\widetilde d\) of \(d\) to \(E_+\oplus E_-\).
Then
\[
 j(b)=(\beta_+,\beta_-)-\delta\widetilde d              \tag{24}
\]
defines a unique \(C_n\)-valued one-cochain, and
\(\delta b=c\). The equation simultaneously updates
the two cap neutralizations. The lift in (24) must
actually be provided on the working cover, or obtained
by an explicit refinement; sheaf-surjectivity alone
does not imply surjectivity on a fixed overlap's sections.

Equations (22), rather than existence of (21), are the
substantive input. In the countermodel one side of (21)
is simply the whole constant \(C_2\), and (22) would
assert that the nonzero class (17) is a coboundary.
No negative/positive factorization provides those
cochains for that initialized lower-order object.


## 7. A compact projective rank-one countermodel

The same initialization issue already occurs for a zero section over
a compact projective surface. Let \(X\) be a complex Enriques surface.
It is projective and has
\[
 \pi_1(X)=\mathbf Z/2;
\]
see [Oguiso--Schröer, §2, Proposition 2.4 and Corollary 2.7](https://www.math.uni-duesseldorf.de/~schroeer/publications_pdf/enriques_manifolds.pdf#page=6).
Take \(Y=X\) to be the zero section of \(T^*X\), with circle
primitive \(f=0\); here \(\omega_{Y/X}\) is trivial.
Its standard global rank-one periodic lattice
has, on the real height cover,
\[
 F_s=t^{\lfloor s\rfloor+1}B,\qquad B=\mathbf F_2[[t]].
\]
The period identification is multiplication by \(t\).
Every scalar unit preserves \(F\), and a unit congruent to \(1\)
modulo \(t\) induces the identity on its microstalk.

Let \(\alpha\) generate \(H^1(X,\mathbf F_2)\). On a finite good
cover choose its binary Čech cocycle and, on increasingly indexed
pairs, take the ACTUAL comparisons
\[
 g_{ij}=1+t\alpha_{ij};
\]
use inverses on reversed edges. All preferred comparisons are
\(h_{ij,C}=1\). For this constant-phase rank-one model,
\[
 I_a=t^{\lceil a\rceil}B,
 \qquad C_2=I_{1.8}/I_{2.7}
             =t^2B/t^3B=\underline{\mathbf F_2}.
 \tag{25}
\]
The first-order comparisons are flat. Their next defect is
\[
 g_{ij}g_{jk}g_{ik}^{-1}
       =1+t^2\alpha_{ij}\alpha_{jk}\pmod{t^3},
 \qquad [c_2]=\alpha\smile\alpha.                         \tag{26}
\]

This square is nonzero. In the coefficient sequence
\[
 0\longrightarrow\mathbf F_2
 \xrightarrow{\,1\mapsto2\,}\mathbf Z/4
 \longrightarrow\mathbf F_2\longrightarrow0,
\]
the map
\[
 H^1(X,\mathbf Z/4)\longrightarrow H^1(X,\mathbf F_2)
\]
is zero: a homomorphism \(\mathbf Z/2\to\mathbf Z/4\) sends
its generator to \(0\) or \(2\), both of which reduce to zero.
The connecting Bockstein is therefore injective on
\(H^1(X,\mathbf F_2)\). Lifting the binary cocycle to \(0,1\)
in \(\mathbf Z/4\), its integer coboundary divided by two
is exactly \(\alpha_{ij}\alpha_{jk}\). Thus
\[
 \boxed{\alpha\smile\alpha\ne0.}                         \tag{27}
\]

Equivalently, \(1+t\) modulo \(t^2\) is the prescribed
monodromy of the order-two fundamental-group generator.
Every possible scalar lift has the form
\(1+t+b t^2\) modulo \(t^3\), and in characteristic two
\[
 (1+t+b t^2)^2=1+t^2\ne1\pmod{t^3}.                     \tag{28}
\]
Consequently the specified first-order torsor has no
next-order lift. This is the scalar characteristic-two
Bockstein obstruction. Unlike (17), it uses no matrix
commutator: the truncated unit group itself is the
non-split extension
\[
 (1+tB)/(1+t^3B)\simeq\mathbf Z/4
\]
of the first-order unit group \(\mathbf Z/2\).

Here \(\Gamma=\mathbf Z\), supplied by the circle shifts.
For \(\theta=\pi/4\), the current action is \(2\), with
\(\eta(2)=-\sqrt2\). Hence again
\[
 A_2=0,\qquad K_2=C_2,
\]
although (26) is a nonzero ACTUAL descent obstruction.
All local models, normalized comparisons, and cap diagrams
exist on compact projective data.

The untwisted global \(F\) remains a quantization. The
off-ray neutralization invariant chooses to remove
\(u_1=\alpha\) at the first step, even though \(c_1=0\);
then (26) never arises. Thus the example strengthens the
need for that invariant, rather than challenging
quantization existence. The quartic example above retains
the complementary feature of nontrivial ramification.
