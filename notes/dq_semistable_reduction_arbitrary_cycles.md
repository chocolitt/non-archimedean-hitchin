# Semistable reduction removes the integral spectral-cycle hypothesis

Research memorandum, 5 September 2026. This strengthens the conditional
global bridge in [the earlier DQ memorandum](global_dq_lattice_higgs_bridge.md).
The existence and untwisting of a global quantization remain separate
hypotheses.

## 1. Statement

Let \(X\) be a connected smooth projective complex surface, fix an ample
divisor \(H\), and set
\[
 R=\mathbf C[[h]],\qquad K=\mathbf C((h)),\qquad
 X_R=X\times\operatorname{Spec}R.
\]
An integrable relative \(h\)-connection on a coherent sheaf \(\mathcal F\)
is an operator
\[
 \nabla:\mathcal F\longrightarrow
 \mathcal F\otimes\Omega^1_{X_R/R},\qquad
 \nabla(fs)=f\nabla(s)+h\,df\otimes s,
\]
with zero curvature. Its reduction modulo \(h\) is an integrable Higgs
operator, since the Leibniz rule becomes \(\mathcal O_X\)-linear.

**Proposition.** Suppose that \(\mathcal F\) is coherent and \(R\)-flat,
and has an integrable relative \(h\)-connection. Let \(r\) be its generic
rank. Then there exists a polystable rank-\(r\) Higgs vector bundle
\((E,\theta)\) on \(X\), with
\[
 c_1(E)=c_2(E)=0\quad\text{in rational cohomology},
\]
whose generic spectral cycle equals that of
\((\mathcal F/h\mathcal F,\nabla\bmod h)\). Consequently this spectral cycle,
including all its multiplicities, is realized by a semisimple complex local
system.

Here the **generic spectral cycle** is the finite cycle of the commuting
Higgs operators over \(\mathbf C(X)\), with its scheme-theoretic lengths.
Taking closures gives the components dominating \(X\). Equivalently, the
conclusion preserves the characteristic coefficients in the Hitchin base.
It does not assert preservation of the spectral sheaf or its extension
classes. In particular, nilpotent Jordan structure can change although the
multiplicity of each eigenvalue cannot.

There is no assumption that the cycle is irreducible, reduced, normal, or
generically of multiplicity one. The final Higgs bundle need only be
polystable, rather than stable.

## 2. The precise semistable-reduction input

[Simpson, *The Hodge filtration on nonabelian cohomology*, Theorem
10.1](https://arxiv.org/pdf/alg-geom/9604005) proves semistable reduction over
a DVR with residue field \(\mathbf C\) for coherent, flat, relatively pure
modules over a split almost-polynomial algebra of differential operators,
provided the generic fiber is Gieseker semistable. Immediately before that
theorem he identifies the algebra for \(\lambda\)-connections with the Rees
algebra of \(\mathcal D_X\). His notation “\(p\)-semistable” refers to
Hilbert polynomials, not positive characteristic.

For the proof below the slope version is especially convenient:
[Langer, *Semistable modules over Lie algebroids in positive
characteristic*, Theorem 5.1, pp. 531–533](https://ems.press/content/serial-article-files/26233?nt=1).
It applies to a smooth projective scheme over a DVR with algebraically
closed residue field and a locally free Lie algebroid. An \(R\)-flat module
with torsion-free fibers and semistable generic fiber has a sublattice with
the same generic fiber and semistable special fiber. This theorem has no
positive-characteristic assumption.

For this application take the underlying vector bundle of the Lie
algebroid to be \(T_{X_R/R}\), with anchor \(v\mapsto hv\) and bracket
\([v,w]_h=h[v,w]\). Its representations are exactly integrable
\(h\)-connections. Modulo \(h\) its enveloping algebra is
\(\operatorname{Sym}T_X\), so its special-fiber modules are Higgs sheaves.
This explicitly checks that the reduction theorem treats the correct
operator algebra; ordinary semistable reduction of the underlying sheaf
alone would not suffice.

## 3. Preparing a lattice with torsion-free special fiber

After inverting \(h\), the operator \(h^{-1}\nabla\) is an integrable
connection. A coherent sheaf with connection on a smooth characteristic-zero
variety is locally free. Therefore all total-space torsion of
\(\mathcal F\) would be killed by a power of \(h\), contrary to \(R\)-flatness.
Thus \(\mathcal F\) is torsion-free.

Set \(\mathcal G=\mathcal F^{**}\), taking the double dual on the regular
threefold \(X_R\). The connection extends uniquely to \(\mathcal G\):
off a subset of codimension at least two, \(\mathcal F=\mathcal G\), and
both \(\mathcal G\) and
\(\mathcal G\otimes\Omega^i_{X_R/R}\) have Hartogs extension. The operator,
its Leibniz identity, and its integrability therefore extend. There is no
\(h\)-torsion in \(\mathcal G\).

The sheaf \(G_0=\mathcal G/h\mathcal G\) is torsion-free on \(X\).
Indeed, at points of positive codimension in the central fiber,
reflexivity upstairs gives depth at least two; quotienting by the
nonzerodivisor \(h\) leaves depth at least one. At the generic point of the
central fiber, the total-space local ring is a DVR and \(\mathcal F\) was
already free. Thus this operation preserves the original generic central
Higgs module, not merely its rank.

This preparation is necessary: an arbitrary lattice may have central
torsion. For example, the connection-stable ideal \((x,h)\) in the trivial
formal line bundle has central torsion, although its total-space double
dual is the trivial line bundle.

## 4. Generic semistability and the reduction

The connection \((\mathcal G_K,h^{-1}\nabla)\) is slope semistable as a
connection. A saturated invariant subsheaf also has a connection and is
locally free, with degree zero; the ambient flat bundle has degree zero as
well. This does not require semisimple monodromy. It even gives Gieseker
semistability, since every such subbundle has the reduced Hilbert polynomial
of \(\mathcal O_X\).

For completeness, the Chern-class assertion over \(K\) does not require
a \(\mathbf C\)-linear embedding \(K\hookrightarrow\mathbf C\), which does
not exist. Spread the finitely presented bundle and connection to an
integral scheme of finite type over \(\mathbf C\), shrink so that the
bundle and integrable connection are defined throughout, and specialize at
a complex closed point. Flat complex bundles have zero positive rational
Chern classes, and the Euler characteristics of line-bundle twists are
constant in this proper flat family. The same argument applies to any
invariant subbundle, and after field extension if needed.

Langer's theorem now produces, starting from \(\mathcal G\), finitely many
connection-stable elementary lattice modifications ending in a lattice
\(\mathcal G'\) whose special fiber
\[
 (E_0,\theta_0)=
 (\mathcal G'/h\mathcal G',\nabla\bmod h)
\]
is torsion-free and slope semistable. Its generic fiber is still
\(\mathcal G_K\). No ramified base change is needed for this statement.

## 5. Why these modifications preserve the spectral cycle

This is the additional point needed to apply semistable reduction to the
present question. At one step, write \(E_i=\mathcal G_i/h\mathcal G_i\).
Let \(B_i\subset E_i\) be its saturated destabilizing Higgs subsheaf, put
\(Q_i=E_i/B_i\), and define
\[
 \mathcal G_{i+1}
 =\ker\bigl(\mathcal G_i\longrightarrow E_i\longrightarrow Q_i\bigr).
\]
Since \(Q_i\) is a Higgs quotient, this kernel is stable under the
\(h\)-connection. Its new central fiber fits into the two sequences
\[
 0\longrightarrow B_i\longrightarrow E_i\longrightarrow Q_i
 \longrightarrow0,
 \qquad
 0\longrightarrow Q_i\longrightarrow E_{i+1}\longrightarrow B_i
 \longrightarrow0.
 \tag{1}
\]
The second injection is induced by multiplication by \(h\).
All arrows in (1) commute with the Higgs operators: in particular
\(\nabla(hs)=h\nabla(s)\).

Thus \(E_i\) and \(E_{i+1}\) have the same class in the Grothendieck group
of coherent \(\operatorname{Sym}T_X\)-modules. At the generic point, this
says that the two finite-dimensional modules for the commuting operators
have exactly the same simple factors with the same lengths. Their spectral
cycles agree.

Equivalently, after a scalar extension simultaneously triangularizing the
commuting operators, both sequences give the same multiset of joint
diagonal entries. For every tangent vector \(v\),
\[
 \det(t-\theta_i(v))
 =\det(t-\theta_{B_i}(v))\det(t-\theta_{Q_i}(v))
 =\det(t-\theta_{i+1}(v)).
 \tag{2}
\]
Allowing \(v\) to vary preserves the characteristic tensors in
\(\operatorname{Sym}^j\Omega^1_X\). These coefficients extend across the
finite non-locally-free locus of a torsion-free sheaf on the smooth surface,
so generic equality is equality of the global Hitchin point.

Notice that (2) is a calculation on the **central Higgs fibers**.
There is no ordinary characteristic polynomial of the \(h\ne0\)
connection as an \(\mathcal O\)-linear endomorphism. An argument invoking
such a polynomial would be invalid.

## 6. Chern classes and polystabilization

The generic flat bundle and proper flatness give, for every line bundle
\(A\) on \(X\),
\[
 \chi(X,E_0\otimes A)=r\,\chi(X,A).
 \tag{3}
\]
Surface Riemann--Roch, first for all powers of every \(A\), yields
\(c_1(E_0)\cdot D=0\) for every divisor \(D\). The Hodge index theorem
then gives \(c_1(E_0)=0\) in rational cohomology. Applying (3) with
\(A=\mathcal O_X\) gives \(\int_Xc_2(E_0)=0\). Also the Hilbert polynomial
is \(rP_{\mathcal O_X}\).

[Simpson, *Higgs bundles and local systems*, Theorem 2, p.
39](https://archive.numdam.org/item/PMIHES_1992__75__5_0.pdf) now applies:
a semistable torsion-free Higgs sheaf with the indicated vanishing
characteristic numbers and this Hilbert polynomial is an extension of
stable Higgs vector bundles with vanishing Chern classes. In particular
\(E_0\) is already locally free. Let \((E,\theta)\) be the direct sum of
these stable factors. It is polystable, has zero rational Chern classes,
and has the same spectral cycle by additivity in Higgs exact sequences.
Nonabelian Hodge theory supplies the asserted semisimple complex local
system.

One can also check the surface regularity assertion directly. Write
\(F_i\) for the stable torsion-free factors of a saturated slope
Jordan--Hölder filtration, and \(r_i=\operatorname{rk}F_i\). Each has
\(c_1(F_i)\cdot H=0\). With
\[
 \Delta_i=2r_i c_2(F_i)-(r_i-1)c_1(F_i)^2,
 \qquad
 \operatorname{ch}_2(F_i)
 =\frac{c_1(F_i)^2-\Delta_i}{2r_i},
\]
the Hodge index and Higgs Bogomolov inequalities show that every
\(\int_X\operatorname{ch}_2(F_i)\le0\). Their sum is zero by (3), so all
are zero, \(c_1(F_i)=0\) rationally, and \(c_2(F_i)=0\). The double dual
of each \(F_i\) is stable and locally free; if its quotient by \(F_i\)
had length \(\ell_i\), its second Chern number would be \(-\ell_i\).
Bogomolov forces \(\ell_i=0\). This also verifies the passage to stable
locally free factors without treating semistability as polystability.

## 7. Consequence for a global DQ module

Use the untwisted cotangent quantization
\(\widehat W^0_{T^*X}\) associated to differential operators on functions
and its localization \(\widehat W=\widehat W^0[1/h]\).
Suppose that an actual global good coherent \(\widehat W\)-module has
compact support finite over \(X\), with prescribed generic classical
spectral cycle \(C\).

The lattice and finite-projection arguments in Sections 2–4 of the
[earlier memorandum](global_dq_lattice_higgs_bridge.md) produce an
\(h\)-flat global lattice, a coherent formal pushforward with integrable
\(h\)-connection, and its algebraization on \(X_R\).
The proposition proves that \(C\) is the spectral cycle of a semisimple
complex local system, for arbitrary reducibility and multiplicity.
The old integral multiplicity-one hypothesis can therefore be removed
from this **conditional DQ-to-Higgs implication**.

The finite-projection source remains [Petit, *The codimension-three
conjecture for holonomic DQ-modules*, Propositions 3.16, 3.18, 3.20 and
4.5](https://orbilu.uni.lu/bitstream/10993/19310/1/codim3v36arxiv.pdf).
The previous memorandum's distinctions between the untwisted cotangent
algebra and the half-form algebroid, and between a global good module and
an arbitrary microsheaf, still apply.

## 8. What is and is not established

* Established: an existing global coherent formal \(h\)-connection can
  be used to realize its arbitrary generic central spectral cycle by a
  Chern-zero polystable Higgs bundle. Its initial central fiber need not
  be semistable or torsion-free.
* Preserved: the joint eigenvalues, their algebraic multiplicities, and
  therefore the Hitchin point. A global finite spectral cycle is determined
  by this generic information.
* Not asserted: preservation of a chosen spectral module, nilpotent
  extension structure, character line, or each local correction \(d_y\).
  Lattice modifications and polystabilization can change such data.
* Still required for the arithmetic application: construct an actual
  global good module over the untwisted complex DQ algebra, with the
  required cycle, from the \(p\)-adic data. Neither semistable reduction nor
  this proposition lifts an arbitrary finite-field microsheaf to such a
  module or trivializes its twisting gerbe.
* The parameter \(h\) here is a formal parameter over \(\mathbf C\).
  This argument imposes no condition on an arithmetic residue prime,
  because it begins after a complex formal quantization has been supplied.
  It is not an all-primes construction of that quantization.

## 9. The formal-connection target is equivalent to complex realizability

Fix a rank-\(r\) Hitchin datum \(a\) on \(X\). The following are equivalent:

1. A semisimple complex local system has Hitchin datum \(a\).
2. There is a coherent \(R\)-flat integrable formal \(h\)-connection whose
   generic central spectral cycle has datum \(a\).
3. There is such a formal \(h\)-connection whose underlying module is
   locally free.

The proposition proves \(2\Rightarrow1\), and \(3\Rightarrow2\) is immediate.
For \(1\Rightarrow3\), let \((E,\bar\partial_E,\theta)\) be its polystable
Chern-zero Higgs bundle and choose a harmonic metric \(H\).
On the fixed underlying smooth bundle consider
\[
 \bar\partial_\lambda=\bar\partial_E+\lambda\theta^{\dagger_H},
 \qquad
 \nabla_\lambda=\lambda\partial_H+\theta.
 \tag{4}
\]
The harmonic-bundle identities say that these define a holomorphic family
of holomorphic bundles with integrable \(\lambda\)-connections. Its
central Higgs bundle is exactly \((E,\theta)\). This construction is
explicitly verified in
[Simpson, *The Hodge filtration on nonabelian cohomology*, Section 4,
pp. 19–20 of the preprint](https://arxiv.org/pdf/alg-geom/9604005).
It applies to polystable bundles, including points where the coarse
moduli space is singular: (4) constructs the actual family of bundles,
so no lifting of a coarse-moduli section is being assumed.

Complete this analytic family along \(X\times\{0\}\) and set \(h=\lambda\).
GAGA on its proper infinitesimal thickenings and Grothendieck existence
give an algebraic formal vector bundle; the connection algebraizes by
encoding it as a map from first principal parts. The Leibniz and
integrability identities also algebraize. Equivalently one obtains a
locally free sheaf on \(X_R\): the non-locally-free locus is closed and
proper over \(\operatorname{Spec}R\), and cannot be nonempty while
missing the central fiber. This is the same formal-GAGA argument used in
Section 2 of the earlier memorandum.

The equivalence quantifies over **some** spectral module with datum \(a\).
It does not say that an initially prescribed arithmetic spectral module,
microline, or character lift has a formal deformation. It also does not
say that the analytic twistor section is algebraic over the entire
\(\lambda\)-line; only its formal completion is required.
Nor does it identify arbitrary real microsheaves with formal
\(h\)-connections. For the arithmetic goal, constructing the global
formal object in (2) is now a precise equivalent target.
