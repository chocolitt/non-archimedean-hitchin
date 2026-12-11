# A weight-one comparison for the quintic and the other odd monomial cones

6 September 2026. The action and its primitive were proposed in the
main task and checked independently in this audit, including the
primary-source comparison statements.

**Subsequent consequence in the same continuation.** The
[torus-weight argument](quintic_cone_exclusion.md) uses this comparison
and now excludes the clean complex rank-one object without needing
its symbol to be CM. The scope statements below concern the
weight-one comparison by itself.

For these cones, a clean complex-coefficient real microsheaf does
admit the complex-contact enhancement needed to apply microlocal
Riemann--Hilbert. This removes a comparison issue. It does not
show that the resulting regular lattice has Cohen--Macaulay
symbol, and it does not change coefficients from a finite field
to the complex numbers.

## 1. The integral action and its primitive

For an odd integer \(n\ge3\), let
\[
 Y_n=\left\{(a,b,c,d)
          =(u^n,u^{n-1}v,uv^{n-1},v^n)\right\}
        \subset V=\mathbf C^4,
 \qquad
 \Omega=da\wedge dd-\frac n{n-2}\,db\wedge dc.
\tag{1}
\]
Put
\[
 Z_{\rm rad}=\frac12
       (a\partial_a+b\partial_b+c\partial_c+d\partial_d),
 \qquad \lambda_{\rm rad}=\iota_{Z_{\rm rad}}\Omega.
\]
The normalization parametrization is Lagrangian for (1).
Since the radial vector field is tangent to \(Y_n\), the
one-form \(\lambda_{\rm rad}\) vanishes on its smooth locus.

Consider the integral \(\mathbf C^*\)-action with weights
\[
 (w_a,w_b,w_c,w_d)
       =\left(\frac{n+1}{2},\frac{n-1}{2},
                         \frac{3-n}{2},\frac{1-n}{2}\right).
\tag{2}
\]
Each symplectic pair has total weight one. Hence, writing
\(f_t\) for this action,
\[
                           f_t^*\Omega=t\Omega.
\tag{3}
\]
The monomial ideal of \(Y_n\) is preserved. One way to check
this is to assign rational weights
\[
                    w_u=\frac{n+1}{2n},\qquad
                    w_v=\frac{1-n}{2n}.
\]
They give exactly the four integer weights (2). Different
choices of roots on the normalization differ by simultaneous
scalar multiplication in \(\mu_n\), which fixes all four
degree-\(n\) monomials. Equivalently every binomial relation
between them has equal weights on both sides.

Let \(Z_1\) generate (2), and put
\(\lambda_1=\iota_{Z_1}\Omega\). Direct contraction gives
\[
       \lambda_1-\lambda_{\rm rad}=dH,\qquad
       H=\frac n2(ad-bc).
\tag{4}
\]
Here \(ad=bc=u^nv^n\) on \(Y_n\), so \(H|_{Y_n}=0\).
In particular both primitives vanish along the smooth
Lagrangian locus.

For the quintic, the weights are
\[
                              (3,2,-1,-2).
\]
Their negative entries are important for the next step:
a small Euclidean ball is not an invariant open set.

## 2. Globalizing the germ using the positive radial flow

Start with a real microsheaf germ supported exactly on
\(Y_n\), for the exact symplectic structure
\((V,\operatorname{Re}\lambda_{\rm rad})\), with canonical
Maslov data. Assume finite constructibility, and generic
microstalk equal to a rank-one module in one degree.

[Nadler--Shende, *Sheaf quantization in Weinstein
symplectic manifolds*, Remark 9.23](https://arxiv.org/pdf/2007.10154v4)
shows that an object with conic microsupport is
Liouville-equivariant: quantization of the isotopy has zero
cotangent component in the time direction, so the family
is locally constant in that direction.

Apply this to the positive radial action, not to (2).
Transport the germ to increasing radial dilates of its
neighborhood. The identifications on intersections are
coherent along the contractible real flow parameter.
Descent gives an object on all of \(V\) supported on the
full affine cone, with the original germ at the vertex.
This procedure retains the vertex neighborhood and does
not extend by zero at an artificial boundary.

The contactomorphism
\[
 (V\times\mathbf R,dt+\operatorname{Re}\lambda_1)
       \longrightarrow
 (V\times\mathbf R,dt+\operatorname{Re}\lambda_{\rm rad}),
 \qquad
             (x,t)\longmapsto(x,t+\operatorname{Re}H(x))
\tag{5}
\]
identifies the two supported real categories. It fixes
\(Y_n\times\{0\}\) pointwise. Its action on contact
distributions is the identity after projection to \(TV\);
thus it also respects the canonical Maslov data.

After (5), the object lives globally in the category for
\(\lambda_1\). The whole space \(V\) is invariant under
the weight-one action (2).

## 3. The complex-contact enhancement

[Côté--Kuo--Nadler--Shende, *Perverse microsheaves*,
Theorem 5.16](https://arxiv.org/pdf/2209.12998v3)
applies to a Liouville field integrating to a weight-one
\(\mathbf C^*\)-action, on invariant open sets. Its
proof, equations (23)--(24), identifies the relevant
contactification category on \(V\) with
\[
                  \mu\operatorname{sh}_V(V)
                              \otimes\operatorname{loc}(\mathbf C^*).
\tag{6}
\]
The theorem respects complex-constructible support.

Tensor the global object above with the constant rank-one
local system on the extra \(\mathbf C^*\). This gives
an actual complex-contact microsheaf on
\[
                (V\times\mathbf C_t,\ dt+\lambda_1),
\]
supported on the Legendrian \(Y_n\times\{0\}\).
The change of variables in the cited proof preserves this
support condition because (2) preserves \(Y_n\).
Restriction at the parameter value \(1\) recovers the
original real object; the constant factor inserts no
additional local system along \(Y_n^{\rm reg}\).

The comparison step is available for the coefficient
rings allowed in *Perverse microsheaves*, including
finite fields. A differential-module conclusion in the
next paragraph requires complex coefficients.

For finite-dimensional complex coefficients, a uniform
shift makes the enhancement perverse: the perverse
microlocal criterion in Section 6 of that paper is
tested by the microstalks on the smooth characteristic
locus. The support here is irreducible with connected
smooth locus and generic rank one.
The complex-contact Riemann--Hilbert theorem then gives
a regular holonomic microdifferential module with
generic multiplicity one and support precisely the
Legendrian lift of \(Y_n\):
[Côté--Kuo--Nadler--Shende, *The microlocal
Riemann--Hilbert correspondence for complex contact
manifolds*, Theorem 7.15](https://arxiv.org/pdf/2406.16222v2).

## 4. What this does not prove

The conclusion is an existence statement for a
complex-contact enhancement of the given complex real
microsheaf. It is stronger than merely identifying
abstract endomorphism algebras, and it preserves the
smooth microline with the stated Maslov normalization.

It supplies neither a Cohen--Macaulay classical symbol
nor a Hodge filtration. The canonical regular-lattice
theorem used in
[the CM audit](regular_holonomic_cm_lattice_audit.md)
gives a torsion-free rank-one symbol, which may still
have a finite-colength defect at the vertex.
Consequently the exclusions of all CM quintic symbols
in
[the first-order quantization computation](monomial_cone_first_order_quantization.md)
cannot yet be promoted, by this comparison alone, to
exclusions of all clean complex microsheaves.

Finally, a finite-field object and its
complex-contact enhancement remain finite-field
objects. Choosing a character of its smooth
rank-one monodromy does not construct a
complex-coefficient singular extension.

## 5. A precise countercheck to deriving depth from equivariance alone

The additional action does not supply a commutative-algebra
reason for the canonical symbol to be CM. This can be seen
on the quintic itself, without changing its smooth line.
Let
\[
 A=\mathbf C\{u^5,u^4v,uv^4,v^5\},\qquad
 B=\mathbf C\{u,v\}^{\mu_5},
\]
where \(\mu_5\) acts by simultaneous scalar multiplication.
The finite normalization \(B\) agrees with \(A\) away
from the vertex. For \(j\in\{0,\ldots,4\}\), let \(M_j\)
be the module of series of scalar character \(j\), as in
the monomial-cone computation.
It is a rank-one \(B\)-module and is CM: over
\(\mathbf C\{u^5,v^5\}\) it is free on the five
monomials \(u^a v^b\) with \(0\le a,b<5\) and
\(a+b\equiv j\pmod5\).

Write \(\mathfrak m_B\) for the maximal ideal of \(B\), and put
\[
                         F_j=\mathfrak m_BM_j.
\]
This is torsion-free of rank one over \(A\), and
\[
                   F_j|_{Y_5^{\rm reg}}
                         =M_j|_{Y_5^{\rm reg}}.
\]
The quotient \(Q_j=M_j/F_j\) is nonzero and has finite
length. Local cohomology of
\(0\to F_j\to M_j\to Q_j\to0\) gives
\[
                        H^1_{\{0\}}(F_j)\simeq Q_j\ne0,
\]
so \(F_j\) has depth one and is not CM.

Both modules carry the weight-one equivariance in Section 1.
Explicitly, give a monomial \(u^a v^b\) of \(M_j\)
the integral weight
\[
                         \frac{3a-2b+2j}{5}.
\]
It is integral because \(a+b\equiv j\pmod5\).
Multiplication by the four generators of \(A\) then has
weights \((3,2,-1,-2)\), as required. The ideal
\(\mathfrak m_B\) and the submodule \(F_j\) are
invariant. They are also homogeneous for positive radial
dilation.

Thus even a prescribed smooth rank-one line, radial
homogeneity, and the new integral weight-one action do
not force a torsion-free symbol to be CM. This is a
counterexample to that purely algebraic inference, not
a construction of a quantized \(F_j\). It does not
show that any \(F_j\) can occur as a canonical
regular-microdifferential symbol.

An actual Hodge enhancement would still suffice:
the Hodge filtration has CM associated graded, as
recalled in
[Saito--Schnell, *Graded duality for filtered
\(\mathcal D\)-modules*](https://www.math.stonybrook.edu/~cschnell/pdf/papers/GD.pdf).
The conditional Hodge criterion in
[the CM audit, Section 6](regular_holonomic_cm_lattice_audit.md#6-a-precise-conditional-hodge-enhancement-criterion)
then applies. The comparison proved above constructs
a regular holonomic object; it does not construct this
additional filtration.
