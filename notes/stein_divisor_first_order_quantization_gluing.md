# What Stein vanishing does, and does not, glue from the local CK construction

5 September 2026. Independent audit of the passage from local
Cauchy--Kovalevskaya quantizations to a neighborhood of an entire
punctured divisor.

There is a useful unconditional first-order result: on a Stein
neighborhood, local compatible holomorphic connections on a fixed
Higgs bundle glue after correction by coherent endomorphism-valued
one-forms. This applies to the global normalization bundle in the
leading-residue-one case, and to an intrinsic intermediate bundle in
the remaining degree-three case.

The same argument does not produce an all-orders quantization.
Section 4 gives a first-order lift on a bidisk that cannot be extended
one further order, although the same central Higgs bundle has another
quantization valid to every order. This is a countercheck to an
inductive gluing argument, not an obstruction to realizing the
spectral cycle. In the integral rank-one situation, a global
first-order lift on the projective surface is already a sufficient
realization criterion, as recalled in Section 7.

## 1. The coherent torsor of compatible connections

Let \(U\) be a complex manifold, \(E\) a holomorphic vector bundle,
and
\[
          \theta\in H^0(U,\operatorname{End}(E)\otimes\Omega_U^1),
                  \qquad \theta\wedge\theta=0.
\]
A holomorphic connection \(D\) on \(E\) is called compatible here
if its induced exterior covariant derivative satisfies
\[
                              D_{\operatorname{End}}\theta=0.
\tag{1}
\]
Flatness of \(D\) is a separate condition.

Define the coherent sheaf
\[
 \mathcal K_\theta
  =\ker\left(
    b_\theta:\operatorname{End}(E)\otimes\Omega_U^1
          \longrightarrow\operatorname{End}(E)\otimes\Omega_U^2
        \right),
 \qquad
 b_\theta(\eta)=\eta\wedge\theta+\theta\wedge\eta.
\tag{2}
\]
The map \(b_\theta\) is \(\mathcal O_U\)-linear. It contains no
derivatives of its argument.

**Proposition 1.** Suppose compatible holomorphic connections exist
locally on \(U\). Their sheaf is a torsor under
\(\mathcal K_\theta\). In particular, if \(U\) is Stein, there
is a global compatible holomorphic connection \(D\).

**Proof.** Differences of connections are endomorphism-valued
holomorphic one-forms, and
\[
 (D+\eta)_{\operatorname{End}}\theta
                 =D_{\operatorname{End}}\theta+b_\theta(\eta).
\]
Thus the difference of two compatible connections lies in
\(\mathcal K_\theta\), and adding any local section of
\(\mathcal K_\theta\) preserves compatibility. Choose local
connections \(D_i\). On overlaps their differences form an additive
Čech cocycle in \(\mathcal K_\theta\). Cartan's theorem B gives
\(H^1(U,\mathcal K_\theta)=0\), so one can correct the \(D_i\)
by local sections of \(\mathcal K_\theta\) to make them agree.
\(\square\)

The primary source used for the vanishing is
[Cartan, *Faisceaux analytiques sur les variétés de Stein*,
Exposé 18, Section 4, Theorem B](https://www.numdam.org/item/SHC_1951-1952__4__A18_0.pdf).
Coherence of the kernel in (2) is essential; no assertion about
vanishing of arbitrary sheaf cohomology on a Stein space is used.

Put \(A_1=\mathbf C[h]/(h^2)\). The global connection from
Proposition 1 supplies
\[
                       \nabla_1=\theta+hD
                 \quad\hbox{on }E\otimes_{\mathbf C}A_1.
\tag{3}
\]
It satisfies the \(h\)-Leibniz rule and is integrable modulo
\(h^2\), because
\[
          \nabla_1^2
            =\theta\wedge\theta
                 +hD_{\operatorname{End}}\theta+h^2F_D.
\tag{4}
\]
Thus Proposition 1 glues actual first-order quantizations on the
fixed underlying bundle. It does not merely glue their symbols.

## 2. Application to a whole generic divisor

Let \(D^\circ\) be a smooth divisor after deleting finitely many
points from each compact component, including at least one point
on each component. It is an open Riemann surface and is Stein.
Regard it as a closed submanifold of the surface with those
deleted points removed. Siu's theorem supplies a Stein
neighborhood \(U\) contained in any preassigned neighborhood on
which the spectral data under discussion are defined:
[Siu, *Every Stein subvariety admits a Stein neighborhood*,
Invent. Math. 38 (1976), 89--100](https://doi.org/10.1007/BF01390170).
Only this neighborhood assertion is needed; no global product
coordinates or holomorphic triviality of the normal bundle are
assumed.

Suppose a selected smooth normalization tube
\(\pi:\Sigma\to U\) is finite and is locally
\((u,s)\mapsto(u^e,s)\) along its reduced ramification divisor
\(\widetilde D\). Assume the centered spectral form has a
normalized local primitive and leading normal coefficient
\[
                  p=u^{em+1}a(u,s),\qquad a\text{ a unit}.
\tag{5}
\]
Then \(E=\pi_*\mathcal O_\Sigma\) is a global vector bundle.
Multiplication by the spectral covector defines its global
Higgs field. The
[local CK theorem](cyclic_residue_normalization_quantization.md)
gives compatible holomorphic connections on this exact bundle
near each point of \(D^\circ\). Away from the divisor the
finite cover is étale and the same local existence is immediate
from the closed eigenforms. Shrink \(U\) inside their union,
and then take a Stein neighborhood as above. Proposition 1
gives a global first-order lift (3) on \(U\).

The residue-two case in degree three has an equally intrinsic
global central bundle. Inside \(\pi_*\mathcal O_\Sigma\), put
\[
        \mathcal A'
          =\mathcal O_U+
             \pi_*\mathcal I_{\widetilde D}^{\,2}.
\tag{6}
\]
In a chart \(z=u^3\), this is
\[
      R+u^2\mathbf C\{u,s\}
             =R[u^2]
             =R\cdot1\oplus R\cdot u^2\oplus R\cdot u^4.
\tag{7}
\]
It is therefore locally free of rank three; definition (6)
is independent of the choice of \(u\) and \(s\).
For centered \(p=u^{3m+2}a\), closedness gives
\(q\in u^{3m+5}\mathbf C\{u,s\}\). Both coefficients
preserve (6), so it carries the exact original spectral Higgs
action. The residue-two theorem in the CK note applies to this
bundle: its intermediate algebra \(R[p/z^m]\) is exactly (7).
Proposition 1 again gives a first-order quantization on all of \(U\).

Consequently the local degree-three theorem has the following
global first-order consequence.

**Corollary 2.** A whole generic divisor has a Stein neighborhood
carrying a holomorphic first-order quantization of its spectral
cycle whenever its individual transverse normalization components
are covered by (5) or by the degree-three residue-two construction,
and the corresponding finite normalization data are defined
there. Arbitrary generic multiplicities are allowed.

If components are permuted along \(D^\circ\), use the actual
finite étale normalization-label cover and finite étale
pushforward described in
[the direct divisor construction, Section 2](generic_divisor_direct_holomorphic_quantization.md).
The bundles just specified are intrinsic on that cover.
Direct sums and finite étale pushforward give the global bundle
on \(U\), with each component counted once. Equivalently,
after this assembly local compatible connections still exist,
so Proposition 1 applies on \(U\).

No chosen arithmetic phase, norm block, smooth microline, or
square-root trivialization is used for this first-order
statement. It constructs a complex coherent symbol and its
first-order lift; it does not assert comparison with the
arithmetic microlocal object.

## 3. What Cartan B permits at a later fixed order

On a surface, suppose a fixed first-order lift has been written
as \(\theta+hD\). An extension through the next order on the
same bundle must have the form
\[
                       \theta+hD+h^2\eta.
\]
Its coefficient of \(h^2\) in curvature is
\[
                              F_D+b_\theta(\eta).
\tag{8}
\]
Thus the obstruction to this extension is the global section
\[
 [F_D]\in H^0\left(
        U,\operatorname{coker}b_\theta\right).
\tag{9}
\]
Vanishing of this section is a sheaf-local solvability
condition. Once it vanishes, Stein vanishing of
\(H^1(U,\mathcal K_\theta)\) gives a global solution of
(8). Vanishing of \(H^2\) of a coherent sheaf does not itself
make (9) vanish.

The same statement holds at every later fixed order. Given
an already chosen integrable truncation, the next curvature
coefficient is a global endomorphism-valued two-form. Adding
the next connection coefficient changes it by \(b_\theta\).
On a Stein base, stalkwise solvability for that particular
truncation implies global solvability. Local existence of
some all-orders lift of the central Higgs field is a
different assertion.

For the cyclic matrix model
\[
            \theta=z^mC\,dz+z^{m+1}D_0\,ds,
                       \qquad [C,D_0]=0,
\]
the commutator calculation identifies the image as
\[
     \operatorname{im}b_\theta
       =z^m\operatorname{im}(\operatorname{ad}_C)\,dz\wedge ds.
\tag{10}
\]
Indeed one inclusion follows because \(D_0\) commutes with
the cyclic \(C\) and hence is a polynomial in \(C\);
the other is obtained by setting the \(dz\) coefficient
of the argument of \(b_\theta\) to zero.
The cokernel has the centralizer trace tests, as well as
additional divisor-supported torsion when \(m>0\).
This is a concrete obstruction sheaf, not a Čech gerbe
whose disappearance follows just from a degree-two
cohomology vanishing.

## 4. A chosen first-order lift need not lift one more order

Take a bidisk with coordinates \(z,s\), a trivial rank-\(e\)
bundle, and any \(s\)-independent holomorphic matrix \(A(z)\).
Set
\[
              \theta=A(z)\,dz,\qquad
              D_{\mathrm{bad}}=d+z\,ds\cdot I.
\tag{11}
\]
The scalar connection term commutes with \(A\), and
\(d\theta=0\), so \(D_{\mathrm{bad}}\theta=0\).
Therefore \(\theta+hD_{\mathrm{bad}}\) is an integrable
first-order lift. But
\[
                F_{D_{\mathrm{bad}}}=I\,dz\wedge ds.
\]
If it extended modulo \(h^3\), (8) would imply
\[
                 I+[A(z),\eta_s]=0.
\tag{12}
\]
Taking traces gives \(e=0\), a contradiction over
\(\mathbf C\).

This countercheck applies inside the degree-three examples:
take \(A=z^mT\), where \(T\) is multiplication by \(u\)
in \(\mathbf C\{u,s\}\) over \(z=u^3\). The same
central Higgs bundle has the exact all-orders
quantization \(\theta+hd\). What fails is extension of
the particular first-order lift (11).

Allowing deformation of the underlying bundle does not repair
this particular local countercheck. On a bidisk a vector-bundle
deformation can be trivialized, with a prescribed trivialization
at the preceding finite order, by Cartan B applied to
\(\operatorname{End}(E)\). Thus an extension would still
give equation (12) in a compatible trivialization.

The example does not say that the spectral cycle has no
quantization or no complex realization. It prevents one
from gluing arbitrary first-order local choices and then
invoking local CK existence to lift the resulting truncation
without further checks.

## 5. Formal bundle deformations on a Stein base

The same elementary fact applies on a general Stein \(U\).
If a compatible system of holomorphic vector-bundle
deformations \(E_n\) over
\(\mathcal O_U[h]/(h^{n+1})\) reduces to \(E\), then
there are compatible isomorphisms
\[
                    E_n\simeq E\otimes
                                  \mathbf C[h]/(h^{n+1}).
\tag{13}
\]
To prove this, suppose an isomorphism has been chosen at
order \(n-1\). Lift it locally to order \(n\). The
differences of these lifts form a Čech cocycle in
\(h^n\operatorname{End}(E)\), which is additive at that
order. Cartan B kills the cocycle, and gives a lift of
the specified preceding isomorphism. Induct on \(n\).

Thus in the vector-bundle setting, permitting formal
deformation of the bundle does not by itself remove the
connection obstruction (9) on a Stein tube. It is harmless
to work on the fixed formal bundle \(E[[h]]\), but one
must still solve the successive curvature equations.

These assertions concern coefficients holomorphic on an
actual neighborhood \(U\) and formal only in \(h\).
A construction in the completion along \(D^\circ\), with
coefficients merely formal in a normal coordinate \(z\),
is weaker: it does not provide such a neighborhood or
a coherent analytic \(\mathcal W(0)\)-lattice there.
No formal-to-analytic convergence in the normal direction
is claimed.

## 6. A separate obstruction on a compact base

The Stein qualification cannot be dropped. Let \(C\) be a
smooth projective curve of genus \(g\ge2\), choose a square
root \(S^2=K_C\), and consider the usual rank-two Higgs
bundle
\[
        E=S\oplus S^{-1},\qquad
        \theta=\begin{pmatrix}0&q\\1&0\end{pmatrix},
                       \quad q\in H^0(C,K_C^2).
\tag{14}
\]
The entries are understood as maps between the displayed
summands after tensoring with \(K_C\).
Choose \(q\) with smooth integral spectral cover. This is
a stable degree-zero Higgs bundle and its spectral data
are complex-realizable.

However \(E\) admits no holomorphic connection. A
holomorphic connection on \(E\), followed by the
holomorphic projection onto the direct summand \(S\),
would induce a holomorphic connection on \(S\).
Such a line bundle on a compact curve has degree zero,
whereas \(\deg S=g-1>0\).
This is the elementary line-bundle part of
[Atiyah's holomorphic-connection criterion](https://www.ams.org/journals/tran/1957-085-01/S0002-9947-1957-0086359-5/S0002-9947-1957-0086359-5.pdf).

It follows that local expressions
\(\theta+h(d+\Omega_i)\) cannot glue on this fixed
holomorphic bundle to a global family of that form.
Pullback to \(C\times C'\), for any projective curve
\(C'\), gives the same surface countercheck by restriction
to \(C\times\{c'\}\).
This does not obstruct a formal family with deforming
underlying holomorphic bundle, nor a suitable global
quantization: the spectral data in (14) are already
realized by nonabelian Hodge theory.

## 7. Relevance to the spectral-realization goal

The first-order conclusion of Corollary 2 is useful on
its own. The
[first-order audit, Section 3](first_order_quantization_arbitrary_cycle_audit.md#3-a-valid-arbitrary-cycle-consequence)
proves that a pure rank-one coherent spectral module
on an integral surface finite over a smooth projective
surface, with a global flat first-order holomorphic
connection lift, already gives complex spectral
realizability. Its proof uses the Atiyah-class trace
identity and generic rank-one stability; it needs no
all-orders extension.

Corollary 2 constructs such first-order data only on a
neighborhood of the punctured divisor. Matching them
to the complement and extending through the remaining
points are additional steps. For arbitrary spectral
cycles, the first-order criterion also requires the
semistability hypothesis stated in the cited audit.
The all-orders failure in Section 4 therefore does
not supply an obstruction to the intended existence
problem.
