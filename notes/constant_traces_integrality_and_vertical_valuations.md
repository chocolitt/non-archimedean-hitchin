# Constant traces, integral points, and vertical valuations

5 September 2026. This records a useful consequence of existing integrality
theorems and its precise limitation for the spectral-realization problem.
It supplements [the rigidity and valuation audit](rigidity_integrality_spectral_realization.md).

## 1. A constant on the entire moduli problem

Let X be smooth projective over C, fix a rank r and a finite-order
determinant character L, and suppose the moduli space M of irreducible
local systems with these data is nonempty. Suppose that, for a fixed
gamma in pi_1(X), the trace function t_gamma has the same value c at
**every** complex point of M. Then c is an algebraic integer.

Here is the argument, including its field-of-definition issue. Choose a
number field E containing the values of L; the Betti moduli problem and
t_gamma are defined over E. Existence of an algebraic point first shows
that c is algebraic. Constancy on all geometric points then shows that
c is fixed by Gal(Ebar/E), so c belongs to E. For every finite place v
of E, choose an embedding E into Qbar_l inducing v. Weak integrality
provides an integral representation in the same moduli problem, after
transporting L through this embedding. Evaluating t_gamma at this point
gives the image of c and proves v(c)>=0. This holds at every finite
place, hence c belongs to O_E.

The input is [de Jong--Esnault, *Integrality of the Betti moduli space*,
Theorem 1.1](https://page.mi.fu-berlin.de/esnault/preprints/helene/146_dJ_esn_final.pdf),
pp. 431--432: a nonempty irreducible moduli problem with torsion
determinant and quasi-unipotent boundary data has an integral absolutely
irreducible l-adic point for every l, retaining the determinant and
semisimplified boundary data. The projective case has no boundary data.

More generally, the same elementary argument applies to any integral
regular function constant on an entire moduli problem for which this
all-place existence assertion holds. If the moduli problem and the
function are defined over Q, its single constant value is an integer.

This conclusion concerns a constant trace. It does not make the other
traces of a chosen representation integral.

## 2. A constant on one component requires a stronger input

If t_gamma is constant only on a specified irreducible component Z,
weak existence somewhere in M cannot be evaluated on Z without an
additional assertion. Nor does existence of infinitely many integral
points somewhere ensure an integral point on each component.

This is exactly the distinction addressed by de Jong--Esnault,
[Question 7.2](https://page.mi.fu-berlin.de/esnault/preprints/helene/146_dJ_esn_final.pdf),
pp. 443--444: it asks when the constructed systems can remain in a
specified locally closed locus. The authors rule out arbitrary loci
and discuss natural special cases. Their general weak-integrality
theorem therefore does not establish preservation of an arbitrary
component or of arbitrary interior-word trace fibers.

There is, however, a stronger theorem in rank two. Let Y be a smooth
quasi-projective complex variety with a smooth projective simple normal
crossings compactification. For G=SL_2 or PGL_2, a number field K, and
fixed boundary adjoint-quotient values C in (G/ad G)(O_K),
[Coccia--Litt, *Density of integral points in the Betti moduli of
quasi-projective varieties*, Theorem 1.1.2](https://arxiv.org/pdf/2507.00167)
proves potential Zariski density of integral points in the relative
character variety X_{G,C}(Y). Thus, after a finite number-field extension,
integral points are dense in the whole character variety. The boundary
values are required to be integral; the theorem does not require them
to be quasi-unipotent.

For SL_2 this implies that a trace constant on any geometric irreducible
component is an algebraic integer. Indeed, enlarge the number field to
define all components. Density supplies an integral point on that
component outside the other components, and evaluation of the trace at
that point gives the constant value. For projective X there are no
boundary conditions, so this applies to every component of its SL_2
character variety. For PGL_2 one uses an integral regular class function,
such as an adjoint trace, instead of the trace of a nonexistent preferred
two-dimensional lift.

These are statements about character varieties, including reducible
characters. They do not assert potential density in fibers obtained by
fixing arbitrary additional interior traces. Such fibers are not the
boundary-condition fibers appearing in the cited theorem.

## 3. Even dense integral points do not imply horizontal approximation

An elementary affine example separates this stronger integrality input
from the approximation of a prescribed valuation vector. Fix a prime p
and take the integral scheme A^1_Z, with two marked regular functions

    f=x,                 g=p x.

Its integer points are Zariski dense, and every integral regular
function that is constant on its generic fiber has an integer value.
Nevertheless, at the p-adic point x=p^{-2}, with v(p)=1, the negative
parts of the two valuations are

    (max(0,-v(f)), max(0,-v(g))) = (2,1).

For every semivaluation on the complex generic fiber that is trivial
on C^*, one has w(g)=w(f), since w(p)=0. Its corresponding two negative
parts are therefore equal. No such semivaluation, even after positive
rescaling, reproduces (2,1).

Equivalently, every complex sequence satisfies

    R_j^{-1} log|g(x_j)| - R_j^{-1} log|f(x_j)|
        = R_j^{-1} log p -> 0

whenever R_j tends to infinity and the expressions are defined. This
prevents the two distinct prescribed growth rates.

The example is not asserted to be a character variety with marked
trace functions. It shows that density of integral points and
integrality of constant functions, taken as abstract algebraic inputs,
do not imply horizontalization of arbitrary marked valuation data.
There is only one component here, so permission to change components
does not remove this logical limitation.

## 4. What this settles for the spectral question

The cited results exclude nonintegral constant-trace obstructions on
the whole fixed-determinant irreducible moduli problem, and the
Coccia--Litt theorem excludes them on individual SL_2 components of a
projective character variety. They do not alone identify the full
building length or Jordan data of a chosen p-adic point with a complex
boundary valuation. That comparison needs control of the marked
nonconstant functions as well.

The separate [finite-length Hopf approximation note](finite_length_tests_hopf_approximation.md)
obtains an accuracy-dependent rank-two conclusion by combining
finite-coordinate tropical approximation with compactness and DDW
continuity. Its exceptional-prime bound depends on the requested
accuracy; the integrality results above do not remove that dependence.
