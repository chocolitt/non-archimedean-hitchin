# An SL2 test for extending the cubic microline

## Status

This working note records the differential-operator calculation that
led to the cubic nonextension theorem. The formal lattice proof is now
given in `cubic_regular_microlocal_vanishing.md`, and the comparison with
finite constructible complex real microsheaf germs is proved in
`cubic_real_complex_microlocal_comparison.md`. Those proofs avoid the
analytic equivariance and section questions listed in Section 4 below.
The calculation does not by itself give a characteristic-independent
or arithmetic conclusion.

## 1. A useful nonfinite polarization

Write the twisted-cubic cone as

\[
(a,b,c,d)=(u^3,u^2v,uv^2,v^3),\qquad
\Omega=da\wedge dd-3\,db\wedge dc.
\]

Over `a != 0` it is the graph of

\[
\phi(a,b)=-\frac{b^3}{a},\qquad
d=\partial_a\phi=\frac{b^3}{a^2},\qquad
c=-\tfrac13\partial_b\phi=\frac{b^2}{a}.
\]

This polarization is useful for calculations, but the projection to
`(a,b)` is not finite at the vertex. It does not replace the finite
projection used in the first-order Rees obstruction.

Use Weyl operators `d=h partial_a` and `c=-h partial_b/3`. The symmetrized
quadratic moment maps for the principal `sl2` in `sp4` become

\[
E=3bh\partial_a-\frac{h^2}{3}\partial_b^2,\qquad
F=-ah\partial_b-3b^2,\qquad
H=h(3a\partial_a+b\partial_b+2).
\tag{1}
\]

They satisfy

\[
[H,E]=-2hE,\qquad [H,F]=2hF,\qquad [E,F]=hH.
\]

Their classical common zero locus is precisely the cubic cone. In the
usual highest-weight convention the raising operator is `-F/h`, the
lowering operator is `E/h`, and the Cartan operator is `H/h`.

## 2. Three character types in the graph chart

Let

\[
\psi_s=a^s\exp\left(-\frac{b^3}{ah}\right),\qquad
e=E/h,\quad f=F/h,\quad H_0=H/h.
\]

The exponential notation records a rank-one formal connection; it need
not be interpreted as a convergent function of `h`. Direct computation
gives

\[
f\psi_s=0,\qquad H_0\psi_s=(3s+2)\psi_s,
\]

\[
e\psi_s=(3s+2)\frac ba\psi_s,
\]

\[
e^2\psi_s=(3s+2)(3s+1)\frac{b^2}{a^2}\psi_s,
\]

\[
e^3\psi_s=(3s+2)(3s+1)
\left(3s\frac{b^3}{a^3}-\frac{2h}{3a^2}\right)\psi_s.
\tag{2}
\]

Thus `psi_(-2/3)` is killed by all three moment maps. This proves that
the Weyl-algebra quotient by their left ideal is nonzero. It is
generically rank one on this graph chart. It does not, by itself, prove
that a chosen Rees lattice is flat or identify all of its support at
the vertex.

The next character, `s=-1/3`, generates a two-dimensional highest-weight
module: `f psi=0`, `H_0 psi=psi`, and `e^2 psi=0`.

The trivial normalized character is represented on this chart by
`s=0`. Here

\[
f\psi_0=0,\qquad H_0\psi_0=2\psi_0,\qquad
\boxed{e^3\psi_0=-\frac{4h}{3a^2}\psi_0\ne0.}
\tag{3}
\]

Consequently this vector cannot belong to a finite-dimensional
`sl2` representation: a highest-weight-2 vector in such a representation
is killed by the third power of the lowering operator.

For clarity about the half-form normalization, the reflexive
half-canonical type is `M2`. On this graph chart its generator `u^2`
corresponds, up to a nonzero constant, to `sqrt(da wedge db)`. Relative
to it, the types `M0`, `M1`, `M2` have exponents respectively
`-2/3`, `-1/3`, `0` modulo integers. Only the last has trivial normalized
monodromy. This calculation does not identify the half-canonical line
with the uncorrected flat eigenline of a ramified spectral cover.

## 3. Higher highest weights

A coherent extension could have a symbol contained in a finite-colength
submodule of `M2`, so excluding only the vector of lowest degree is not
enough. For an integer `N >= 0`, set `m=3N+2`. The vector `psi_N` is a
highest vector of weight `m` in the graph chart. Write

\[
e^n\psi_N=
\sum_{k=0}^{\lfloor n/3\rfloor}
C_{n,k}\,h^k b^{n-3k}a^{-n+k}\psi_N.
\]

Starting with `C_(0,0)=1`, the exact recurrence is

\[
C_{n+1,k}=(3N+2-n-3k)C_{n,k}
-\frac{(n-3k+3)(n-3k+2)}{3}C_{n,k-1}.
\tag{4}
\]

In fact, for an arbitrary parameter `w` in place of `3N+2`, the closed
formula for this recurrence is

\[
C_{n,k}=\frac{(-1)^k n!}{9^k k!(n-3k)!}
\prod_{\substack{0\le j<n\\j\notin\{2,5,\ldots,3k-1\}}}(w-j).
\tag{5}
\]

Here `0 <= 3k <= n`. To verify (5) by induction, compare the two terms
in (4). Their products differ by the factor `w-3k+1`; after factoring
the common product, the remaining identity is

\[
w-n-3k+\frac{3k}{n-3k+1}(w-3k+1)
=\frac{n+1}{n-3k+1}(w-n).
\]

At the boundary `n+1=3k`, only the second term of (4) occurs and checks
directly. Specialize to `w=3N+2` and `n=w+1`. For `k <= N` the product
in (5) includes the zero factor `w-w`. Only `k=N+1` remains, and its
product is

\[
\prod_{r=0}^{N}(3r+1)(3r+2)
=\frac{(3N+2)!}{3^N N!}.
\]

Consequently, for every `N >= 0`,

\[
e^{3N+3}\psi_N=
(-1)^{N+1}\frac{((3N+2)!)^2}{3^{3N+1}(N!)^2}
h^{N+1}a^{-2N-2}\psi_N.
\tag{6}
\]

The coefficient is nonzero. Thus no `psi_N`, for any integer `N >= 0`,
belongs to a finite-dimensional `sl2` representation. This excludes
every possible finite highest weight compatible with the trivial
normalized character, once an actual finite section has been supplied.
The formula and its induction proof were independently checked.

## 4. The precise remaining microlocal argument

One possible proof of nonextension would establish all of the following.

1. An extension of the generic rank-one object inherits an analytic
   `SL2` equivariant structure from its smooth-locus object. Codimension
   two full faithfulness suggests uniqueness of the required maps, but
   their existence as an analytic group action, with its cocycle, needs
   justification.
2. The resulting action on sections is the strong action by the
   moment maps (1), rather than merely a weak action by algebra
   automorphisms. For a simple object the difference is scalar, so a
   semisimple Lie algebra would remove that difference once both actions
   are established.
3. On an `SU2` invariant neighborhood, a nonzero coherent regular lattice
   has a nonzero `SU2` finite section. This needs a continuous action on
   the relevant completed section space and a valid compact averaging
   argument. Coherence of an arbitrary Laurent object alone is not a
   substitute for specifying that topology and lattice.
4. A highest vector restricts to `c(h) psi_N` in the graph chart, with
   `N` an integer and `3N+2` a nonnegative highest weight. Then (6)
   contradicts finite dimensionality.

There is also a section-lifting issue: the particular chart vector
`psi_0` need not extend even across the other chart of the smooth
punctured cone. Therefore (3) alone is not a contradiction to the
existence of the smooth quantization. It is precisely why an argument
using actual finite sections of a hypothesized singular extension is
needed.

Codimension two uniqueness for an already existing holonomic
microdifferential extension is explained in
[Kashiwara--Vilonen, Section 2, equations (2.6)--(2.8)](https://annals.math.princeton.edu/wp-content/uploads/annals-v180-n2-p04-p.pdf).
Their extension theorem for arbitrary objects requires codimension at
least three; it does not supply the missing surface extension.
Canonical regular lattices exist, and their generic-multiplicity-one
symbols are torsion-free rank one; see
[Neto--Silva, Theorems 2.3 and 2.7](https://msp.org/pjm/2002/207-2/pjm-v207-n2-p11-p.pdf).
Neither statement alone proves the four steps above.

## 5. What this does not say about link acyclicity

For the cubic lens-space link, acyclicity of a rank-one normalized local
system is equivalent, in characteristic different from three, to its
character being nontrivial. Thus a proof excluding the trivial
character would prove the desired acyclicity in this example.

The calculations here concern complex Weyl/WKB data. They do not
construct a functor from a finite-field norm-lattice object to that
category, nor show directly that such an arithmetic object has acyclic
link. Those are distinct additional steps.
