# The real contact model of the symplectic microlocal category

5 September 2026.

The real contactization gives an exact, integral answer to the
same-category question **when the support is null for the chosen
Liouville form**. This follows from the definition used by CKNS,
rather than from its complex contactization theorem. A weak primitive
on an arbitrary singular Lagrangian gives a real Legendrian graph,
but does not in general identify that graph with the height-zero
support in the same exact symplectic category.

## 1. The defining real contact comparison

Let \((W,\lambda)\) be an exact complex symplectic manifold, put
\(\beta=\operatorname{Re}\lambda\), and form the **real**
contactization
\[
        V_{\mathbb R}=(W\times\mathbb R_t,dt+\beta).
                                                               \tag{1}
\]
Use compatible integral Maslov data. For a reduced complex Lagrangian
\(Y\subset W\), assume
\[
                       \lambda|_{Y^{\rm reg}}=0.               \tag{2}
\]
Then \(Y\times\{0\}\subset V_{\mathbb R}\) is a subanalytic
real Legendrian. Its real dimension is \(\dim_{\mathbb C}W\),
half the real symplectic dimension of \(W\).

**Proposition.** There is an equivalence of sheaves of stable
categories, including the support conditions,
\[
 \left.\mu sh_{(W,\beta),Y}\right|_Y
       =\left.\mu sh_{V_{\mathbb R},Y\times\{0\}}\right|_Y.
                                                               \tag{3}
\]
It preserves the full derived mapping complexes, finite constructible
germs, and coefficient extension from \(\mathbf Z\) to any
commutative coefficient ring. In particular, the stalk of the
endomorphism sheaf in the left category is the actual self-Ext
complex in the right real Legendrian germ category.

**Source and explanation.**
[CKNS, Definition 4.25](https://arxiv.org/html/2209.12998v3), defines
\(\mu sh_{W}\) using precisely the embedding
\(W=W\times\{0\}\subset W\times\mathbb R\). Restricting its
support condition to \(Y\) gives (3). The contact category is
locally the ordinary cosphere microsheaf category (Theorem 4.17 and
Proposition 4.20). The construction is natural in the coefficient
category, and integral Maslov data induce the coefficient data after
extension. Thus (3) is not an equivalence obtained by forgetting an
angular equivariance structure, and it cannot create or remove
derived self-Ext classes.

For a compactly generated coefficient category there are large
presentable versions of these definitions. Here, when finiteness is
needed, take the bounded constructible microlocal germs described in
[the lifting lemma](ext_two_vanishing_microlocal_germ_lifting.md).
The real contact identification does not enlarge that class of germs.

## 2. Which Hom complex occurs in the CKNS perverse estimate

Suppose now that the holomorphic Liouville vector field of
\((W,\lambda)\) integrates to a weight-one \(\mathbb C^*\)-action.
Let \(\mathcal F\) be an object of the heart supplied by CKNS
Theorem 1.6 on a \(\mathbb C^*\)-invariant neighborhood, with
complex Lagrangian support \(Y\). Its underlying object is an
object of \(\mu sh_{(W,\beta)}\). Write
\[
 K=\underline{R\operatorname{Hom}}_{\mu sh_{(W,\beta)}}
                              (\mathcal F,\mathcal F).
\]
The conclusion of the theorem is that
\(K[\frac12\dim_{\mathbb C}W]\) is perverse on \(W\).
The proof of Theorem 1.6 in Section 6.3 explicitly passes from the
complex-contactized objects to their realizations on the underlying
real \(W\) before making this conclusion. Thus the resulting
Euclidean internal Hom is the Hom in (3). It is not the cohomology
of sections around an entire angular circle.

The distinction matters. CKNS Section 5.3 compares this category with
the **complex** contactization \(W\times\mathbb C\). Already
for \(W\) a point, the former category is the coefficient category,
whereas the latter is local systems on \(\mathbb C^*\).
Their derived mapping complexes need not agree. Equations (1)--(3)
use only the real contactization and add no such circle.

The hypothesis on the weight-one action and the invariant-neighborhood
heart cannot be omitted. The introduction to CKNS explicitly does
not claim that its microstalk prescription defines a perverse
t-structure for arbitrary Euclidean open sets in an exact complex
symplectic manifold. Nor does the preceding comparison prove such a
statement for a nonconic spectral variety.

**Consequence in complex dimension four.** In the genuine setting
above, assume \(\mathcal F\) is finite constructible and has pure
finite-rank smooth microstalks. If \(Y\) is a surface, the perverse
support inequality gives
\[
                  \dim_{\mathbb C}\operatorname{Supp}
                           \mathcal H^2(K)\leq0.
\]
At every point outside this discrete set, the
[real microlocal lifting theorem](ext_two_vanishing_microlocal_germ_lifting.md)
applies to the *same* mapping complex, by (3). Its local finite-front
position lemma handles the subanalytic Legendrian germ after a local
integral contact quantization. Therefore there is a clean Witt-valued
lift in a neighborhood of each such point, including general points
of every singular curve. No normality, rank-one, or restriction on
the residue prime is needed for this conclusion.

This is an absolute local lift. It need not have a prescribed
Teichmüller smooth character, extend to a whole invariant neighborhood,
or glue globally. The statement does not replace the arithmetic
construction and verification of the CKNS hypotheses.

## 3. When an ambient primitive reduces to this situation

Suppose an ambient holomorphic function \(f\) satisfies
\[
                   df|_{Y^{\rm reg}}=\lambda|_{Y^{\rm reg}}.
\]
Set \(\lambda_0=\lambda-df\). The real Legendrian graph
\[
             \Gamma_f=\{(y,-\operatorname{Re}f(y)):y\in Y\}
\]
in (1) is carried to \(Y\times\{0\}\) by
\[
 (w,t)\longmapsto(w,t+\operatorname{Re}f(w)):
 (W\times\mathbb R,dt+\operatorname{Re}\lambda)
 \longrightarrow
 (W\times\mathbb R,dt+\operatorname{Re}\lambda_0).             \tag{4}
\]
Indeed the pullback of the target contact form is the source contact
form. Contact invariance, with the transported integral Maslov datum,
then identifies \(\mu sh_{\Gamma_f}\) with
\(\mu sh_{(W,\operatorname{Re}\lambda_0),Y}\), including all
derived Hom complexes. A local ambient real smooth primitive gives
the analogous real statement.

This closes the contact comparison for such a graph, but does not
create a weight-one holomorphic \(\mathbb C^*\)-action for
\(\lambda_0\). The perverse input still needs its own hypotheses.

## 4. A weak primitive is weaker than an ambient smooth primitive

[D'Agnolo--Kashiwara, Lemma 2.5.1 and Proposition 2.5.3](https://arxiv.org/pdf/1008.5273)
provide a continuous primitive, holomorphic on the smooth locus,
for the restriction of a holomorphic one-form whose exterior
derivative vanishes there. They construct an analytic contactification
graph homeomorphic to the original analytic set. This applies to
arbitrary analytic Lagrangian germs, including nonnormal ones.
The real part gives a subanalytic real Legendrian graph. Their
Example 2.5.4 records that the graph need not be analytically
isomorphic to the original germ.

Such a primitive need not extend to an ambient smooth function, so
(4) is not automatic. Here is an explicit example occurring along
an entire singular curve. In coordinates \((a,s;b,q)\), put
\[
 \lambda=b\,da+q\,ds,
 \qquad
 Y=\{a=t^4,\ b=t^5+t^7,\ q=0\},
\]
where \(s\) is free. This is a reduced Lagrangian surface finite
of degree four over \((a,s)\). On its normalization the primitive is
\[
             c(t)=\frac49t^9+\frac4{11}t^{11}.                 \tag{5}
\]
The branch is unibranch, so \(c\) defines a continuous function on
\(Y\), holomorphic on its regular locus.

There is no ambient holomorphic primitive: modulo order twelve,
the only monomial in \(a,b\) that can contribute to the pure
orders nine and eleven is
\(ab=t^9+t^{11}\), with equal coefficients. Formula (5) has
unequal coefficients. Terms \(a^2\) and \(b^2\) have leading
orders eight and ten; all monomials of total degree at least three
have order at least twelve.

In fact there is **no ambient \(C^3\) real primitive** for
\(\operatorname{Re}\lambda\). Fix \(s\) and restrict to \(q=0\).
If a real \(C^3\) function restricted to \(Y\) were
\(\operatorname{Re}c\), its Taylor expansion in
\(a,b,\bar a,\bar b\) would pull back with remainder
\(o(|t|^{12})\), since \(|(a,b)|=O(|t|^4)\).
The only pure holomorphic terms of orders nine and eleven again
come from \(ab\); mixed monomials contain a positive power of
\(\bar t\) and cannot change those two coefficients. Their
coefficients would have to be equal, whereas
\(\operatorname{Re}c\) has coefficients \(2/9\) and \(2/11\).
Adding a constant does not affect this contradiction. A primitive
of the restricted one-form differs from \(\operatorname{Re}c\)
by a constant on the connected regular locus, so the argument applies
to any proposed ambient real primitive.

This is a geometric example, not a claimed spectral variety of an
arithmetic local system. Its weak contact graph exists, and is
homeomorphic to \(Y\). What fails is the ambient primitive needed
for the elementary flattening (4). No theorem identifying its
microlocal category with a height-zero category has been inferred
from that homeomorphism.

## 5. The remaining general issue

The same-category gap is closed in the actual CKNS exact conic setting:
the real Legendrian model is part of the definition, and its full
Hom is the one in the perverse estimate. It is also closed for the
real contact comparison of any graph admitting an ambient primitive,
after changing the Liouville form as in (4).

For an arbitrary nonconic singular spectral surface, a weak primitive
and its real Legendrian graph exist, but the preceding sources do not
by themselves supply the needed shifted-perverse Hom estimate for an
arbitrary arithmetic object on that graph. A complex contactized
category or a homeomorphism of supports cannot silently replace its
actual real microlocal category. This is the remaining input needed
to apply the generic-singular-curve lifting conclusion in that
generality.
