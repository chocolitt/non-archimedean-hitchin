# A primitive supplies the relative half-canonical line near a smooth ramification component

5 September 2026. Independently audited construction proposed by the main task.

This note treats a selected transverse component of the spectral
normalization which is **embedded and smooth as a Lagrangian** near
the generic ramification divisor. Its ramification index may be
arbitrary, and its primitive may contain several characters of the
local cyclic covering. The primitive produces an actual holomorphic
relative half-canonical line. The smooth quantization theorem then
gives an untwisted quantization with a global order-zero lattice.
Finite projection yields a formal integrable connection on the base
tube. None of these assertions prescribes the arithmetic microline
or glues this connection to a predetermined complement object.

## 1. Geometric hypotheses

Let \(B\) be a sufficiently small neighborhood of a smooth connected
divisor \(D\) in a complex surface. Let
\[
             \pi:\Sigma\longrightarrow B
\]
be a finite map of degree \(e\geq2\), with \(\Sigma\) smooth.
Assume that \(\widetilde D=(\pi^{-1}D)_{\mathrm{red}}\) maps
isomorphically to \(D\), and that locally along this divisor
\[
           (u,s)\longmapsto(z=u^e,s).
\tag{1}
\]
There is no other ramification in the chosen tube. These hypotheses
are obtained for an individual transverse normalization component by
the finite étale label cover in
[the direct divisor construction](generic_divisor_direct_holomorphic_quantization.md#2-the-cover-labeling-normalization-components).

Suppose there is a closed Lagrangian embedding
\[
              \iota:\Sigma\hookrightarrow T^*B
\]
over \(B\). Write its tautological covector in (1) as
\(p(u,s)\,dz+q(u,s)\,ds\). Here the coefficients are holomorphic
on \(\Sigma\), and the associated pulled-back one-form is closed.
Assume immersion along \(\widetilde D\), equivalently
\[
                   \partial_u p(0,s)\ne0.
\tag{2}
\]
Indeed, closedness gives
\(\partial_u q=e u^{e-1}\partial_s p\), so
\(\partial_u q(0,s)=0\), and the vertical derivative of
\(\iota\) is detected by \(\partial_u p\).

It is enough initially to have this immersion at general points of
the selected normalization component. Its finite map into \(T^*B\)
is then an embedding after shrinking the tube: near each point of
\(\widetilde D\), the coordinates \((p,s)\) are injective, and
there is only one selected normalization point over each point of
\(D\). Distinct other normalization components can be treated
separately even if their cotangent images meet this one.

## 2. The normalized primitive and its divisor

The mean of the \(e\) eigen-covectors is an invariant holomorphic
closed one-form \(\alpha\) on \(B\). Subtract \(\pi^*\alpha\)
from the tautological form. This operation leaves (2) unchanged and
makes its restriction over \(\widetilde D\) zero. Continue to
write its coefficients as \(p,q\). Locally,
\[
 p=uP(u,s),\qquad P(0,s)\ne0,
 \qquad \partial_u q=e u^{e-1}\partial_s p.
\tag{3}
\]
Consequently \(q\) is divisible by \(u^{e+1}\). The integration
constant vanishes because \(q(0,s)=0\).

Choose the local primitive with value zero on \(\widetilde D\).
Then
\[
 dH=e u^{e-1}p\,du+q\,ds,
 \qquad
 H=u^{e+1}A(u,s),\qquad
 A(0,s)=\frac{e}{e+1}P(0,s)\ne0.
\tag{4}
\]
These primitives glue globally on a smaller normalization tube.
After matching points of \(\Sigma\), differences of local
primitives are constants, and their restrictions to the divisor
are zero. One may use a tubular cover whose relevant overlap
components meet the divisor. Equivalently, the normalization tube
retracts onto \(\widetilde D\); the centered closed form restricts
to zero there and hence has zero periods on the tube.

Thus \(H\) is an actual global holomorphic function and
\[
                      \operatorname{div}(H)=(e+1)\widetilde D.
\tag{5}
\]
No assertion is made that \(H\) transforms by a single nontrivial
character of the transverse deck group. In particular, its powers
need not descend to a function on \(B\).

## 3. An actual relative square root

Put \(L=\mathcal O_\Sigma(\widetilde D)\). The Jacobian of
(1) has divisor \((e-1)\widetilde D\), giving the canonical
ramification-line identification
\[
       \omega_{\Sigma/B}
       :=\omega_\Sigma\otimes\pi^*\omega_B^{-1}
       \simeq L^{e-1}.
\tag{6}
\]
Equation (5) supplies a specified trivialization of \(L^{e+1}\).
Therefore
\[
 S:=\mathcal O_\Sigma(-\widetilde D)=L^{-1},
                  \qquad S^{\otimes2}\simeq\omega_{\Sigma/B}.
\tag{7}
\]
Explicitly, division by \(H\) identifies
\(\mathcal O_\Sigma(-2\widetilde D)\) with
\(\mathcal O_\Sigma((e-1)\widetilde D)\); compose with (6).
This works for every \(e\). It is an isomorphism of holomorphic
line bundles, not only a numerical divisibility statement.

## 4. Which gerbe is neutralized

The precise primary source is D'Agnolo--Schapira,
[*Quantization of complex Lagrangian submanifolds*](https://arxiv.org/pdf/math/0506064).
Example 3.5 defines the constant-band half-form twist by choosing
square roots \(s_{ij}\) of canonical transition functions and using
the signs \(c_{ijk}=s_{ij}s_{jk}s_{ik}^{-1}\). Theorem 9.1
constructs a good simple WKB module with this twist. Their ambient
algebroid uses differential operators acting on half-forms, as in
Sections 4 and 7.

For the ordinary cotangent algebra acting on functions, remove the
base half-form factor. Here is the relative calculation. Choose
local frames \(v_i\) of \(\omega_B\) and \(\ell_i\) of
the line \(S\) in (7). Their products
\[
                    \ell_i^2\,\pi^*v_i
\tag{8}
\]
are frames of \(\omega_\Sigma\). If
\(\ell_j=a_{ij}\ell_i\) and \(v_j=b_{ij}v_i\), the
corresponding local square-root transition on \(\Sigma\) is
\(a_{ij}\sqrt{\pi^*b_{ij}}\). Dividing by the base half-form
transition leaves exactly \(a_{ij}\). These satisfy the honest
cocycle identity. Thus (7) neutralizes the relative half-form twist
for the **untwisted** cotangent WKB algebra.

There is no further obstruction arising merely because the half-form
algebroid has constant coefficients whereas the square root is
holomorphic. An actual square root makes its sign cocycle one after
the above choice of frames. The square-root line need not itself be
flat. In fact Example 3.5 gives a weaker possible neutralization by
a square root up to tensoring with a flat line; the actual root (7)
is sufficient without that relaxation.

## 5. Why a global integral lattice is available

One must retain more than the bare existence of some simple Laurent
object. In the proof of D'Agnolo--Schapira Theorem 6.1, the local
simple generators have order zero. Equation (6.1) normalizes the
transition operators to have the prescribed invertible principal
symbols. Theorem 9.1 passes this construction through the
parameter-preserving centralizer of Section 7.

Apply that construction after the order-zero untwisting in Section 4.
The transition maps carry the submodule generated by a local simple
generator under order-zero operators onto the corresponding
submodule in the next chart: both the map and its inverse have
order zero along the support. Consequently these submodules glue
to a global coherent \(\mathcal W_B(0)\)-lattice \(N^0\),
with no \(\hbar\)-torsion and with a line-bundle classical symbol
on \(\Sigma\). Tracking the frames in (8) permits the symbol to
be chosen as \(S\).

For clarity, the passage through the centralizer preserves this
lattice assertion, not just its Laurent localization. The centered
support has the global Legendrian lift \(t=-H\) in the standard
contactification with contact form \(dt+\lambda\) and
\(\tau\ne0\). Locally take a parameter-preserving contact chart
in which this lift is the standard zero-section model. In that
model the descended order-zero lattice is generated by the same
generator under \(\mathcal W_B(0)\). Filtered quantized contact
changes preserving the parameter transport this equality. Thus the
normalized transition maps restrict to the descended lattices.
This argument uses the actual construction; goodness alone would
only guarantee lattices on relatively compact open sets and would
not settle the whole noncompact tube.

Restore the mean form \(\alpha\) by cotangent translation. Its
quantization is the order-preserving automorphism sending
\(\hbar v\) to \(\hbar v+\alpha(v)\) for base vector fields
\(v\). Locally it is conjugation by an exponential of a primitive
of \(\alpha/\hbar\), with the choice of sign determined by the
conjugation convention. Different primitives differ by constants,
so the algebra automorphisms agree on overlaps. Closedness of
\(\alpha\) verifies the commutation relations. No period
condition on \(\alpha\) is needed.

## 6. Finite projection gives the desired formal connection

Complete the lattice \(\hbar\)-adically and denote it by \(N\).
Its support is \(\Sigma\), finite over \(B\). The finite
projection theorem for the ordinary cotangent quantization gives
\[
                  E=\pi_*N
\]
as a coherent \(\mathcal O_B[[\hbar]]\)-module without
\(\hbar\)-torsion, carrying the commuting actions of
\(\hbar\partial_{x_i}\). These define an integrable formal
\(\hbar\)-connection. The relevant primary finite-projection
statements are Petit, [Sections 3.2--4](https://orbilu.uni.lu/bitstream/10993/19310/1/codim3v36arxiv.pdf),
especially Propositions 3.16 and 3.20.

Its reduction is \(\pi_*S\), which is locally free of rank
\(e\): the finite map between smooth surfaces is flat, and a
line bundle on its source pushes forward to a locally free module.
Formal Nakayama and \(\hbar\)-flatness then show that \(E\)
is locally free over \(\mathcal O_B[[\hbar]]\). Its central
Higgs field has the selected embedded spectral component with
multiplicity one. Direct sums supply any prescribed generic
multiplicity. The finite étale label-cover pushforward handles
permuted normalization components without increasing their intended
contributions.

The output here is a formal connection, with a convergent WKB origin
in the sense of factorial symbol estimates. Convergence as a power
series in a nonzero complex value of \(\hbar\) is not asserted.
Neither is finite monodromy for an underlying vector bundle.

## 7. Limits

The hypothesis is smooth embedded normalization near the chosen
ramification component, equivalently the nonzero vertical derivative
in (2) in this setting. It allows arbitrary ramification index and
mixed deck characters. It does not treat a component whose map to
the cotangent bundle fails to be immersive along the divisor.

No chosen arithmetic microline is retained, and no compatibility
with a fixed quantization away from \(D\) is supplied. Even though
several separately embedded normalization components may intersect
in their cotangent images, their direct-sum quantization only claims
the resulting spectral cycle; it does not prescribe the original
singular coherent module or its gluing at those intersections.
