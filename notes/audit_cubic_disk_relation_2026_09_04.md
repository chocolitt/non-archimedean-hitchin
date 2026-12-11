# Independent audit of the cubic disk relation

September 4, 2026.

This checks the geometric and holomorphic-disk calculation in
`cubic_chiang_short_chord_candidate.md` and
`cubic_chiang_short_chord_audit.md`, independently of their previous audit
labels. It does **not** check the subsequent equivalence with microsheaves,
its coefficient-loop naturality, the half-form normalization, or the
arithmetic construction of a microsheaf.

## Assessment

I found no error in the quaternionic identification, the three disk classes,
their relative signs, or the lowest-action calculation. There is an
important analytic argument to supply in the written proof: the move from
the clean chord family to a nondegenerate minimum cannot be justified merely
by saying that regular curves persist under perturbation. The asymptotic
operator is degenerate before perturbation. The fixed-weight argument below
supplies the needed justification in this particular minimum case. In
particular, the signs of the small asymptotic eigenvalues must be checked;
using the return map instead of its inverse gives the wrong answer.

With that expansion, the calculation gives

\[
  1+r+r^2=0\quad\text{in }H_0(CE(\Lambda)),\qquad
  \pi_1(\Lambda)=\langle r\mid r^3=1\rangle.
\]

This is a calculation in the ordinary based-loop CE model. The
characteristic-zero abelianized formula in BCSW is not a substitute for it.
The categorical application remains a separate issue.

## Primary-source checks

* [Evans--Lekili](https://homepages.math.uic.edu/~lekili/chiang.pdf),
  Example 6.1.1 and Lemma 6.1.2, identify the three Maslov-two axial disks
  through a point. Theorem A(a) gives signed count \(\pm3\).
* [BCSW II, v3](https://arxiv.org/html/2401.13021v3), Theorem 2.9,
  allows an embedded base projection with a finite Legendrian covering;
  it does not require that the covering have degree one. Proposition 2.11
  gives regularity of the lifts. **Lemma 2.13 explicitly gives the
  orientation comparison**, a useful stronger reference than those in the
  previous note. Definition 3.8 and Example 3.10 give the relevant grading.
* BCSW Theorem 3.38 concerns their abelianized, completed treed algebra and
  its disk potential. It is not a theorem identifying that algebra over
  arbitrary fields with the noncommutative based-loop CE algebra used
  here.
* [Ekholm--Lekili](https://arxiv.org/pdf/1701.01284), Section 2.1,
  allows an arbitrary-characteristic coefficient field. Appendix A.1
  explains the closed-orbit anchors in its curve model. The action argument
  below excludes those anchors in this calculation.

## Geometry, labels, and orientations

For the Hermitian form of weights \((1,3,3,1)\), direct calculation gives

\[
 J(a,b,c,d)=(-\bar d,\bar c,-\bar b,\bar a),\qquad
 g(Jv,w)=\operatorname{Re}(da\wedge dd-3db\wedge dc)(v,w).
\]

The original complex structure \(I\) anticommutes with \(J\), and
\(Q=(1-IJ)/\sqrt2\) conjugates \(J\) to \(I\). It commutes with
\(SU(2)\) and sends \(e_0\) to \((e_0-i e_3)/\sqrt2\). The latter
binary cubic has an equilateral set of roots on a great circle. Thus the
Hopf projection is precisely a Chiang orbit, rather than the original
complex-projective twisted cubic.

The pure-cube unit link is \(SU(2)/H\), with \(H=\mu_3\). A Hopf circle
meets it at the four points \(\pm e_0,\pm Je_0\). Its quotient is
\(SU(2)/\Gamma\), where

\[
 \Gamma=\langle r,q\mid r^3=1,\ q^4=1,\ qrq^{-1}=r^{-1}\rangle,
 \qquad H=\langle r\rangle.
\]

The shortest positive chord has action \(1/4\) when the Hopf period is
one. The three axial disk boundaries have endpoints \(q,qr,qr^2\) when
lifted to \(SU(2)\) with common initial point. Indeed, the isotropy action
sends a path \(g(t)H\) to \(rg(t)r^{-1}H\), and
\(rqr^{-1}=qr\). Closing by the reverse first path gives endpoint
\(r^i\) and hence loop classes \(1,r,r^2\). Reversing the boundary
convention or changing a common capping path respectively inverts these
classes or multiplies their sum by a unit. Both changes preserve the
relation asserted above.

The isotropy group of order three fixes the chord and permutes the three
disks. It preserves the coherent orientation data. The link has a unique
spin structure, and an action of a group of order three on a real
orientation line has trivial sign. Thus all three signs agree. Alternatively,
divide a vertical variation by the nonzero lift. This gives the ordinary
disk Cauchy--Riemann operator with real boundary values, bounded at the
puncture. Its kernel is the real scaling direction and its cokernel is
zero. Quotienting that canonically oriented direction identifies the
orientation with the base fixed-point problem. BCSW Lemma 2.13 makes
this comparison explicit.

There is no multiple-cover weight in these three terms: the projected
disks are simple, and fixing the boundary marked point and quotienting
source automorphisms and target translation leaves three regular points.

## The clean moduli problem

Let \(N=\Lambda\) parametrize the shortest chords. With its chord allowed
to vary, the moduli space of shortest once-punctured disks, modulo
translation, is a smooth three-manifold. Its asymptotic evaluation map
to \(N\) is locally a diffeomorphism with three points in each fiber.
The regularity and the local-diffeomorphism assertion can also be seen
from the transitive group action and the corresponding base evaluation
map. Fixing a particular chord therefore gives a surjective Fredholm
problem of index zero after slicing the domain automorphisms and the
translation action.

Choose a positive exponential weight \(\delta\) smaller than the first
nonzero clean asymptotic eigenvalue. The condition of a fixed asymptotic
point excludes the three zero modes tangent to \(N\). The vertical
translation mode is removed by the slice. This weighted operator is
invertible.

This precise fixed-asymptote statement is needed; ordinary regularity of
a free-asymptote family is not by itself an implicit-function theorem
for a nondegenerate perturbation.

## Perturbing at a minimum: the sign check

The swept segment \(\Lambda\times(0,1/4)\) is embedded: two such points
cannot agree unless their Hopf times differ by a quarter period. A small
rescaling \(\alpha_\epsilon=(1+\epsilon h)\alpha\), supported near
the interior of this segment, can arrange that the first-order chord
action function is an arbitrary Morse function \(F:N\to\mathbb R\).
Take \(F\geq0\) with a unique global minimum \(x_0\), of value zero.
One can choose \(h\) to vanish together with its first derivatives along
the chord over \(x_0\); this chord then persists, and its action remains
\(1/4\). All other nearby critical chords have larger action for small
\(\epsilon>0\). No new shorter chords appear away from this family,
by compactness of the bounded-time Reeb-flow problem and transversality
of the Reeb vector to \(\Lambda\).

Here is the useful local sign computation. Use contact coordinates
\(\alpha=dz-p\,dq\). The horizontal part of the perturbed Reeb field
satisfies \(\iota_Vd\alpha=dh+O(\epsilon)\) after factoring out
\(\epsilon\). Thus its return map moves the zero section by
\(p=-\epsilon\,dF+O(\epsilon^2)\). **The asymptotic operator uses
the inverse return map on the endpoint boundary condition.** In a
Reeb-flow trivialization the boundary planes are therefore

\[
  \mathbb R^3\quad\text{and}\quad
  \operatorname{graph}(+\epsilon\operatorname{Hess}F+O(\epsilon^2)).
\]

At a positive puncture \(s\to+\infty\), write a linearized mode as
\(e^{-\lambda s}e^{-\lambda Jt}v\). The graph boundary condition
then gives \(\tan\lambda=-\epsilon a+O(\epsilon^2)\) for a positive
eigenvalue \(a\) of \(\operatorname{Hess}_{x_0}F\), up to a common
positive scale. Consequently **all three split center eigenvalues are
negative**. None is an allowed decaying mode at this positive end.

It follows that, at the minimum, the natural perturbed asymptotic condition
excludes exactly the modes excluded by the fixed positive weight
\(\delta\). There are no new positive eigenvalues between zero and
\(\delta\). This also explains the homological degree
\(1+\operatorname{ind}(F)\): a different critical point would add its
unstable directions, and the fixed-weight argument would not apply
unchanged.

After identifying the perturbed chord and its exponential rate with the
reference asymptotic model, the weighted operators are small perturbations
of the invertible clean operator. The inverses remain bounded by the
Neumann-series argument. The nonlinear implicit-function theorem gives
one nearby disk from each of the three clean disks, with the same
orientation and homotopy class. Adjusting the reference asymptotic rate
is essential: comparing the maps without that adjustment would introduce
an unbounded \(O(\epsilon s)\) error.

## Exhaustion, rather than only persistence

The positive chord is the least-action chord. Therefore its differential
has no negative Reeb chord. Closed-orbit anchors have action close to at
least one, whereas the available action is close to \(1/4\); those are
excluded as well. In the unperturbed projection a sphere has area at
least one and a nonconstant disk has area at least \(1/4\). Thus no
nonconstant bubbling or splitting fits in the remaining energy budget.
Unpunctured disks in the exact cylinder are constant.

The remaining compactness concern is a long neck drifting in the clean
chord family. Projecting the strip equation onto the clean zero modes
gives the gradient equation for \(F\), while the complementary modes
have a uniform spectral gap. With the positive-end convention above,
the slow flow is ascending toward the positive end. A trajectory tending
to the global minimum there must be constant. Equivalently, the split
center directions at the minimum are all growing modes; the asymptotic
condition removes them. Forced center components are controlled by the
fast decaying modes with the same fixed positive exponential weight.
There is therefore no additional slow end to glue and no moving
asymptotic point in a limit.

After slicing translation and domain automorphisms, any sequence of
contributing disks consequently limits to one of the three fixed-chord
clean disks. The fixed-weight uniqueness just proved accounts for every
nearby solution. This supplies the exhaustion step needed in addition
to the three local implicit-function-theorem constructions.

The argument uses the local spectral-gap/gradient reduction on the end,
ordinary compactness for these simple curves, and the energy bounds. It
does not identify the full completed BCSW algebra with based-loop CE.

## What follows, and what does not

The least-action generator has degree one, and its differential consists
of the three zero-dimensional disk contributions with based-loop labels
\(1,r,r^2\) and one common sign. After passing from zero-chains on
the based loop space to their components, their sum is the norm element.
Changing representatives may add a based-loop-chain boundary, which is
why the invariant statement is vanishing in \(H_0(CE)\), not a literal
identity between arbitrary chosen chains.

This particular calculation is integral: it counts three regular simple
curves with coefficients \(\pm1\). It survives reduction to any field.
For a one-dimensional module on which \(r\) acts by \(T\), it implies
\(1+T+T^2=0\). Together with \(T^3=1\), this forces nontrivial cubic
monodromy in characteristic different from three. The spin discussion
above supplies the signs in odd characteristic.

The conclusion still requires that the relevant object really carry the
claimed based-loop CE action with its specified microstalk transport.
Nothing in this disk audit proves that categorical identification or
identifies it with the arithmetic line or the half-form normalization.
