# Rank-one building differentials and actual orbicurve factorization

5 September 2026.

The complex-rank-one case admits a curve-factorization argument even
when the eigenforms on the spectral cover span only one complex
dimension. The extra input is Simpson's theorem on integral leaves,
not a claim that every holomorphic one-form defines an algebraic
foliation. The argument also eliminates the bounded vertical
monodromy in the adjoint simple case.

## 1. Statement and precise scope

Let \(X\) be a connected smooth projective complex variety, let \(K\)
be a finite extension of \(\mathbf Q_p\), and let
\[
 \bar\rho:\pi_1(X)\longrightarrow \mathrm{PGL}_r(K),\qquad r\ge2,
 \tag{1}
\]
have Zariski-dense, unbounded image. Use the reduced
\(\mathrm{PGL}_r\) Bruhat--Tits building. Let \(u\) be the associated
equivariant pluriharmonic map.

Pass to a finite Galois spectral cover, and then to a smooth
projective equivariant resolution
\[
 a:Z\longrightarrow X.
\]
On \(Z\), the trace-free building eigenforms are single-valued
holomorphic one-forms \(\lambda_1,\ldots,\lambda_r\), including their
multiplicities. The deck group permutes them. Assume
\[
 \lambda_i\wedge\lambda_j=0
       \quad\text{for every }i,j.
 \tag{2}
\]
This is the condition that the actual trace-free building
differential have complex rank at most one at a general point.
The condition concerns its full differential, not just one chosen
invariant polynomial, such as a quadratic differential.

**Theorem.** There are a smooth projective modification
\(b:X'\to X\), a compact effective hyperbolic orbicurve
\(\mathcal C\), a surjective morphism \(f:X'\to\mathcal C\) with
connected general coarse fiber, and a representation
\[
 \psi:\pi_1^{\mathrm{orb}}(\mathcal C)\longrightarrow
                    \mathrm{PGL}_r(K)
 \quad\text{such that}\quad
 b^*\bar\rho=\psi\circ f_*.
 \tag{3}
\]
The equality in (3) is equality of projective representations.
It is stronger than a factorization of the building map alone.
There is no restriction on the residue characteristic or on
singularities and multiplicities of the spectral cycle.

The same proof applies when the projective Zariski closure \(G\)
is connected, adjoint simple, and is not contained in a proper
parabolic subgroup of \(\mathrm{PGL}_r\). For the present matrix
setting, the last condition is projective irreducibility. In
particular this includes an irreducible linear representation
whose full projective algebraic monodromy group is connected
and simple of type A.
No assertion for arbitrary disconnected, reducible, or
non-adjoint simple monodromy is made here.

If the image in (1) is bounded, the trace-free spectral datum is
zero and needs no factorization argument.

## 2. Analytic inputs and a useful leaf lemma

The required building facts are:

* \(u\) is locally Lipschitz and pluriharmonic; holomorphic
  pullback remains pluriharmonic.
* Its apartment coordinate differentials form a multivalued
  holomorphic one-form, which splits after a finite Galois cover.
* On the apartment locus, these coordinate differentials give
  the full metric differential of \(u\).

For precise modern statements see Deng--Mese, *Existence and
unicity of pluriharmonic maps to Euclidean buildings and
applications*, Theorem A, Theorem C, and Proposition 3.2:
<https://ydeng.perso.math.cnrs.fr/harmonic2.pdf>.
In the projective case these build on Gromov--Schoen:
<https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/785.pdf>.

The pulled-back eigenforms are holomorphic on all of \(Z\).
One can also see this directly: on the finite splitting cover,
each branch is a section of the pullback of \(\Omega_X^1\);
its image under \(a^*\Omega_X^1\to\Omega_Z^1\) is holomorphic.
Their closedness follows from projectivity (or from their
apartment description on a dense open set).

**Leaf lemma.** Let \(\omega\ne0\) be a holomorphic one-form on
\(Z\) such that \(\omega\wedge\lambda_i=0\) for every \(i\).
On any covering of \(Z\) where \(\omega=dF\), the pulled-back
building map is locally constant along every regular level of
\(F\), in the sense of its locally defined lifts to the building.
Consequently the monodromy of each connected regular level fixes
a point of the building.

Here is a way to justify the restriction to a leaf without
restricting an ambient almost-everywhere assertion to an
exceptional null set. Near a point where \(\omega\ne0\), choose
holomorphic coordinates with \(\omega=dz_1\). Equation
\(\omega\wedge\lambda_i=0\) gives
\(\lambda_i=h_i\,dz_1\). On the apartment locus all transverse
weak derivatives of the locally Lipschitz building map vanish.
They therefore vanish almost everywhere on this coordinate
neighborhood. Absolute continuity on coordinate lines implies
that the map depends only on \(z_1\), first almost everywhere and
then everywhere by continuity. Equivalently one can apply this
argument to its distances from a countable dense set of building
points. Connected components of a regular level consequently
have constant lifted image. A loop in such a component must
fix that image value.

Only this zero-transverse-energy implication is needed below.
No inertia-invariant apartment, regular spectral cover, or
rank-one microlocal extension is assumed.

## 3. Bounded normal subgroups in the simple case

**Lemma.** Let \(\Gamma\subset\mathrm{PGL}_r(K)\) be unbounded.
Assume its Zariski closure \(G\) is connected, adjoint simple,
and is not contained in a proper parabolic of
\(\mathrm{PGL}_r\). Every bounded normal subgroup
\(B\triangleleft\Gamma\) is trivial.

**Proof.** The Zariski closure \(H\) of \(B\) is a normal
algebraic subgroup of \(G\). Adjoint simplicity says that
\(H=1\) or \(H=G\). Indeed a finite normal subgroup of a connected
algebraic group is central, and the center of \(G\) is trivial.

Suppose \(H=G\). Boundedness gives a nonempty closed convex
fixed-point set
\[
 T=\operatorname{Fix}(B)
\]
in the reduced building. If \(T\) were unbounded, properness of
the local-field building would give a geodesic ray in \(T\).
Its endpoint at infinity is fixed by \(B\), so \(B\), and hence
its Zariski closure \(G\), would lie in the proper parabolic
stabilizing that boundary point. This contradicts the hypothesis.
Thus \(T\) is bounded. Normality implies that \(\Gamma\) preserves
\(T\), and hence fixes its unique CAT(0) circumcenter. Point
stabilizers in the reduced \(\mathrm{PGL}_r(K)\) building are
compact, contradicting unboundedness of \(\Gamma\). Therefore
\(H=1\) and \(B=1\). \(\square\)

The intermediate distinction matters: boundedness of \(B\)
alone does not say that \(\operatorname{Fix}(B)\) is bounded.
The density and parabolic argument establish that conclusion.

This is the adjoint strengthening of the finite vertical-image
argument in Zuo, *A finiteness property of representations of
\(\pi_1\) of algebraic surfaces*, Claim 2.7, pp. 490--491:
<https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1805787054925635586-1805787054925635586-4b7448ec3a894d3a3b86a5be0fde9d34.pdf>.
We use the explicit fixed-set proof above, not any conclusion
that a bounded subgroup is automatically finite.

## 4. Simpson's theorem forces an algebraic leaf space

The image of \(\pi_1(Z)\to\pi_1(X)\) has finite index. To see
this, restrict \(a\) to a dense open \(U\subset X\) where it is a
connected finite étale cover. Its fundamental group has
finite-index image in \(\pi_1(U)\), and the maps from these open
sets to \(Z\) and \(X\) induce surjections of fundamental groups.
Thus the image
\[
 \Gamma_Z=(a^*\bar\rho)(\pi_1(Z))
\]
is again Zariski dense in \(G\) and unbounded. Here connectedness
of \(G\) is used to preserve Zariski density under finite index.

Choose a nonzero \(\omega\) among the \(\lambda_i\). Such a form
exists: otherwise the full building differential would vanish,
the map would be constant, and the image would be bounded.
Consider its period homomorphism
\[
 \operatorname{per}_\omega:\pi_1(Z)\longrightarrow(\mathbf C,+),
 \qquad [\gamma]\longmapsto\int_\gamma\omega,
 \qquad N=\ker\operatorname{per}_\omega.
 \tag{4}
\]
Let \(Y_N\to Z\) be the connected covering corresponding to \(N\).
It need not be algebraic or compact. The pulled-back form has a
single-valued holomorphic primitive \(F:Y_N\to\mathbf C\).

Simpson's Theorem 1 states that, unless the nonzero form
\(\omega\) is pulled back under a connected-fiber morphism to
a smooth projective curve, every primitive fiber is connected
and its fundamental group surjects onto that of \(Y_N\).
The theorem explicitly allows an arbitrary connected covering
on which the form is exact:
<https://www.numdam.org/item/CM_1993__87_1_99_0.pdf>.

Suppose the curve alternative does not hold. Choose a regular
value \(v\) of \(F\) with nonempty fiber. Such values exist by
Sard's theorem, since \(F\) is a nonconstant holomorphic
submersion on a nonempty open set. The leaf lemma says that
the image of \(\pi_1(F^{-1}(v))\) fixes a building point.
Simpson's surjectivity therefore says that the entire image
\[
 B=(a^*\bar\rho)(N)
\]
is bounded. Since \(N\) is normal in \(\pi_1(Z)\), \(B\) is
normal in \(\Gamma_Z\). The bounded-normal lemma gives \(B=1\).
It follows that \(a^*\bar\rho\) factors through the abelian group
\(\pi_1(Z)/N\). Its image would be abelian, contradicting Zariski
density in the noncommutative simple group \(G\).

We have proved that there is a smooth projective curve \(C'\)
and a connected-fiber morphism
\[
 g:Z\longrightarrow C',\qquad \omega=g^*\beta,\quad\beta\ne0.
 \tag{5}
\]
Its genus is at least one. In dimensions at least two, this is
the substantive use of Simpson's integral-leaf theorem.
In dimension one the desired curve factorization is immediate.

Every \(\lambda_i\) is pulled back from the same \(C'\).
Indeed (2) says that it annihilates the general fibers of \(g\);
closedness makes the horizontal coefficient locally constant
along the connected fibers. It thus descends over the regular
values of \(g\). To check extension across a missing value,
take a curve transverse to a component of that fiber, with local
map \(w=t^m\). The descended differential pulls back
holomorphically, so its Laurent coefficient \(w^j\,dw\) cannot
have \(j<0\): its pullback would have exponent
\(mj+m-1<0\). Equivalently, the trace of the holomorphic
pullback divided by \(m\) gives the required holomorphic
extension. Hence
\[
 \lambda_i=g^*\beta_i,\qquad
                  \beta_i\in H^0(C',K_{C'}).
 \tag{6}
\]

This proof works whether or not the \(\lambda_i\) are
constant multiples of one another. When their complex span has
dimension at least two, Castelnuovo--de Franchis is a shorter
alternative for obtaining (5); it does not handle the
one-dimensional span by itself.

## 5. Descent and the actual orbifold quotient

The generic kernel of the nonzero space spanned by the
\(\lambda_i\) is the tangent foliation of \(g\). The finite
spectral deck group \(\Delta\) preserves this space and this
foliation. Since \(g\) has connected fibers, it is the unique
curve quotient with these general leaves, up to an isomorphism
of its target. It follows that \(\Delta\) acts on \(C'\) and
\(g\) is equivariant.

Write \(C=C'/\Delta\). The resulting inclusion of function fields
\[
 \mathbf C(C)=\mathbf C(C')^\Delta
                   \hookrightarrow \mathbf C(Z)^\Delta
                   =\mathbf C(X)
 \tag{7}
\]
defines a rational map \(X\dashrightarrow C\) with connected
general fibers. For completeness, if an element of
\(\mathbf C(X)\) is algebraic over \(\mathbf C(C)\), it is
algebraic over \(\mathbf C(C')\). Connectedness of the fibers
of \(g\) makes \(\mathbf C(C')\) algebraically closed in
\(\mathbf C(Z)\), so that element belongs to
\(\mathbf C(C')\); invariance then puts it in \(\mathbf C(C)\).
Resolve the rational map to obtain
\[
 f_0:X'\longrightarrow C
\]
with connected fibers and \(b:X'\to X\) a smooth projective
modification.

At a general point of a general fiber \(A\) of \(f_0\), the
building differential vanishes in every tangent direction:
this can be checked after the dominant spectral cover using
(6). The leaf argument makes its monodromy image bounded.
More explicitly, the pulled-back spectral tensor is horizontal
over a dense open set, so local Lipschitz representatives of the
building map are constant along smooth fibers there, and extend
by continuity along the whole general fiber.

The subgroup
\[
 B_A=(b^*\bar\rho)\bigl(\operatorname{im}(\pi_1(A)\to
                                          \pi_1(X'))\bigr)
\]
is normal in the full image. One can see normality first over
the locus where \(f_0\) is a smooth proper fibration and then use
the surjection from that open set's fundamental group to
\(\pi_1(X')\). The latter is naturally \(\pi_1(X)\).
The bounded-normal lemma therefore gives
\[
 B_A=1.
 \tag{8}
\]

Use the orbicurve of *actual fiber multiplicities* of \(f_0\).
For each critical value \(c\in C\), write
\[
 f_0^*c=\sum_j m_{cj}D_{cj},\qquad
                         m_c=\gcd_j m_{cj}.
 \tag{9}
\]
Give \(c\) stabilizer order \(m_c\) when \(m_c>1\), and call the
resulting effective root stack \(\mathcal C\).
Divisibility of the divisor in (9) supplies the required
root line and section, so \(f_0\) lifts to
\(f:X'\to\mathcal C\).

The orbifold fiber exact sequence is
\[
 \pi_1(A)\longrightarrow\pi_1(X')
       \xrightarrow{\,f_*\,}\pi_1^{\mathrm{orb}}(\mathcal C)
       \longrightarrow1.
 \tag{10}
\]
See Catanese, *Fibred Kähler and quasiprojective groups*,
Definition 4.1 and the proof of Lemma 4.2:
<https://arxiv.org/pdf/math/0307065>.
It uses gcd multiplicities of the irreducible fiber components,
including singular fibers.

Equation (8) and exactness of (10) give the representation
\(\psi\) in (3). The orbicurve is hyperbolic: otherwise its
fundamental group is finite or virtually abelian, incompatible
with the dense image in the connected noncommutative simple
group \(G\).

This construction does not assume that the quotient stack
\([C'/\Delta]\) is the orbicurve to which \(X'\) maps. Resolving
the rational quotient and taking (9) is what gives the actual
morphism and the correct group quotient.

## 5.5. The factorization retains the actual harmonic spectral datum

Here the needed comparison follows from the actual representation
factorization, rather than being a further assumption.

**Harmonic descent lemma.** Let \(f:M\to\mathcal C\) be a
surjective morphism from a smooth projective variety to a compact
hyperbolic effective orbicurve, with \(f_*\) surjective. Suppose a
representation \(\bar\rho=\psi f_*\) into
\(\mathrm{PGL}_r(K)\) has Zariski-dense image. Then there is a
\(\psi\)-equivariant harmonic map from the universal orbifold
cover of \(\mathcal C\) to the reduced building. Its trace-free
standard spectral tensors pull back to those of any
\(\bar\rho\)-equivariant pluriharmonic map on \(M\).

**Proof.** Choose a finite smooth Galois orbifold cover
\(p:C_1\to\mathcal C\), with deck group \(H\). Such covers
exist for compact hyperbolic orbicurves. The restriction of
\(\psi\) to \(\pi_1(C_1)\) still has Zariski-dense image, because
it has finite index in the original image and
\(\mathrm{PGL}_r\) is connected. The ordinary compact-domain
harmonic-map existence theorem therefore supplies an
energy-minimizing equivariant map over \(C_1\).

One can choose this minimizer \(H\)-equivariantly without
assuming uniqueness. Give \(C_1\) an \(H\)-invariant metric in
its conformal class. The flat building bundle over \(C_1\)
has a genuine \(H\)-action: use the full representation
\(\psi\) to act on its fibers. Choosing a different lift of
an element of \(H\) changes the construction by an element of
\(\pi_1(C_1)\), which already acts trivially on this associated
bundle.

The space of square-integrable sections of this bundle is a
complete CAT(0) space: its metric is the square root of the
integral of squared fiber distances, and completeness and the
CAT(0) inequality follow fiberwise. Its nonempty set of
energy minimizers is closed and convex. Closedness follows
from lower semicontinuity of energy, and convexity from the
equivariant energy-convexity inequality
[Korevaar–Schoen, Theorem 1.6.1 and Section 2.6, equation
(2.6ii)](https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1805787316130111489-1805787316130111489-6b8918e888ccc5dd2ebcee0c51ec2ef0.pdf).
The finite group \(H\) preserves this set and acts by
isometries. The circumcenter of an \(H\)-orbit, taken in this
closed convex set, is an \(H\)-fixed minimizer. Harmonic-map
regularity gives its continuous locally Lipschitz
representative, so almost-everywhere equivariance becomes
actual equivariance. It descends to the asserted orbifold
harmonic map \(v\). This is a fixed-point argument on the
space of minimizers; it does not average maps into the
building as though their target were a vector space.

Form
\[
 M_1=M\times_{\mathcal C}C_1.
\]
The map \(M_1\to M\) is finite étale, hence \(M_1\) is smooth
and projective. Surjectivity of \(f_*\) makes \(M_1\)
connected. Pull back \(v|_{C_1}\) along \(M_1\to C_1\).
A harmonic map from a Riemann surface is pluriharmonic, and
holomorphic pullback preserves pluriharmonicity; see
[Deng–Mese, Definition 1.10 and Theorem A(iii)](https://ydeng.perso.math.cnrs.fr/harmonic2.pdf).
The resulting map and the pullback of the original map on
\(M\) have the same representation. Both have finite energy
on the compact quotient. Deng–Mese's Theorem B consequently
puts them, near almost every point, in the same apartment,
where they differ by a translation.

This identifies the full standard
\(\mathrm{PGL}_r\) spectral datum, not only the energy.
In that common apartment choose one standard affine chart
with weights \(t_1,\ldots,t_r\), normalized by
\(\sum_i t_i=0\). Translation gives
\[
 \partial(t_i\circ u)=\partial(t_i\circ v)
 \qquad\text{for every }i.
\]
Changing the building chart permutes these weights.
Thus every symmetric characteristic tensor of their
holomorphic differentials agrees. The spectral-cover
extension in Theorem C makes these holomorphic tensors
equal everywhere on \(M_1\), and finite étale pullback is
injective on tensors, so they agree on \(M\).
In particular the argument does not replace the standard
weights by an arbitrary orthogonal-invariant list of forms.
\(\square\)

The same proof applies under the alternative connected
adjoint simple, projectively irreducible monodromy hypothesis
of Section 1, using the reductive harmonic-map existence
theorem for that representation. Applying the lemma to (3)
proves that its actual trace-free harmonic spectral datum
descends to \(\mathcal C\).

## 6. Consequence for spectral realization

**Corollary.** Let \(V\) be a semisimple
\(\mathrm{GL}_r(K)\)-local system on a connected smooth
projective complex variety. Suppose its projective monodromy
is Zariski dense in \(\mathrm{PGL}_r\), and its trace-free
building eigenforms satisfy (2) on a finite splitting
resolution. Then a semisimple complex local system on \(X\)
has exactly the same Hitchin datum as \(V\).
The same holds under the alternative connected adjoint
simple and projectively irreducible monodromy hypothesis
of Section 1. All residue characteristics and spectral
multiplicities are allowed.

If the projective image is unbounded, apply the factorization
theorem and Section 5.5 to \(b^*V\) on \(X'\).
The [all-hyperbolic-orbicurve realization theorem,
Section 5](even_degree_pencil_spectral_gluing.md#5-consequence-and-limits)
now applies with its descending-differential hypothesis
verified. It supplies a semisimple complex local system on
\(X'\) with the same full Hitchin datum as \(b^*V\).
Its determinant and finite central-lifting requirements are
handled by that theorem; projective factorization has not
been silently substituted for linear factorization.

This complex local system descends to \(X\), because
a smooth projective modification induces an isomorphism
on fundamental groups. Semisimplicity is preserved under
this identification. Holomorphic pullback of harmonic
bundles commutes with nonabelian Hodge theory, so equality
of the spectral tensors after pullback by \(b\) implies
equality on \(X\), since \(b\) is an isomorphism over a
dense open set.

If the projective image is bounded, its trace-free
spectral datum is zero. The mean eigenform
\(\eta=r^{-1}\sum_i\lambda_i^{\mathrm{original}}\) is a global
holomorphic one-form on \(X\); the direct sum of \(r\)
copies of the harmonic line corresponding to
\((\mathcal O_X,\eta)\) realizes the full datum.
More generally, adjusting a trace after any trace-free
construction means tensoring by the Higgs line whose
one-form is one \(r\)-th of the required trace difference.

The new input here is the factorization and harmonic
descent argument. The corollary uses the separate
determinant and central-lift constructions in the cited
orbicurve theorem. It does not claim realization for
building differentials of complex rank at least two.
