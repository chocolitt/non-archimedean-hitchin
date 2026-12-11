# A first splitting, its Yoneda square, and the missing Koszul structure

September 2, 2026.

A framed splitting of \(\mu Q\), together with the actual global
adjunction, constructs the first coefficient lift of \(Q\). It does
not formally construct all coefficient lifts. The next obstruction
is a specific Yoneda square. A completed bar construction works if
the associated degree-one class extends to a coherent action of the
exterior algebra; that extra structure is not an additive splitting.

The later [geometric-period calculation](geometric_period_derivation_and_second_obstruction.md)
uses the enhanced natural period to sharpen the additive formulas
below: it proves \(\eta=0\) and \(r(a)=a\), and identifies the
remaining gauge term with a derivation \(\Delta\). It leaves the
\(H^2(Y,k)\) obstruction \(\kappa\) uncomputed.

## 1. The splitting produces an actual first lift

Use the global arithmetic adjunction and notation
\[
 k_Y[1]\longrightarrow A:=\mu Q\xrightarrow p k_Y,
 \qquad
 \operatorname{RHom}_N(H,Q)
       =\operatorname{RHom}_Y(\mu H,k_Y).
 \tag{1}
\]
Assume a framed splitting has been supplied. Write it as
\[
 A=L\oplus U,\qquad L=k_Y[1],\quad U=k_Y,
 \qquad q:A\to L,\quad p:A\to U.
\]
Applying the global adjunction to the lower projection gives a
distinguished class
\[
 \beta\in\operatorname{Ext}^1_N(Q,Q),
 \qquad p[1]\,\mu(\beta)=q.
 \tag{2}
\]
This uses the global adjunction, not its generally false restriction
to an open Milnor chart.

Since \(Q\) is an ordinary sheaf, (2) gives an ordinary extension
\[
             0\longrightarrow Q\xrightarrow i F_2
                           \xrightarrow j Q\longrightarrow0.
 \tag{3}
\]
Set \(t=ij\) on \(F_2\). Then \(t^2=0\), and at every stalk
\[
                 \ker t=\operatorname{im}t=i(Q).
\]
Consequently \(F_2\) is a sheaf with free \(R_2=k[t]/t^2\)-stalks,
and \(F_2/tF_2=Q\). Extensions preserve the prescribed microsupport.
Equation (2) makes the first differential of its local microlocal
complex the unit map from degree \(-1\) to degree zero. Thus its
local coefficient model is the required
\([R_2\xrightarrow{\ t\ }R_2]\).

The first new obstruction to extending (3) to a flat \(R_3\)-sheaf
is
\[
                         \beta^2\in\operatorname{Ext}^2_N(Q,Q).
 \tag{4}
\]
Necessity follows either from the three-step coefficient filtration
of a putative \(F_3\), whose adjacent extensions are both (3), or
from the first two equations in the explicit construction below.
In particular, the global microlocal complex of this particular
\(F_2\) need not already have its standard enhanced normalization.

## 2. Exact residues and change of splitting

Relative to the chosen splitting, (2) forces the matrix
\[
                 \mu\beta=
                    \begin{pmatrix}\eta&\kappa\\1&0\end{pmatrix},
 \qquad
 \eta\in H^1(Y,k),\quad \kappa\in H^2(Y,k).
 \tag{5}
\]
Here the rows of the target are \(L[1],U[1]\). The global
adjunction identifies
\[
 \operatorname{Ext}^2_N(Q,Q)
       =H^2(Y,k)\oplus H^1(Y,k).
\]
Indeed the adjoint of \(\beta^2\) is
\(q[1]\,\mu\beta\). Therefore its exact residues are
\[
                            \beta^2\longleftrightarrow(\kappa,\eta).
 \tag{6}
\]
The local one-circle exterior algebra only sees the unit entry in
(5). It does not determine the two global classes in its upper row.

For \(a\in H^1(Y,k)\), define \(\iota(a)\) by the global adjunct
\(a p\). Changing the splitting to \(q'=q+a p\) changes the first
extension to
\[
                          \beta'=\beta+\iota(a).
\]
Adjunction gives \(\iota(a)^2=\iota(a^2)\), but does not imply
that \(\iota(a)\) commutes with \(\beta\). Write
\[
 \mu\iota(a)=
   \begin{pmatrix}r(a)&s(a)\\0&a\end{pmatrix},
 \qquad r(a)\in H^1(Y,k),\quad s(a)\in H^2(Y,k).
 \tag{7}
\]
The lower row is forced by adjunction; the upper row requires the
multiplicative structure. In characteristic two,
\[
 \beta'^2=\beta^2+[\beta,\iota(a)]+\iota(a^2).
 \tag{8}
\]
In the **old** splitting its residues are
\[
         (\kappa+s(a)+a^2,\quad\eta+r(a)+a).
 \tag{9}
\]
Changing the coordinates of (5) to the **new** splitting gives
\[
 \boxed{
 \eta'=\eta+r(a)+a,\qquad
 \kappa'=\kappa+s(a)+(\eta+r(a))a.}
 \tag{10}
\]
These formulas follow by conjugating the shifted matrix by
\(\left(\begin{smallmatrix}1&a\\0&1\end{smallmatrix}\right)\);
they do not assume an algebra model for the spectral problem.

If an additional comparison proves
\(\mu\iota(a)=a\,\mathrm{id}_A\), then \(r(a)=a,s(a)=0\).
In this case
\[
                    \eta'=\eta,\qquad
                    \kappa'=\kappa+\eta a+a^2.
 \tag{11}
\]
Thus if also \(\eta=0\), the adjustable part is exactly
\(a^2=\operatorname{Sq}^1(a)\). A square-zero first extension
exists among these splittings precisely when \(\kappa\) can be
cancelled by those squares. The \(H^1\)-residue is then invariant.

There is a justified class of such central gauges in the actual
spectral problem: if \(a\) is pulled back from \(H^1(N,k)\), tensoring
by the corresponding ambient extension gives a central action on
\(Q\), and microlocalization gives \(a\,\mathrm{id}_A\). The
global adjunction identifies this action with \(\iota(a)\).
Extending that statement to arbitrary \(H^1(Y,k)\) requires an
additional module-linearity or multiplicative comparison.

No result currently established for the arithmetic \(Q\) computes
\(\eta,\kappa,r,s\) in (5)--(7). In particular, we have not shown
that its \(\beta^2\) vanishes, that \(\eta=0\), or that all gauges
act by squares alone. Nor have we identified \(\kappa\) with the
half of an integral Chern class. Such an identification would use
information beyond the stated additive microlocal triangle.

## 3. A unique first splitting with no full lift

Here is a countermodel to an inference from just the adjunction,
the split triangle, and local circle models. It is a topological
model, not an example of the original holomorphic spectral data.

Let
\[
                 p:E=\mathbf{RP}^3\longrightarrow Y=S^2
\]
be the oriented circle bundle of Euler class two. It can be
constructed by quotienting the Hopf bundle by the order-two
subgroup of its circle fibers. The fiber generates
\(\pi_1(E)=\mathbf Z/2\). Put
\[
                  Q=k_E,\qquad \mu=Rp_*[1],\qquad G=p^{-1}.
\]
Relative Poincare duality gives \(p^!=p^{-1}[1]\), so the exact
global adjunction is
\[
 \operatorname{RHom}_E(H,Q)
       =\operatorname{RHom}_Y(Rp_*H[1],k_Y).
 \tag{12}
\]
The Gysin triangle is
\[
       k_Y[1]\longrightarrow\mu Q\longrightarrow k_Y
                \xrightarrow{e\bmod2}k_Y[2].
 \tag{13}
\]
It splits, and the framed splitting is unique because
\(H^1(S^2,k)=0\). For the circle-bundle and cohomology facts see
[Hatcher, §4.D and Theorem 3.19](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf).

Nevertheless, no ordinary finite-free \(B=k[[t]]\)-lattice \(F\)
can have both \(F/tF=Q\) and \(\mu_BF=k_Y\). Indeed such a
constructible lattice would be a rank-one \(B\)-local system:
its generization maps reduce to the isomorphisms of the constant
sheaf \(Q\), and are therefore units. If \(v\) denotes fiber
monodromy, then
\[
                  \mu_BF|_y=[B\xrightarrow{v-1}B]
                         \quad\text{in degrees }(-1,0).
\]
The required microstalk forces \(v-1=t\cdot\text{unit}\). But the
fiber has order two in \(\pi_1(E)\), whereas
\[
                         (1+t c)^2=1+t^2c^2\ne1
                          \quad(c\in B^\times).
\]
This is impossible.

The first extension is completely explicit: the generator has
monodromy \(1+t\) over \(R_2\). Every putative lift to \(R_3\)
has monodromy \(1+t+b t^2\), whose square is \(1+t^2\ne1\).
Equivalently,
\[
 \operatorname{Ext}^*_E(Q,Q)=H^*(\mathbf{RP}^3;k)
                       =k[u]/(u^4),\qquad |u|=1,
\]
and the unique class (2) is \(u\), with \(u^2\ne0\).
The obstruction is thus forced by the unique initialization, not
by selecting a bad lower-order torsor.

The multiplicative failure also has a direct sheaf-algebra form.
The additive splitting of \(Rp_*k_E\) cannot be promoted to an
algebra retraction onto \(k_Y\). Such a retraction would send
\(u\) to zero, since \(H^1(Y,k)=0\), while it must send
\(u^2=p^*a\) to the nonzero generator \(a\in H^2(Y,k)\).
This contradicts multiplicativity. Dually, the additive section
of \(\mu Q\to k_Y\) lacks the corresponding coherent coalgebra
structure.

Even a bare period triangle is insufficient to distinguish this
model. On locally constant objects, pulling the bundle back along
itself gives \(E\times_YE=E\times S^1\). The two-cell circle
cochain calculation gives the natural triangle
\[
           \operatorname{Cone}(T-1:H\to H)
                          \simeq p^{-1}Rp_*H[1]=G\mu H,
\]
where \(T\) is fiber monodromy. On ordinary local systems here
\(T^2=1\); the period parameter is not a flat formal variable.

There are analogous higher examples. For the circle bundle of
Euler class four, the first splitting is again unique. The
monodromy \(1+t\) gives lifts through \(R_4\), but no lift to
\(R_5\), since every possible monodromy has fourth power
\(1+t^4\bmod t^5\). Thus the Yoneda square can vanish and a later
coherence still fail. No particular higher Massey-product formula
is needed for this conclusion.

## 4. The precise coherent datum and an explicit construction

Here is a sufficient datum that makes the completed Koszul
construction concrete. Work in one finite cellular dg model for
the constructible category, and choose a finite projective complex
\(P^\bullet\) representing \(Q\). Its stalk complexes are bounded
and finite dimensional. Put
\(\mathcal E=\operatorname{End}^\bullet(P^\bullet)\), computing
the actual derived endomorphisms of \(Q\).

Choose degree-one endomorphisms \(a_n\in\mathcal E^1\), with
\([a_1]=\beta\), satisfying
\[
              d a_n+\sum_{i+j=n}a_i a_j=0
                              \qquad(n\ge1).
 \tag{14}
\]
The first equations are \(d a_1=0\) and
\(d a_2+a_1^2=0\). These are exactly the equations for a strictly
unital \(A_\infty\)-morphism
\[
                   k[\epsilon]/(\epsilon^2)
                          \longrightarrow\mathcal E,
                   \qquad |\epsilon|=1,
\]
whose \(n\)-th component on \(\epsilon^{\otimes n}\) is \(a_n\).
They are the required coherent exterior-algebra action, not just
the specification of its first cohomology class.

Define the completed twisted complex
\[
       \mathcal F=
       \left(P^\bullet[[t]],\ d_P+\sum_{n\ge1}t^n a_n\right).
 \tag{15}
\]
Equation (14) makes its differential square to zero. This is the
explicit completed bar/Koszul complex; all coefficients of its
differential are specified by (14).

It has the required ordinary stalks. Modulo \(t^n\), reduction
of its stalk complex modulo \(t\) has cohomology only in degree
zero, equal to \(Q_x\). Cancelling the differential entries that
are units over the local ring \(R_n\) leaves a minimal free
complex. Its reduction has zero differential, so it has terms
only in degree zero, of rank \(\dim_kQ_x\). Thus every finite
quotient of (15) is an ordinary sheaf with free \(R_n\)-stalks.
The same finite cellular model makes the inverse limit ordinary,
with free \(B\)-stalks and reduction \(Q\).

Its finite quotients are iterated extensions of \(Q\), so their
microsupport stays in the prescribed locus. For the completed
object the same assertion follows from the finite local Morse
complex and derived Nakayama. Microlocally, the minimal complex
has two free terms in degrees \(-1,0\); (2) makes its differential
\(t\) times a unit. Hence
\[
                            \mu_B\mathcal F=k_Y.
\]
The prescribed grading is used here; a rank-one ordinary
\(\mathbf F_2\)-local system has no nontrivial scalar monodromy.
After inverting \(t\), the microlocal object vanishes, so the
localized sheaf is a \(k((t))\)-local system. Thus (15) gives an
actual ordinary lattice realization once the coherent datum (14)
has been supplied.

The formal parameter in (15) can be normalized to the exact
geometric period. This uses the actual spectral period
endomorphism, not merely the additive adjunction. Let
\(T=T_{\mathcal F}\) be continuation through one full circle.
It is natural, commutes with the scalar \(t\)-action, and is zero
on \(Q=\mathcal F/t\mathcal F\). Since \(\mathcal F\) is
\(t\)-torsion-free, it factors uniquely as
\[
                              T=tM
 \tag{16}
\]
for a \(B\)-linear sheaf endomorphism \(M\).

The first extension supplied by (15) has class \(\beta\) and
edge \(e(\beta)=1\). The ordinary circle-quiver calculation
in §2 of [the periodic completion note](periodic_lattice_completion_and_gluing.md)
therefore gives \(T_{\mathcal F/t^2}=ij=t\). More explicitly,
naturality factors this period as \(i d j\), with
\(d\in\operatorname{End}(Q)=H^0(Y,k)\); the coefficient at a
regular front is \(e(\beta)\), so \(d=1\). Thus
\[
                        M\bmod t=\mathrm{id}_Q.
 \tag{17}
\]
Nakayama's lemma at each finite-free stalk makes \(M\) an
automorphism. It follows that
\[
                  T^n\mathcal F=t^n\mathcal F
                              \qquad(n\ge0).
 \tag{18}
\]

Define a new scalar ring \(B_{\mathrm{geom}}=k[[\tau]]\) by
letting \(\tau\) act as \(T\). The series converge because (18)
identifies the two complete filtrations. Each stalk is again
free of rank \(r\): lift a basis of
\(\mathcal F_x/T\mathcal F_x=Q_x\), use successive
approximation for surjectivity of
\(k[[\tau]]^r\to\mathcal F_x\), and use \(T\)-injectivity and
separatedness for injectivity. This argument permits a
nonscalar matrix \(M\). The fixed finite cellular model makes
these actions and limits compatible with all restriction maps.

Inverting \(T\) or \(t\) gives the same underlying localized
sheaf; its new coefficient field is \(k((\tau))\). In the
universal-cover trivialization by ambient circle transport, its
lattices now satisfy exactly
\(\mathcal F_{s+1}=\tau\mathcal F_s\); the parallel-transport
circle monodromy is \(\tau^{-1}\). Thus renaming \(\tau\) as
\(t\) recovers the prescribed period convention without any
extra lifting condition.

This construction isolates the remaining issue for the arithmetic
problem. A splitting supplies \(a_1\), but neither (1) nor the
local circle model supplies \(a_2,a_3,\ldots\). Computing the
actual multiplicative maps in (5)--(7), and then their higher
coherences, is necessary before claiming that a good first
splitting produces a full tower.
