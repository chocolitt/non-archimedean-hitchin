# Weak primitives and contactification of singular Lagrangians

5 September 2026.

A reduced analytic Lagrangian germ always has a continuous local
primitive for the restriction of an ambient holomorphic Liouville
form. This suffices for a Legendrian graph homeomorphic to the original
germ. It does not imply an ambient holomorphic or smooth primitive,
or preserve the analytic structure of the germ.

## 1. The precise existence theorem

The primary source is
[D'Agnolo--Kashiwara, *On quantization of complex symplectic manifolds*,
Lemma 2.5.1 and Proposition 2.5.3, pp. 13--14](https://arxiv.org/pdf/1008.5273).
The lemma assumes a closed analytic subset of a complex manifold and
an ambient holomorphic one-form whose exterior derivative vanishes
on its regular locus. It provides a continuous local primitive,
holomorphic on that regular locus. The proposition constructs an
analytic contactification lift which projects homeomorphically onto
the original Lagrangian and biholomorphically over its regular locus.
Normality and isolated singularities are not hypotheses.

Here is the mechanism that handles nonnormality. Pull the one-form
back to a resolution and normalize its holomorphic primitive to zero
on the fiber over the distinguished point. On the fiber product of
the resolution with itself, the difference of the two pullbacks of
this primitive is locally constant. After shrinking, every component
meets the distinguished fiber, where that difference is zero. The
primitive therefore descends continuously. This deals with agreement
of values across branches, as well as local periods.

Their Example 2.5.4 explicitly shows that the analytic structure of
the contact lift can differ from that of its image.

## 2. The real Legendrian graph

Let \((W,d\lambda)\) be holomorphic symplectic, with \(\lambda\)
holomorphic, and let \(Y\subset W\) be a reduced analytic
Lagrangian germ. Choose the primitive above and normalize \(f(y)=0\).
Then
\[
 \Gamma_{\mathbb C}
   =\{(x,-f(x)):x\in Y\}\subset W\times\mathbb C
\]
is analytic. One way to see analyticity is to take the proper image
of the resolution under the map given by its projection and its
holomorphic primitive. Since the primitive descends, projection of
this image to \(Y\) is one-to-one and a homeomorphism.

Taking real parts gives
\[
 \Gamma_{\mathbb R}
   =\{(x,-\operatorname{Re}f(x)):x\in Y\}
   \subset (W\times\mathbb R_t,dt+\operatorname{Re}\lambda).
\]
This graph is subanalytic and homeomorphic to \(Y\). On its dense
smooth part the contact form vanishes, and its real dimension is
\(\dim_{\mathbb C}W\), so it is a subanalytic real Legendrian.

The function \(f\) is continuous and weakly holomorphic: its pullback
to the normalization is holomorphic. It need not be a section of
\(\mathcal O_Y\). In particular, the homeomorphism of graphs is
not a justification for an ambient contact transformation taking
the graph to \(Y\times\{0\}\). Such a transformation obtained
by translation in height requires an ambient primitive.

## 3. An explicit finite plane branch

Put
\[
 a=t^4,\qquad b=t^5+t^7,\qquad
 R=\mathbb C\{t^4,t^5+t^7\}\subset\mathbb C\{t\}.
\]
Then
\[
 R\simeq\mathbb C\{a,b\}/(P),\qquad
 P=b^4-4a^3b^2-a^5(a-1)^2.
\]
Indeed \(b^2-2a^3=t^2a^2(1+a)\), so
\((b^2-2a^3)^2=a^5(1+a)^2\). The four substitutions
\(t\mapsto\zeta t\), \(\zeta^4=1\), give distinct values
of \(b\). Thus its minimal polynomial over the fraction field
of \(\mathbb C\{a\}\) has degree four and is exactly \(P\).
In particular \(R\) is a free rank-four module over
\(\mathbb C\{a\}\).

For \(\lambda=b\,da\), the normalized primitive is
\[
 c(t)=\frac49t^9+\frac4{11}t^{11}.
\]
It is not in \(R\), even formally. Modulo \(t^{12}\), every
element of \(R\) is a linear combination of
\[
 1,\quad a,\quad b,\quad a^2,\quad ab,\quad b^2.
\]
Only \(ab=t^9+t^{11}\) contributes to orders nine and eleven,
and those coefficients are equal. They are unequal for \(c\).
The analytic contact graph therefore has local ring \(R[c]\),
strictly larger than \(R\), while its projection is a homeomorphism.

Taking the product with a smooth parameter \(s\), and setting the
second momentum to zero, gives a Lagrangian surface finite of degree
four over \((a,s)\). The same distinction occurs along its entire
singular curve.

## 4. What this says about coherent spectral modules

Write \(R'=R[c]\). Both \(R\) and \(R'\) are finite
torsion-free, hence free, over the one-variable regular local ring
\(\mathbb C\{a\}\), and both have rank four there. The product
modules
\[
 S=R\otimes_{\mathbb C\{a\}}\mathbb C\{a,s\},
 \qquad
 S'=R'\otimes_{\mathbb C\{a\}}\mathbb C\{a,s\}
\]
are therefore free over \(\mathbb C\{a,s\}\). As rank-one
modules on the surface with ring \(S\), both are Cohen--Macaulay.
They agree over the regular locus, but
\[
                 cS\not\subset S,\qquad cS'\subset S'.
\]

More generally, for a torsion-free rank-one spectral module \(F\)
inside its fraction field, an action of the contact coordinate which
agrees generically with multiplication by \(c\) exists precisely
when \(cF\subset F\); equivalently \(F\) extends to a module
over \(R[c]\). Cohen--Macaulayness alone does not imply this
condition, and does not obstruct it either.

Consequently a quantization argument comparing the symbols \(S\)
and \(S'\) must establish that they come from lattices in the
**same** quantized object, with the hypotheses of the proposed
lattice-uniqueness theorem. The ring calculation by itself establishes
no failure of existence of a regular microdifferential extension.

For the separate real-category and ambient smooth-primitive issues,
see [the real contact comparison note](real_contact_symplectic_same_category_comparison.md).
