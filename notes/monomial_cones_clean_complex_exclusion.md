# Clean complex microlocal exclusion for the monomial cones

6 September 2026.

This note extends the quintic weight obstruction to every cone
\[
 Y_n=\{(a,b,c,d)=(u^n,u^{n-1}v,uv^{n-1},v^n)\}\subset\mathbf C^4,
                 \qquad n\geq5.                               \tag{1}
\]
The input is an actual regular holonomic microdifferential object on
the complex contactification, including the vertex. The argument does
not assume that its canonical symbol is Cohen--Macaulay. It therefore
excludes more than the previously tested CM quantizations.

The general conjecture that a clean complex rank-one extension forces
local defect zero remains open in this work. Here the conclusion is
that these particular singularities have no such complex regular
extension at all. No real-to-complex comparison or arithmetic transfer
for even \(n\) is claimed in this note.

## 1. The contact germ and the theorem

Equip \(V=\mathbf C^4\) with
\[
                  \Omega=da\wedge dd-\frac{n}{n-2}db\wedge dc.
                                                               \tag{2}
\]
The parametrization (1) is Lagrangian: the two pulled-back terms in
(2) are both \(n^2u^{n-1}v^{n-1}\,du\wedge dv\).
Its normalization is the scalar quotient
\[
                         N_n=\mathbf C^2/\mu_n.
\]
The normalization map is an isomorphism off the vertex. For instance,
where \(u\ne0\), the coordinates \(u^n\) and \(v/u=b/a\)
are local coordinates on the quotient, and the other chart is similar.

Let \(E_{\rm rad}\) denote the radial vector field on \(V\), and
put \(\lambda_{\rm rad}=\tfrac12\iota_{E_{\rm rad}}\Omega\).
This form vanishes on \(Y_n^{\rm reg}\), since the radial vector
field is tangent to this Lagrangian cone. Thus the complex contact
manifold
\[
             V\times\mathbf C_t,
                         \qquad dt+\lambda_{\rm rad},
\]
has Legendrian subvariety \(\widetilde Y_n=Y_n\times\{0\}\).

**Theorem.** For \(n\geq5\), there is no regular holonomic
microdifferential object on a neighborhood of the whole germ
\(\widetilde Y_n\), with support exactly \(\widetilde Y_n\)
and generic multiplicity one.

Equivalently, the corresponding complex-contact microlocal category
has no clean rank-one extension in one degree, with the canonical
complex Maslov data and the regular holonomic comparison understood.
An object supported on a larger intersecting union, or with larger
generic multiplicity on \(Y_n\), is outside this statement.

## 2. The normalization character modules

For \(0\leq j<n\), write
\[
 M_j=\{f\in\mathbf C[[u,v]]:
                  f(\zeta u,\zeta v)=\zeta^j f(u,v)\},
                                                               \tag{3}
\]
where \(\zeta\) is a primitive \(n\)-th root of unity. We use
the same notation for the associated analytic germ before completion.
These are the rank-one reflexive modules on the normalization.

Here is the usual local description. Pull a rank-one reflexive module
on \(N_n\) to \(\mathbf C^2\) and take its reflexive hull. The
result is a free rank-one module with a \(\mu_n\)-linearization.
Averaging a generator into the character of its nonzero fiber at the
origin produces an eigenvector which is still a generator. Descent
therefore gives one of (3). Conversely every module (3) is rank-one
reflexive; it is also CM because the normalization is a surface.

Every coherent rank-one CM module on \(Y_n\) is the finite
pushforward of one of these modules. Indeed, take its reflexive hull
on the finite normalization. The resulting module and the original
one agree off the vertex and both have depth two. Hartogs extension
identifies them. In particular there is a unique coherent CM
extension of any fixed punctured line that admits one.

More generally, a coherent torsion-free rank-one module \(G\) on
\(Y_n\) embeds in such a module with finite-length quotient:
\[
                          G\subset M_j,
                      \qquad \dim_{\mathbf C}(M_j/G)<\infty.
                                                               \tag{4}
\]
This follows by the same normalization and hull construction; the
injection is an isomorphism off the vertex. The argument below
permits every finite-colength submodule (4).

## 3. The torus and the canonical lattice

Suppose an object as in the theorem exists. Its canonical regular
lattice, completed and passed to the cotangent WKB chart, gives a
coherent \(h\)-torsion-free lattice \(Q\). Its classical symbol
\(G=Q/hQ\) is torsion-free of rank one over the reduced ring of
\(Y_n\). These are the canonical-lattice assertions in
[Neto--Silva, Theorems 2.3 and 2.7](https://msp.org/pjm/2002/207-2/pjm-v207-n2-p11-p.pdf),
with the contact-to-WKB passage and its depth limitation reviewed in
[the regular-lattice audit](regular_holonomic_cm_lattice_audit.md).

Consider the symplectic torus
\[
 (a,b,c,d)\longmapsto
           (t^na,t^{n-2}b,t^{-(n-2)}c,t^{-n}d),
                         \qquad t\in\mathbf C^*.               \tag{5}
\]
Its Hamiltonian is proportional to \(ad-bc\), which vanishes on
\(Y_n\). Microlocal isotopy transport along (5) therefore gives
equivariance on the support. The full orbit circle lifts under the
normalization cover to
\[
                         (u,v)\longmapsto(tu,t^{-1}v).
\]
It is a closed, nullhomotopic loop in \(\mathbf C^2\setminus\{0\}\).
Its local-system return is trivial, and the canonical complex Maslov
return is trivial. Hence the transport is an honest action of this
\(\mathbf C^*\), rather than only of its universal cover.
The canonical regular lattice is preserved.

These categorical arguments are the same as in
[the quintic equivariance proof](quintic_torus_equivariance_and_weight_lattices.md):
they use vanishing of the Hamiltonian on the support, the displayed
nullhomotopy, and invariance of the canonical lattice, not the value
\(n=5\). The contact primitive is already zero on the cone, so no
new contactification period is introduced.

When \(n\) is even, the element \(-1\) acts trivially on the
ambient coordinates and on \(Y_n\). Its action on the module may
be a nontrivial scalar. We retain this ineffective \(\mu_2\)
kernel throughout; we do not descend to the effective torus and
assume that scalar return is trivial.

Use Weyl conventions
\[
 [d,a]=h,\qquad [c,b]=-\frac{n-2}{n}h,
\]
with all other coordinate pairs commuting. Put
\[
             Z=ad,\qquad H=\frac{n(ad-bc)}h.                    \tag{6}
\]
The operator \(H\) preserves \(Q\), because \(ad-bc\)
annihilates its reduced symbol. Direct calculation gives
\[
[H,a]=na,\quad [H,b]=(n-2)b,\quad
 [H,c]=-(n-2)c,\quad [H,d]=-nd,
 \qquad [Z,a]=ha,\quad [Z,b]=[Z,c]=0.                           \tag{7}
\]
The difference between \(H\) and the infinitesimal torus action
commutes with the quantization algebra. On the connected smooth
rank-one locus it is one formal scalar. That equality extends across
the vertex: a nonzero coherent image supported only there would
contradict the characteristic-dimension bound. Preservation of the
lattice excludes negative powers of \(h\) in this scalar. Thus,
after choosing the sign of the scalar and the integer linearization
shift, on the weight-\(k\) space we have
\[
                          H|_{Q_k}=\lambda(h)+k,
                       \qquad\lambda(h)\in\mathbf C[[h]].       \tag{8}
\]
Scalarity is established before completion at the vertex. No assertion
about all endomorphisms of an arbitrary completed module is required.

## 4. The completed weight spaces

Set
\[
                     g=\gcd(n,2),\qquad s=n-2,
                     \qquad R=\mathbf C[[Z,h]].                \tag{9}
\]
Choose the linearization in (4) to be the standard one on \(M_j\),
absorbing its integer shift into (8). The active weights are
\[
                            k\equiv j\pmod g.                  \tag{10}
\]
Indeed a monomial \(u^Av^B\) in (3) has weight \(k=A-B\) and
must satisfy \(A+B\equiv j\pmod n\). For fixed active \(k\),
its successive nonnegative solutions differ by
\((n/g,n/g)\). Consequently the weight space is free of rank \(g\)
over \(\mathbf C[[Z]]\), where classically \(Z=(uv)^n\).

The submodule \(G_k\subset(M_j)_k\) is finite-colength and
torsion-free over that discrete valuation ring, so it too is free
of rank \(g\). Exact torus weight projections, \(h\)-flatness,
and complete Nakayama give
\[
                               Q_k\simeq R^g.                  \tag{11}
\]
For clarity, lift a basis of \(G_k\) to obtain \(R^g\to Q_k\).
Complete Nakayama makes it surjective. The kernel reduces to zero
modulo \(h\), since \(Q_k\) has no \(h\)-torsion; completeness
then makes the kernel zero. Formal torus projections and these
completion conventions are detailed in the quintic lattice note.

Thus odd \(n\) has rank-one spaces at every integer weight. Even
\(n\) has rank-two spaces on the one parity coset (10), exactly
accounting for the ineffective kernel retained above.

## 5. Determinants of the multiplication operators

Choose column bases in (11), and let \(A_k,B_k\) be the matrices
for
\[
                   a:Q_k\longrightarrow Q_{k+n},
              \qquad b:Q_k\longrightarrow Q_{k+s}.
\]
The first map is semilinear for \(Z\mapsto Z-h\), whereas the
second is \(R\)-linear. In fact (7) gives
\[
                   a f(Z,h)=f(Z-h,h)a.                         \tag{12}
\]
Both substitutions \(Z\mapsto Z\pm h\) are automorphisms of
the complete local ring \(R\) and preserve its units.

The relation \(ad=Z\), applied on \(Q_{k+n}\), factors \(Z I_g\)
as \(A_k\) times a shifted matrix for \(d\). Unique
factorization in \(R\) therefore gives
\[
             \det A_k=\text{unit}\cdot Z^{\epsilon_k},
                         \qquad 0\leq\epsilon_k\leq g.         \tag{13}
\]
Define \(\beta_k(h)=(\lambda(h)+k)/n\). Equations (6) and (8)
give \(bc=Z-\beta_kh\) on \(Q_k\), while the commutator in
(7) gives
\[
                    cb=Z-\beta_{k+s}h\quad\text{on }Q_k.
\]
Since \(b,c\) commute with \(R\), their matrices factor
\((Z-\beta_{k+s}h)I_g\). The factor \(Z-\beta_{k+s}h\)
is prime in \(R\), so
\[
       \det B_k=\text{unit}\cdot
                         (Z-\beta_{k+s}h)^{\delta_k},
                         \qquad 0\leq\delta_k\leq g.           \tag{14}
\]

Now \(ab=ba\), with the semilinearity (12) included, reads
\[
         A_{k+s}(Z,h)B_k(Z-h,h)=B_{k+n}(Z,h)A_k(Z,h).            \tag{15}
\]
Because \(\beta_{k+s}+1=\beta_{k+2n-2}\), taking determinants
in (15) and using (13)--(14) gives, up to units,
\[
 Z^{\epsilon_{k+s}}
          (Z-\beta_{k+2n-2}h)^{\delta_k}
   =Z^{\epsilon_k}
          (Z-\beta_{k+2n-2}h)^{\delta_{k+n}}.                  \tag{16}
\]
The two prime factors in (16) are distinct unless
\(\lambda(h)+k+2n-2=0\) identically. At most one integer \(k\)
has that property. Comparing the exponent of \(Z\) therefore gives
\[
                           \epsilon_{k+s}=\epsilon_k           \tag{17}
\]
for every active \(k\), with at most one exception.

## 6. The two tails contradict the recurrence

Only finitely many weights occur in \(M_j/G\), so \(G_k=(M_j)_k\)
for sufficiently large positive or negative \(k\).

For sufficiently positive active \(k\), let
\(0\leq B_0<n/g\) solve \(2B_0\equiv j-k\pmod n\). A basis
of \((M_j)_k\) over \(\mathbf C[[Z]]\) is
\[
 u^{k+B_0}v^{B_0}(uv)^{rn/g},
                             \qquad 0\leq r<g.
\]
The same \(B_0\) works for weight \(k+n\), and multiplication
by \(a=u^n\) carries this basis to that basis. Thus its determinant
is a unit. Reduction of (13) implies \(\epsilon_k=0\).

For sufficiently negative active \(k\), let
\(0\leq A_0<n/g\) solve \(2A_0\equiv j+k\pmod n\). Use the
basis
\[
 u^{A_0}v^{A_0-k}(uv)^{rn/g},
                             \qquad 0\leq r<g.
\]
Now multiplication by \(u^n\) is \(Z\) times the corresponding
basis map into weight \(k+n\). Its determinant is \(Z^g\),
so \(\epsilon_k=g\). We have proved
\[
                 \epsilon_k=0\quad(k\gg0),
             \qquad\epsilon_k=g\quad(k\ll0).                 \tag{18}
\]

The active weight lattice (10), with step \(s\), has \(s/g\)
disjoint doubly infinite chains. For every \(n\geq5\),
\[
                              \frac{n-2}{\gcd(n,2)}\geq2.
\]
At most one chain contains the exceptional edge of (17). On another
chain the recurrence makes \(\epsilon_k\) constant, contradicting
its two different tails in (18). This proves the theorem.

The chain count also explains why the argument does not exclude the
numerically allowed degree-three and degree-four cases: both have
only one active chain, so one exceptional edge can separate the two
tails. The known quartic CM WKB quantization is not being asserted
here to admit a complex microdifferential lift.

## 7. The local defects and the limits of the conclusion

There is a finite degree-\(n\) cotangent polarization
\[
 x=a+d,\qquad y=b+2c,\qquad
 p=\frac{d-a}{2},\qquad q=\frac{n(b-2c)}{4(n-2)}.
\]
It puts (2) in the form \(dx\wedge dp+dy\wedge dq\). The
pushforward of \(M_j\) is a vector bundle of rank \(n\).
The independently computed normalization-resolution defect is
\[
 \boxed{\displaystyle
 d_y(M_j;i)=
       \frac{(j-(n-2)/2)^2}{2n}+\frac{n-4}{24},
                         \qquad 0\leq j<n.}                  \tag{19}
\]
The resolution calculation and its derivative-complex normalization
are in [the monomial defect note](monomial_cone_local_defects.md).
Both summands in (19) are nonnegative for \(n\geq4\), and the
second is strictly positive for \(n\geq5\). Thus every CM
character module in the family considered by the theorem has
strictly positive defect.

The determinant proof does not deduce exclusion from that positivity.
It excludes the actual canonical symbol even when it is a proper
finite-colength submodule of a character module. No CM replacement
of a quantization lattice is made.

For odd degrees the separate
[weight-one comparison](quintic_weight_one_microlocal_comparison.md)
addresses the passage from real microsheaves to the complex-contact
input. Applying the theorem in arithmetic requires that comparison
and an appropriate coefficient-transfer theorem. Neither operation
is part of the determinant argument, and in particular no even-degree
real or arithmetic exclusion is asserted here.

For other isolated integral Lagrangian surfaces the proposed local
defect-vanishing theorem remains unresolved. The present result
eliminates this entire monomial family as possible complex regular
rank-one counterexamples.
