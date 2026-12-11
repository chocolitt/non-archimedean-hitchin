# Local quantization and the relative Riemann--Roch defect

6 September 2026.

This audit does not prove or refute the general implication from a clean
complex rank-one singular microlocal extension to the vanishing of the
local defect. It proves that two weaker proposed arguments do not suffice:
ordinary Chern-class vanishing on a small base ball, and punctured
quantization followed by the reflexive extension of its classical symbol.
The second failure already occurs for the twisted-cubic cone.

## 1. The actual local target

Let \(B\subset\mathbf C^2\) be a small ball, and let
\(i:Y\hookrightarrow T^*B\) be an integral Lagrangian surface, finite
over \(B\), with its only singular point \(y\) lying over \(0\).
Write \(B^\circ=B\setminus\{0\}\). Shrink around the chosen finite
local component so that \(Y\setminus\{y\}=\pi^{-1}(B^\circ)\).
An isolated reduced surface singularity need not be normal. For a
line on the punctured surface, assume explicitly that its direct image
across the puncture is coherent and Cohen--Macaulay; this extension,
when it exists, is unique by depth-two Hartogs extension. In the normal
case it is the familiar reflexive extension
\[
                         M=j_*L_U.
\]
Its finite pushforward \(E=\pi_*M\) is a vector bundle on \(B\).
After shrinking, choose a holomorphic frame for \(E\).

For the normal case, the definition in
[the coherent target](singular_coherent_realization_target.md#4-a-precise-local-form-of-the-singular-corrections)
is
\[
 d_y(M;i)=-\frac12A_y^2+\frac1{24}C_y-\ell_y.                 \tag{1}
\]
Here \(A_y\) is the exceptional rational divisor determined by the
resolved symbol line and half the relative canonical class;
\(C_y\) is the Euler characteristic difference of the two supported
cohomology sheaves in the symplectic derivative complex; and
\(\ell_y\) is the first higher direct-image length for the full
pullback line. The analogous normalization-resolution formula applies
when the coherent CM extension in the nonnormal case has been specified.

An actual regular holonomic singular microlocal object supplies, under
the requisite contactification and untwisting comparison, a canonical
quantization lattice with a torsion-free rank-one classical symbol
\(F\). The assertion \(F=M\) is an additional depth statement;
the general canonical-lattice theorem does not establish it. See
[the CM-lattice audit](regular_holonomic_cm_lattice_audit.md).
Even if \(F=M\) is assumed, a general local proof of (1) vanishing is
still missing in the arguments reviewed here.

## 2. Why ordinary Chern classes give no local equation

The bundle \(E\) on the ball is holomorphically trivial after shrinking.
Consequently its positive-degree ordinary Chern classes vanish for
every such \(M\), before any quantization is constructed. In particular,
\(d_y\) is not the ordinary second Chern class of \(E|_B\).

There is an especially direct warning about the
[first-order Chern-class lemma](first_order_holomorphic_quantization_criterion.md).
In a holomorphic frame write the Higgs field as
\(\theta=P\,dx+Q\,dy\), with \([P,Q]=0\). The operator
\[
                      \nabla_\varepsilon=\theta+\varepsilon d,
                  \qquad \varepsilon^2=0,                     \tag{2}
\]
is always a holomorphic \(\varepsilon\)-connection on the trivial
first-order deformation. Thus the nonintegrable first-order hypothesis
used by that Chern-class lemma is automatic locally. Integrability of
(2), or of a corrected operator, is a substantive extra condition.

The local distinction can also be seen in coherent K-theory. The
Koszul resolution of the origin in \(B\) gives
\[
 [\mathcal O_0]=[\mathcal O_B]-2[\mathcal O_B]+[\mathcal O_B]=0
                                                   \quad\text{in }G_0(B).
                                                               \tag{3}
\]
It is nonzero in the group of coherent complexes supported at the
origin, where it generates the length group. Forgetting the support
therefore loses precisely a possible point correction.

Topologically, the same issue is expressed by
\[
 K^0(B,B^\circ)\simeq\mathbf Z,
 \qquad K^0(B,B^\circ)\longrightarrow K^0(B)
                      \text{ is the zero map}.                 \tag{4}
\]
A relative class needs a comparison on the punctured ball. For
bundles, a boundary comparison can change its integer by a clutching
map \(S^3\to\mathrm{GL}_r(\mathbf C)\). The rational number (1)
also includes the half-form and derivative-complex normalization; it
has not been identified here with an unqualified integral bundle
clutching number.

Even an honest flat connection on a bundle over the ball supplies only
its own horizontal trivialization. To use it to annihilate (1), one
must compare that trivialization with the punctured spectral
half-form normalization defining the localized Riemann--Roch class.
The existence of the connection is not this comparison.

## 3. A punctured all-orders counterexample to the proposed shortcut

Consider the normal twisted-cubic cone
\[
 Y=\mathbf C^2/\mu_3,
 \qquad (z_0,z_1,z_2,z_3)=(u^3,u^2v,uv^2,v^3),
 \qquad \Omega=dz_0\wedge dz_3-3dz_1\wedge dz_2.
\]
Use the finite degree-three cotangent projection
\[
 x=z_0+z_3,\qquad y=z_1+2z_2,\qquad p=z_3,\qquad q=-3z_2.
                                                               \tag{5}
\]
For \(j=0,1,2\), let \(M_j\) be the scalar character module of
polynomials of total degree congruent to \(j\) modulo three.
The canonical module is \(M_1\), so
\[
                   S:=M_2|_U,
                 \qquad S^{\otimes2}\simeq K_{U/B}.             \tag{6}
\]
This line has finite order three. The base canonical bundle is trivial.

The smooth half-form construction gives a simple untwisted WKB module
on \(U\), with an order-zero lattice whose symbol is \(S\).
The input is the actual square root (6), not only a rational Chern
identity. The primary construction is
[D'Agnolo--Schapira, Theorems 6.1 and 9.1 and equation (6.1)](https://arxiv.org/pdf/math/0506064);
the relative untwisting and order-zero gluing are spelled out in
[the half-form audit](relative_half_form_untwisted_simple_quantization.md).
Finite projection and completion therefore give an integrable
all-orders formal \(h\)-connection on \(B^\circ\), with central
symbol \(\pi_*S\). This is a punctured construction only.

Nevertheless its unique reflexive classical extension is \(M_2\),
and
\[
                            d_0(M_2;i)=\frac13.                 \tag{7}
\]
For completeness, the minimal resolution has one exceptional curve
\(D\) with \(D^2=-3\) and \(K_Z\cdot D=1\). The resolved line
has degree two on \(D\), so \(A\cdot D=3/2\), \(A=-D/2\),
and \(A^2=-3/4\). The derivative-complex term is \(C_0=-1\),
and the higher direct-image length is zero. Formula (1) gives
\(3/8-1/24=1/3\). Details are in
[the local-defect calculation](finite_order_spectral_local_defects.tex).

There cannot be an integrable first-order lift on the whole ball with
central module \(M_2\). In the free basis \((u^2,uv,v^2)\), the
Higgs multiplication matrices satisfy \(P(0)=Q(0)=0\), while
\[
 (\partial_xQ-\partial_yP)(0)
 =\frac17
   \begin{pmatrix}2&-1&4\\8&-4&2\\1&-4&2\end{pmatrix}\ne0.
                                                               \tag{8}
\]
For any putative first-order corrections \(A,B\), curvature would
require
\[
       \partial_xQ-\partial_yP+[P,B]+[A,Q]=0.
\]
Evaluation at the origin contradicts (8). The multiplication matrices
and their direct verification are in
[the cubic first-order obstruction](twisted_cubic_first_order_quantization_obstruction.md).

Thus punctured all-orders quantization, a finite-order spectral line,
and a unique CM extension do not imply local defect vanishing.
This example does not have a clean singular extension with this
microline, and is not a counterexample to the full singular conjecture.

## 4. The precise first-order extension obstruction on the base

There is a useful elementary way to locate the missing extension in
Section 3. Let \(E\) be a holomorphic vector bundle on \(B\), and
let \(E^\circ_\varepsilon\) be a deformation of \(E|_{B^\circ}\)
over \(A=\mathbf C[\varepsilon]/(\varepsilon^2)\), with its
reduction identified with \(E|_{B^\circ}\). Its underlying deformation
class lies in
\[
                a\in H^1(B^\circ,\operatorname{End}E).          \tag{9}
\]
Assume it carries an integrable \(\varepsilon\)-connection reducing
to a Higgs field \(\theta\) already defined on \(B\).

**Lemma.** This first-order quantization extends over \(B\), flat
over \(A\) and with central bundle \(E\), if and only if \(a=0\).

**Proof.** Any such extension is locally free over \(\mathcal O_B\otimes A\)
by flatness and the local freeness of its reduction. Since \(B\) is
Stein, its underlying deformation of \(E\) is trivial; restriction
therefore gives \(a=0\).

Conversely, if \(a=0\), choose a frame for the trivial deformation
on \(B^\circ\) lifting a fixed frame of \(E\). Its connection
has matrices \(P+\varepsilon(\partial_x+A)\) and
\(Q+\varepsilon(\partial_y+B)\). Hartogs extends the holomorphic
entries of \(A,B\) over the origin. The curvature equation extends
because it is an identity between holomorphic matrices. This gives
the required lift. \(\square\)

The class (9) need not vanish: a punctured complex surface ball is not
Stein, and its first coherent cohomology need not be zero. In the
punctured cubic construction it must be nonzero, by (8). Extending
the central bundle by its hull does not remove this deformation class.

## 5. What the local index theorems do and do not supply

For a holonomic Laurent DQ module \(\mathcal N\) on a complex
symplectic fourfold \(V\), the usual Euler class is
\[
       \operatorname{eu}(\mathcal N)
           \in H^4_Y(V;\mathbf C((h))).
\]
[Kashiwara--Schapira, Theorem 7.3.5 and Remark 7.3.6](https://arxiv.org/pdf/1003.3304)
identify it with the generic Lagrangian multiplicity cycle. This
class contains no independently varying point coefficient.
Their Remark 6.3.7 also recalls the comparison with the classical
Chern character through the algebraic index theorem. That comparison
must not be discarded, but an equality after passage to the usual
support cohomology does not yet give a value before the point-support
forgetful map.

For a small noncompact germ representative, Poincare duality with
supports identifies the degree-eight group with
\[
                         H^8_Y(V;\mathbf Q)
                           \simeq H^{\rm BM}_0(Y;\mathbf Q)=0.
                                                               \tag{10}
\]
The final equality holds because the connected germ representative
has no compact component. Thus a point correction pushed into this
group disappears. Equations (3)--(4) are elementary manifestations
of the same loss. These observations do not rule out a stronger
relative index theorem; they explain the additional datum it would
have to retain.

Concretely, one needs a localized comparison normalized on the
punctured support which identifies the coherent Riemann--Roch
correction with a relative microlocal class and then proves that
relative class is zero. No such normalized identity for every
isolated integral surface singularity has been established here.
In particular, an actual all-orders quantization with CM classical
symbol is not proved by this audit to have \(d_y=0\); neither is
a counterexample to that stronger assertion produced.

## 6. The remaining positivity and hull issues

Suppose the canonical classical symbol is a proper finite-colength
submodule \(F\subset M\), and put \(q=\operatorname{length}(M/F)\).
Additivity of coherent Riemann--Roch gives the exact correction rule
\[
                       d_y^{\rm RR}(F)=d_y(M;i)+q.              \tag{11}
\]
Here the left side denotes the correction for the actual coherent
symbol, defined using the same localized normalization; it is not
the defect of its CM hull. Indeed \([F]=[M]-q[\mathcal O_y]\).
Consequently even a proof that the actual-symbol correction is zero
would first give \(d_y(M;i)=-q\). To obtain \(q=0\) one would
also need CM of \(F\), or a suitable nonnegativity theorem for the
CM defect. Formula (1) has no immediate sign: the intersection term
is nonnegative, but the derivative term has no stated sign and the
geometric-genus term is subtracted.

On a smooth projective base the
[global DQ bridge](global_dq_lattice_higgs_bridge.md) does use proper
flatness to obtain zero Chern numbers and global Higgs stability
and Bogomolov to remove a finite-length hull defect. Those are
global inputs. If the prescribed CM spectral module is retained
and the half-Chern condition holds, they give
\(\sum_y d_y=0\). They do not, without a separate local sign or
index theorem, imply that every summand is zero.

The rigorously established local positive result remains the cubic
case (and its verified symplectic normal forms), where explicit
operator relations exclude the only nonzero-defect character.
The local computations for other specified cones provide further
tests, but do not turn the global Chern-class argument into a
general local theorem.
