# A global DQ lattice is a sufficient bridge to a Higgs realization

Audited research memorandum, 4 September 2026. The reflexive-hull argument
below was proposed by the main task and independently checked here. It
removes the need to assume that the initially chosen lattice has a pure or
Cohen--Macaulay classical fiber. The existence of the required global
quantization is a separate hypothesis.

**Upgrade, 5 September 2026.** The integral multiplicity-one restriction
has now been removed from the sufficient global bridge. For any coherent
\(h\)-flat integrable formal \(h\)-connection, semistable reduction
preserves the generic central spectral cycle, including all multiplicities,
and produces a Chern-zero polystable Higgs realization. See the complete
[arbitrary-cycle proof](dq_semistable_reduction_arbitrary_cycles.md).
The shorter integral-case proof below is retained; in that case its
explicit formula for \(E\) and automatic stability still apply. Constructing
the required global good untwisted complex quantization from arithmetic
data remains a separate problem.

## 1. The algebraic statement

Let X be a connected smooth projective complex surface, let
\(R=\mathbf C[[h]]\), and put \(X_R=X\times\operatorname{Spec}R\).
Suppose that a coherent \(\mathcal O_{X_R}\)-module \(\mathcal F\), flat over R,
has an integrable relative h-connection
\[
 \nabla:\mathcal F\longrightarrow
 \mathcal F\otimes\Omega^1_{X_R/R},\qquad
 \nabla(fs)=f\nabla(s)+h\,df\otimes s.
\]
Suppose that the generic Higgs module of \(\mathcal F/h\mathcal F\), over
\(\mathbf C(X)\), is one-dimensional over a field extension of degree r.
Equivalently, its generic spectral algebra is the function field of an
integral finite spectral surface Y of degree r, acting with multiplicity one.
No normality assumption on Y is made.

This sufficient hypothesis does not require the formal quantization
to lift to a regular microdifferential object on a contactification.
That is a strictly stronger intermediate requirement for a prescribed
local quantization: [the contact-primitive constraint](contact_primitive_constraint_on_quantization_symbols.md)
constructs an irreducible rank-one example with a free base lattice
which has no such clean microdifferential lift. Consequently a direct
construction of the formal connection in this section may avoid a
real additional comparison problem.

Kuwagaki's sectorial hbar Riemann--Hilbert correspondence offers a
different nonconic intermediate category, but its main coefficients
already invert hbar. The [applicability audit](hbar_riemann_hilbert_direct_bridge_audit.md)
records why it does not automatically supply the global formal
lattice assumed here.

**Proposition.** There is a stable Higgs vector bundle \((E,\theta)\) on X
with the same spectral cycle \([Y]\), with
\(c_1(E)=c_2(E)=0\) in rational cohomology. In fact one can take
\[
 E=\mathcal F^{**}/h\mathcal F^{**}.
\]
Here the double dual is taken on the regular three-dimensional scheme
\(X_R\), not on its central fiber.

### Proof

**The total sheaf is torsion-free.** After inverting h, the operator
\(h^{-1}\nabla\) is an integrable connection on a coherent sheaf on the
smooth variety \(X_{\mathbf C((h))}\). A coherent sheaf with a connection in
characteristic zero is locally free. Thus any total-space torsion of
\(\mathcal F\) disappears after inverting h. Such torsion is h-power torsion,
and R-flatness excludes it.

**Take the total-space reflexive hull.** Set \(\mathcal G=\mathcal F^{**}\).
It is a coherent reflexive sheaf on the regular scheme \(X_R\).
The inclusion \(\mathcal F\subset\mathcal G\) is an isomorphism outside a
closed subset Z of codimension at least two. Both \(\mathcal G\) and
\(\mathcal G\otimes\Omega^1_{X_R/R}\) satisfy Hartogs extension across Z.
Apply the original connection to sections on the complement of Z and extend
their images. This defines a unique h-connection on \(\mathcal G\).
Its Leibniz rule and integrability hold because they hold off Z and the
target sheaves are torsion-free. Also \(\mathcal G\) is R-flat, since it has
no h-torsion.

**The new central fiber is torsion-free.** Put \(E_0=\mathcal G/h\mathcal G\).
At a point of the central fiber of positive codimension in X, reflexivity
gives depth at least two for \(\mathcal G\) on \(X_R\). As h is a
nonzerodivisor, the depth of \(E_0\) is at least one. At the generic point
of X, the ambient local ring of \(X_R\) is a DVR and \(\mathcal G\) is free.
Consequently \(E_0\) satisfies S1 and has full support on the integral
surface X; it is torsion-free. At that same generic point the original
\(\mathcal F\) was already a free module over the DVR, so passing to
\(\mathcal G\) changes neither the generic central module nor its Higgs
operator. The spectral cycle therefore remains \([Y]\).

**Its numerical Chern classes vanish.** Flatness and properness imply, for
every line bundle L on X,
\[
 \chi(X,E_0\otimes L)
 =\chi(X_{\mathbf C((h))},\mathcal G[1/h]\otimes L).
\]
The generic vector bundle has an integrable connection, hence has zero
positive Chern classes numerically. One can justify this without identifying
\(\mathbf C((h))\) with a subfield of \(\mathbf C\) over \(\mathbf C\):
spread the vector bundle and its connection to a nonempty finite-type
\(\mathbf C\)-scheme, shrink so that it is a vector bundle with integrable
connection, and choose a complex closed point. Its Chern classes vanish by
the usual complex connection argument. Euler characteristics of all its
line-bundle twists are constant in this family. Thus
\[
 \chi(X,E_0\otimes L)=r\chi(X,L).
\]
Riemann--Roch, applied to all powers of every L, gives
\(c_1(E_0)\cdot D=0\) for every divisor D. The Hodge index theorem implies
that its divisor class vanishes in rational cohomology. Applying the same
identity with \(L=\mathcal O_X\) then gives \(\int_X c_2(E_0)=0\).

**The point defect vanishes.** The Higgs field extends to the vector bundle
\(E=E_0^{**}\) on the smooth surface X. Any nonzero proper invariant
subsheaf of smaller rank would yield a proper invariant subspace of the
generic field module. This is impossible. Hence E, and also \(E_0\), is
stable for every polarization. Write \(Q=E/E_0\), a finite-length sheaf.
Then
\[
 c_1(E)=0,\qquad
 \int_Xc_2(E)=\int_Xc_2(E_0)-\operatorname{length}Q
              =-\operatorname{length}Q.
\]
The Bogomolov inequality for stable Higgs bundles gives
\(\int_Xc_2(E)\ge0\), so Q is zero. Thus \(E_0=E\) is already locally
free and has the asserted Chern classes. Nonabelian Hodge theory produces a
complex local system with this Hitchin cycle.

The analytic inputs on the last two steps are the ordinary vanishing of
Chern classes for flat bundles and the Higgs Bogomolov/nonabelian Hodge
theorems; see [Simpson, *Higgs bundles and local systems*](https://numdam.org/item/PMIHES_1992__75__5_0/).

For a reducible or multiple generic cycle, semistability is not automatic
for the initial central lattice. The
[5 September extension](dq_semistable_reduction_arbitrary_cycles.md)
supplies the missing reduction: Langer's Theorem 5.1 gives a semistable
central Higgs sheaf after connection-stable lattice modifications. Each
modification exchanges the same two Higgs factors, preserving the spectral
cycle. Proper flatness and Simpson's Theorem 2 then give stable locally
free Chern-zero factors; their direct sum is the required polystable
realization. Thus no initial semistability, purity, or generic
irreducibility assumption is needed for the general existence statement.
The resulting bundle need not be the particular
\(\mathcal F^{**}/h\mathcal F^{**}\) displayed above.

## 2. Formal holomorphic data can be algebraized in this statement

It is enough to start with a coherent h-complete
\(\mathcal O_{X^{an}}[[h]]\)-module, flat over \(\mathbf C[[h]]\), together
with a compatible integrable h-connection. For every n its reduction modulo
\(h^{n+1}\) is a coherent sheaf on the analytic proper thickening of X;
GAGA algebraizes that reduction and its structure maps. Grothendieck
existence then algebraizes the compatible system to a coherent sheaf on
\(X_R\). See [Stacks, Section 30.24](https://stacks.math.columbia.edu/tag/087V).

The connection is not an \(\mathcal O\)-linear map, so this last point
should be spelled out: encode a first-order differential operator as an
\(\mathcal O\)-linear map out of the coherent first principal-parts sheaf.
Its specified symbol is h times the identity. These maps algebraize by
formal full faithfulness. The Leibniz and integrability identities are
identities between coherent jet maps and remain true by the same full
faithfulness. Flatness over the DVR also algebraizes: its possible h-torsion
is a coherent sheaf whose completion is zero; properness forces that sheaf
to vanish.

## 3. The exact finite-projection theorem for DQ modules

Use the **untwisted cotangent quantization** \(\widehat W^0_{T^*X}\), whose
reduction modulo h is \(\mathcal O_{T^*X}\), and its localization
\(\widehat W=\widehat W^0[1/h]\). It contains the canonical image of the
h-adic Rees algebra of \(\mathcal D_X\); in local coordinates,
\[
 f(x)\longmapsto f(x),\qquad h\partial_{x_i}\longmapsto\xi_i.
\]
The commutator is \([\xi_i,f]=h\partial_{x_i}f\). This is the untwisted
algebra associated to differential operators acting on functions.

The exact local source is [Petit, *The codimension-three conjecture for
holonomic DQ-modules*, Sections 3.2 and 4](https://orbilu.uni.lu/bitstream/10993/19310/1/codim3v36arxiv.pdf):

* Proposition 3.16 identifies coherent DQ modules finite over the base with
  base-coherent modules over \(\mathcal O_X[[h]]\langle h\partial_i\rangle\).
* Proposition 3.18 gives the corresponding Laurent statement with locally
  finite lattices.
* Proposition 3.20 records the coherence criterion.
* Proposition 4.5 shows that the Laurent pushforward is locally free over
  \(\mathcal O_X[[h]][1/h]\).

These statements globalize for this cotangent algebra. The functor is the
intrinsic pushforward \(\pi_*\), and the operator action is restriction
along the intrinsic Rees-algebra morphism. On overlapping coordinate charts,
\(h\partial_{x_i}\) changes by precisely the vector-field change-of-coordinate
law. Thus the local functors and their adjunction maps agree on overlaps;
one is not choosing unrelated Darboux quantizations.

In particular, suppose \(\mathcal M^0\) is an actual global coherent
\(\widehat W^0\)-module, without h-torsion, with support finite over X.
Then \(\pi_*\mathcal M^0\) is an h-flat coherent
\(\mathcal O_{X^{an}}[[h]]\)-module with an integrable h-connection. Formal
GAGA puts it in the setting of Section 1. The
[arbitrary-cycle extension](dq_semistable_reduction_arbitrary_cycles.md)
then applies, with no condition on generic reducibility or multiplicities.
There is no additional need to establish purity, CM, or semistability for
this particular initial lattice.

## 4. Goodness supplies the global lattice near compact support

[Kashiwara--Schapira, *Deformation quantization modules*, Definition
2.3.16](https://arxiv.org/pdf/1003.3304) defines a good coherent Laurent
module by the existence of coherent lattices on every relatively compact
open subset. If its support Y is compact, choose a relatively compact open
neighborhood U containing all of Y. Goodness supplies a lattice on U.
Because that lattice is a submodule of the given Laurent module, it is
supported on Y. Extending it by zero outside U is coherent: the boundary of
U is disjoint from the support, so there is no boundary extension issue.
It is h-torsion-free because it is a submodule of an h-invertible module.

This argument requires a **global module over the untwisted algebra**.
Goodness is not a trivialization of an algebroid gerbe. In particular, the
canonical symplectic W-algebroid and the untwisted cotangent W-algebra must
not be silently identified. [Côté--Kuo--Nadler--Shende, Section 8.1,
footnote 8](https://arxiv.org/html/2406.16222v2#S8.SS1)
explicitly identifies the canonical algebroid on \(T^*X\) with the
half-form-twisted version. Its Riemann--Hilbert theorem for symplectic
manifolds, Theorem 8.27, is stated with the specified equivariant F-action.
An arbitrary real microsheaf, or an object with noninvariant spectral
support in a conic symplectic manifold, cannot simply be inserted into that
statement. The correct comparison and untwisting are remaining hypotheses.

## 5. A bad classical fiber of a perfectly legitimate lattice

Locally on X let x be one coordinate. In the trivial formal connection
\((\mathcal O_X[[h]],h\,d)\), take the ideal
\[
 I=(x,h).
\]
It is stable under all the operators \(h\partial_i\), h-flat, and becomes
the trivial rank-one module after inverting h. Nevertheless \(I/hI\) has
a nonzero torsion class represented by h, killed by x. A coherent stable
lattice therefore need not have a pure classical fiber. Here
\(I^{**}=\mathcal O_X[[h]]\), so the total-space reflexive repair does
exactly what is needed.

## 6. An explicit obstruction for the nonnormal degree-two germ

For the Lagrangian parametrization
\[
 (u,v)\longmapsto(u,b=v^2,c=uv,d=\tfrac23v^3),
\]
the normalization module has free base pushforward with basis \((1,v)\).
Writing
\[
 V=\begin{pmatrix}0&b\\1&0\end{pmatrix},\qquad
 \theta=\tfrac23 bV\,du+uV\,db,
\]
one has
\[
 d\theta=(\tfrac13V-\tfrac23b\partial_bV)\,du\wedge db,
 \qquad (d\theta)_0=
 \begin{pmatrix}0&0\\1/3&0\end{pmatrix}\,du\wedge db\ne0.
\]
On the other hand \(\theta_0=0\). A first-order integrable h-connection,
after locally trivializing the deformed vector bundle, would have the form
\(\theta+h(d+A)\). Its order-h flatness equation is
\(d\theta+A\wedge\theta+\theta\wedge A=0\), which is impossible at
the origin. Thus this particular normalization module has no integrable
first-order quantization. This does not assert its arithmetic occurrence,
or rule out a different coherent spectral module. It illustrates why the
quantization hypothesis in Section 1 contains real information.

## 7. Source caution concerning a different Petit paper

The preprint [*Quantization of spectral curves and DQ-modules*,
arXiv:1507.04315v2](https://arxiv.org/pdf/1507.04315) is not used above.
Its Proposition 3.8 claims that the cohomology of a bundle total space with
a pulled-back bundle is the base cohomology tensored with the holomorphic
functions on one fiber. That formula ignores the transition functions of
the bundle. For example, on a curve of genus at least two, put
\(E=K_X\), \(L=K_X^2\). Fiberwise degree-two Taylor coefficient and
homogeneous extension split \(\mathcal O_X\) off
\(\pi_*\mathcal O_{T^*X}\otimes K_X^2\). Its first cohomology therefore
contains \(H^1(X,\mathcal O_X)\ne0\), whereas the claimed formula gives
zero. The existence claims relying on this proposition require a separate
repair or a checked corrected source. The finite-projection results in
Section 3 above come from the different codimension-three paper and do not
use this false assertion.
