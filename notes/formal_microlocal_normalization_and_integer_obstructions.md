# Formal microlocal normalization and integer-action obstructions

September 2, 2026.

There is a useful enhancement of the usual microstalk condition: prescribe
the **global derived microlocal object of every finite quotient**, with
its transition maps. In the scalar model this condition at order \(n\)
is equivalent to lifting the scalar local system to order \(n+1\).
It therefore detects an obstructed initialization, but does not supply
the next lift for free.

The distinction is particularly concrete for the arithmetic quotient
\(Q\): its initial enhanced normalization is a splitting of the
two-extension whose class is \(c_1(\omega_{Y/X})\bmod 2\).

## 1. Three different coefficient conditions

Put \(k=\mathbf F_2\), \(B=k[[t]]\), and \(R_n=B/t^nB\).
Normalize the microstalk of the one-jump periodic lattice to be in
degree zero. Locally its nonidentity generization is multiplication
by \(t:B\to B\), so its microstalk is

\[
\operatorname{Cone}(t:B\longrightarrow B)\simeq k.
\tag{1}
\]

Thus a desired periodic \(B\)-lattice has a \(B\)-linear microlocal object
\(k_Y\), with \(t\) acting by zero. It does **not** have a free rank-one
\(B\)-module as ordinary microstalk.

In particular, every scalar \(1+tb\) induces the identity on (1).
Fixing the usual normalized \(k\)-line, even as a \(B\)-linear
microlocal object, cannot distinguish such automorphisms.

If an actual global \(F\) has been constructed, its quotients
\(F_n=F\otimes_B^L R_n=F/t^nF\) satisfy

\[
\mu(F_n)\simeq
k_Y\otimes_B^L R_n=:P_{n,Y},
\qquad
P_n=[R_n\xrightarrow{\,t\,}R_n],
\tag{2}
\]

where the two terms are in degrees \(-1,0\).
These isomorphisms are compatible with all coefficient reductions.
The finite Tor dimension of \(R_n\) over \(B\) makes the compatibility
with microlocalization a finite-cone calculation.

For \(n\ge2\), \(P_n\) is **not** isomorphic to
\(k[1]\oplus k\) in \(D(R_n)\). It is a perfect complex, whereas
\(k\) is not perfect over \(R_n\). After forgetting to \(k\)-complexes,
the constant \(P_n\) does split as \(k[1]\oplus k\).
For \(n=1\), that split description holds already over \(R_1=k\).

Finally, choosing a free formal microlocal line \(B_Y\) is possible
as abstract coefficient data after trivializing the brane twist.
Its reduction is \(k_Y\), but it is different local data from (1).
A theorem realizing \(B_Y\) as an ordinary microstalk would not by
itself realize the required periodic lattice.

## 2. The automorphisms of the standard finite complex

Here the calculations are over \(R_n\), and \(n\ge2\).
A degree-zero chain endomorphism of \(P_n\) is a pair \((a,b)\)
satisfying \(t(a-b)=0\). A chain homotopy changes the pair by
\((th,th)\). Consequently

\[
H^0R\!\operatorname{Hom}_{R_n}(P_n,P_n)
 \simeq k[\varepsilon]/(\varepsilon^2),
\qquad
\varepsilon=[\operatorname{diag}(t^{n-1},0)].
\tag{3}
\]

The degree \(-1\) endomorphisms are maps from the degree-zero term
to the degree-\(-1\) term. The cycles are exactly multiplication
by \(t^{n-1}k\). There are no degree \(-2\) endomorphisms. Therefore

\[
\begin{aligned}
\pi_0\operatorname{Aut}_{D(R_n)}(P_n)
 &=\{1,1+\varepsilon\}\simeq(k,+),\\
\pi_1\operatorname{Aut}_{D(R_n)}(P_n)
 &=t^{n-1}k\simeq k,\\
\pi_j\operatorname{Aut}_{D(R_n)}(P_n)&=0\quad(j\ge2).
\end{aligned}
\tag{4}
\]

The extra component \(1+\varepsilon\) acts trivially on both
cohomology modules of \(P_n\). Thus normalized cohomology alone
does not select the identity component of this automorphism space.

Its conjugation action on \(\pi_1\) is trivial: on a degree-\(-1\)
cycle it multiplies \(t^{n-1}\) by \(1+t^{n-1}\), which has no effect.
For \(n=1\), \(\pi_0\operatorname{Aut}(P_1)=1\) over \(\mathbf F_2\)
and \(\pi_1=k\).

Multiplication by any \(u\in1+tR_n\) is in the identity component.
Indeed, choosing \(h(u)\in R_n\) with

\[
t\,h(u)=u-1
\tag{5}
\]

gives a chain homotopy from multiplication by \(u\) to the identity.

## 3. A complete scalar criterion

Let \(Z\) be a manifold and let \(L_n\) be a rank-one \(R_n\)-local
system whose reduction is framed as \(k_Z\).
Write \(u_{ij}\in1+tR_n\) for its transition functions on a good cover.
In the rank-one periodic graph model,

\[
\mu(F_n)=L_n\otimes_{R_n}P_n.
\tag{6}
\]

**Proposition.** For \(n\ge2\), the following are equivalent.

1. The complex in (6) is isomorphic to \(P_{n,Z}\) in
   \(D(R_{n,Z})\), compatibly with its normalized cohomology.
2. The local system \(L_n\), with its framed reduction, lifts to a
   rank-one \(R_{n+1}\)-local system.
3. The connecting class of \([L_n]\) for the exact sequence

   \[
   1\longrightarrow k
    \xrightarrow{c\mapsto1+t^n c}1+tR_{n+1}
    \longrightarrow1+tR_n\longrightarrow1
   \tag{7}
   \]

   vanishes in \(H^2(Z,k)\).

**Proof.**
Choose \(h(u)\) in (5), for example the polynomial of degree at most
\(n-2\) obtained by dividing \(u-1\) by \(t\).
The two homotopies of \(uv\) with the identity differ by

\[
h(u)+u\,h(v)-h(uv)\in t^{n-1}k.
\tag{8}
\]

This is exactly the obstruction to composing the chosen local
trivializations of (6). The identity component in (4) has only
\(\pi_1=k\), so (8) gives the complete obstruction, with no higher
local homotopy groups to consider.

More explicitly, set
\(\widetilde u=1+t h(u)\in1+tR_{n+1}\).
Then

\[
\widetilde u\,\widetilde v-\widetilde{uv}
 =t\bigl(h(u)+u\,h(v)-h(uv)\bigr).
\tag{9}
\]

Dividing by \(t^n\) identifies (8) with the central-extension
cocycle for (7). Changing \(h(u_{ij})\) by \(t^{n-1}b_{ij}\)
changes both cocycles by the same Čech coboundary.
This proves the equivalence with (2) and (3).

Allowing a global isomorphism in a different component of
\(\operatorname{Aut}(P_n)\) does not erase a nonzero class.
Since all scalar transitions have trivial \(\pi_0\), the components
of such local isomorphisms must be constant on each connected
component of \(Z\). Their action on the obstruction is the
conjugation action in (4), which is trivial. \(\square\)

Thus the enhanced normalization at order \(n\) already demands
the next scalar lift. It cannot be inferred solely from the
normalization of the two cohomology sheaves.

After fixing the identity component of the local comparison maps,
the two choices are described by the same correcting cochains
\(b_{ij}\) in (8)--(9). Their difference classes form an
\(H^1(Z,k)\)-torsor, with \(H^0(Z,k)\) gauge automorphisms.
Thus the enhanced scalar problem shifts the lifting problem by
one order; it does not eliminate its deformation groupoid.

### The Enriques example, with the coefficient categories separated

Take the Enriques example from
[the angular descent note](angular_descent_defect_and_heisenberg_countermodel.md),
and \(L_2\) with monodromy \(1+t\) around the generator of
\(\pi_1(X)=\mathbf Z/2\). Its extension class over \(k\) is
\(\alpha\in H^1(X,k)\).
The underlying \(k\)-complex of (6) has cohomology \(k\) in
degrees \(-1,0\), and its Postnikov class is represented by

\[
0\longrightarrow k\longrightarrow L_2
 \xrightarrow{\,t\,}L_2\longrightarrow k\longrightarrow0.
\tag{10}
\]

This is the Yoneda square \(\alpha^2\ne0\).
It is therefore not the underlying \(k\)-complex of constant \(P_2\),
and a fortiori not constant \(P_2\) as an \(R_2\)-linear object.

Here (7) is the nontrivial extension
\((1+tR_3)\simeq\mathbf Z/4\) of \(1+tR_2\simeq\mathbf Z/2\).
Formula (8) is simply the cup-product cocycle.

On the other hand, if a genuine \(B\)-unit local system \(L\)
exists, with framed reduction \(k_Z\), then

\[
L\otimes_B^Lk\simeq k_Z,
\qquad
L_n\otimes_{R_n}P_n\simeq P_{n,Z}
\tag{11}
\]

compatibly for all \(n\). Thus even the entire enhanced microlocal
tower does not exclude **integrable** formal unit twists.
It excludes an obstructed truncated twist when the next lifting
class first appears.

For \(n=1\), the scalar local system is already \(k_Z\), and the
scalar version of the proposition is immediate. This does not
assert that an arbitrary global ambient quotient has standard
microlocalization; Section 5 gives the initial obstruction for \(Q\).

## 4. The one-order atlas identity and its hypotheses

There is also a useful comparison with an actual descent defect.
Assume the following data have been supplied.

- Local ordinary \(B\)-flat lattice models \(F_i\), with a coherent
  trivialization of their microlocal brane data.
- Framed equivalences \(\mu_BF_i\simeq k\) on the corresponding
  source neighborhoods, including the compatible local homotopies
  induced on finite coefficient reductions.
- Actual lifted \(B\)-linear comparisons \(g_{ij}\) inducing the
  identity under those microlocal framings.
- Their reductions modulo \(t^n\) form an honest ordinary sheaf
  \(F_n\). Thus, to the next order,

  \[
  g_{ij}g_{jk}g_{ik}^{-1}
    =1+t^n c_{ijk}\pmod{t^{n+1}}.
  \tag{12}
  \]

Here an honest coefficient quotient is essential. For an actual
periodic lattice, localization of a sheaf endomorphism is a flat
ambient map, so \(I_0=\operatorname{End}_B(F)\). Periodicity gives
\[
 I_n=t^nI_0\qquad(n\in\mathbf Z).
 \tag{12a}
\]
Thus defects in \(1+I_n\) do act trivially on \(F/t^nF\).
Defects in \(1+I_\epsilon\), with \(0<\epsilon<1\), do not
in general give even a global quotient \(F/tF\).
At an integer stage and for \(0<h<1\), the actual gain layer is
\[
 C_n^{(h)}=(I_n/I_{n+h})_{\mathrm{desc}}
   =\bigl(t^n I_0/t^n I_h\bigr)_{\mathrm{desc}}.
 \tag{12b}
\]
It is not a quotient of arbitrary ambient matrices. Dividing
by \(t^n\), the coefficient \(c_{ijk}\) in (12) projects to
\(I_0/I_h\); changing its lift by \(tI_0\) has no effect since
\(tI_0=I_1\subset I_h\). The scalar map below is exactly the
residue map of this gain layer. Crossing this short layer makes
the defect lie in \(I_{n+h}\); a coefficient lift modulo
\(t^{n+1}\) additionally requires continuing to \(I_{n+1}\).

Division by \(t^n\) is legitimate here as an operation on the
actual sheaf maps: the models are \(B\)-flat, and the numerator
vanishes on \(F_i/t^nF_i\). Let \(C_n\) be the resulting additive
obstruction sheaf, with the transport induced by the comparisons.
Microlocalization gives its diagonal coefficient map

\[
q:C_n\longrightarrow\pi_*k_Y,\qquad
q(c)=\mu_B(c).
\tag{13}
\]

The formula presupposes that \(C_n\) is the indicated actual
endomorphism quotient; it must not be applied to an arbitrary
coefficient quotient having extra kernel.

**One-order identity.**
With these compatible framings, the relative descent class of
\(\mu(F_n)\) and the standard \(P_{n,Y}\) is

\[
[q(c_{ijk})]\in H^2(Y,k).
\tag{14}
\]

One can see the identity without an abstract deformation theorem.
Replace \(F_i/t^nF_i\) by the two-term complex
\([F_i\xrightarrow{t^n}F_i]\).
A difference \(t^nc\) between lifted maps of \(F_i\) gives the
chain homotopy \(c\) between the corresponding maps of this
two-term complex.
The ordinary quotient cocycle uses exactly these homotopies.
After applying \(\mu_B\), the differential \(t^n\) becomes zero
and that homotopy becomes the scalar \(\mu_B(c)\) from one
cohomology summand to the other. This is (14), with degrees
\(-1,0\) as above. Its normalization agrees with the explicit
\(R_n\)-linear calculation (8)--(9).

This calculation also explains an easy mistake. Although every
\(\mu_B(g_{ij})\) is the identity, the original \(g_{ij}\) need
not satisfy a cocycle before reduction. Replacing their reduced
compositions by strict equalities uses the homotopies just
described. Their images are the nonzero class (14).
Local identity maps on microlocal cohomology therefore do not
provide a global equivalence with \(P_{n,Y}\).

A preexisting brane-gerbe class, or uncontrolled \(\pi_0\)-component
of the local \(P_n\) comparisons, must be included separately if
the specified framing hypotheses have not been supplied.
Equation (14) is the **relative** class after those data have
been fixed.

If an independently proved integer-band theorem identifies the
actual obstruction group by

\[
H^2(X,C_n)\xrightarrow[\ q\ ]{\ \sim\ }H^2(Y,k),
\tag{15}
\]

then a supplied enhanced normalization
\(\sigma_n:\mu(F_n)\simeq P_{n,Y}\) forces the obstruction
\([c_n]\) to vanish. To produce strict comparisons on a fixed
finite cover, one still uses actual lifted correction cochains,
as in [the descent algebra note](global_lattice_descent_algebra.md);
vanishing of a sheaf-cohomology class must not be confused with
section-surjectivity on that particular cover.

Conversely, a genuine next lift with the prescribed local models
and coherent microlocal framings makes (14) vanish: apply the
same calculation to its exact cocycle.
Thus, whenever (15) and the actual lifting procedure apply,
constructing \(\sigma_n\) is precisely the integer-stage lifting
problem, rather than an independent vanishing theorem.

This note does not assert (15) for a coefficient layer merely
because its pointwise diagonal map is an isomorphism. The
necessary integer-band analysis is separate from the scalar and
two-term-complex calculations above.

## 5. The initial arithmetic normalization is already the parity problem

For the specified arithmetic quotient \(Q\), the universal-property
package in [the global deformation note](global_lattice_descent_algebra.md)
gives

\[
k_Y[1]\longrightarrow\mu Q\longrightarrow k_Y
 \xrightarrow{\alpha}k_Y[2],
\qquad
\alpha=c_1(\omega_{Y/X})\bmod2.
\tag{16}
\]

The first standard finite object is
\(P_{1,Y}=k_Y[1]\oplus k_Y\).
Consequently an initial enhanced normalization
\(\sigma_1:\mu Q\simeq P_{1,Y}\), respecting the two prescribed
cohomology identifications, exists exactly when \(\alpha=0\).

The constant simple microlocal object \(k_Y\) does not supply
this splitting. Neither do local splittings of (16).
Using \(\sigma_1\) as an automatic initialization would assume
the original parity conclusion.

This statement retains the arithmetic scope: an arbitrary
characteristic-two local Milnor quotient cannot simply be
identified with this global \(Q\) without compatible global
comparison data.

## 6. What the geometric brane theorems supply

The holomorphic Gauss map kills the Maslov grading obstruction.
The ordinary orientation twist acts through the sign map
\(\{\pm1\}\to R^\times\), which is trivial for
\(R=\mathbf F_2\) or \(\mathbf F_2[[t]]\).
This permits the abstract constant coefficient line once the
grading convention is fixed. It does not null-homotope the
stable Gauss map or split (16).
[Côté–Kuo–Nadler–Shende, Theorem 1.1 and Corollary 1.2](https://arxiv.org/html/2209.12998v3#S1)
identify the relevant holomorphic microlocal category with local
systems after the corresponding secondary Maslov data.
Their conclusion is a statement about a sheaf of microlocal
categories, not an ambient periodic realization theorem.

There are actual Floer-free realization theorems with stronger
hypotheses. [Jin–Treumann, Theorem 3.17 and §3.18](https://arxiv.org/html/1704.04291)
first embed brane sections into a small doubled quantization,
and remove the extra copy in their exact, suitably controlled
setting. The present circle front returns after one period;
unwrapping it does not provide their bounded/controlled real
primitive or remove that return. The obstruction can occur
even though the ordinary microlocal brane twist is trivial.
The general distinction is also illustrated by the
[Guillermou–Schapira zigzag example, Proposition 4.9](https://webusers.imj-prg.fr/~pierre.schapira/ConfSurveys/QuantizSurvey2.pdf#page=14):
the ambient sheaf category can have no nonconstant objects
although the smooth local Legendrian theory exists. That
example is not in the compact holomorphic spectral class.

[Ike–Kuwagaki, Proposition 6.10, Theorem 6.13, Lemma 6.22,
and Theorem 6.40](https://arxiv.org/html/2307.01561v3#S6)
provide an especially relevant distinction. They construct a
standard sufficiently small-action object, and classify its
low-energy formal unit twists. The standard object is the
zero class of that classification. Extending the action range
uses a sheaf-theoretic bounding cochain satisfying the
Maurer–Cartan equation; the realization theorem takes that
solution as input. Their microlocal extension discussion
in §6.7 retains more than the ordinary rank-one cohomology.
The checked statements do not turn the constant brane into a
specified solution through every periodic return.

Thus the constructive next datum would be a compatible
neutralization of the integer-stage class (14), including an
initial \(\sigma_1\), or another construction providing the
same extension maps. Calling it a formal microlocal line
does not remove the equations. The derived criterion does,
however, make those equations visible before accepting a
bad lower-order torsor as initialized data.
