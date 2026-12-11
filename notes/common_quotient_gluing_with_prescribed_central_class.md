# Common-quotient spectral gluing and prescribed central classes

5 September 2026.

The two-factor gluing construction admits arbitrary finite common
spectral quotients, not just the quotient obtained by setting the
spectral coordinate to zero. This proves a prescribed-central-class
version for the two-block case of a genus-zero composed pencil.
An elementary coefficient-degree check then shows that every even-degree,
even-block-count pencil in the actual reduction has exactly two blocks.

## 1. Gluing through any common finite quotient

Let \(\mathcal C\) be a smooth proper effective complex orbicurve with
\(K=K_{\mathcal C}\) and \(\delta=\deg K>0\). Fix even \(d\ge2\), a
nonzero \(q\in H^0(\mathcal C,K^d)\), and distinct nonzero constants
\(\alpha,\beta\). Assume that
\[
 P_c(\lambda)=\lambda^d-cq,\qquad c=\alpha,\beta,
 \tag{1}
\]
are irreducible over the function field. Their spectral algebras have
underlying Higgs bundles
\[
 H_c=\bigoplus_{j=0}^{d-1}K^{-j},
 \tag{2}
\]
with Higgs field multiplication by \(\lambda\).

The common quotient algebra obtained by imposing \(q=0\) is
\[
 \mathcal A_0=H_c/qH_c
       =\bigoplus_{j=0}^{d-1}(K^{-j})|_{D},
       \qquad D=\operatorname{div}(q),
 \tag{3}
\]
where multiplication by \(\lambda\) is nilpotent of exponent \(d\).
Here \(qH_c\) means the image of multiplication
\(H_c\otimes K^{-d}\to H_c\). Formula (3) is independent of \(c\).
Let \(Q\) be any quotient of this finite spectral algebra as a Higgs
module, and let \(\epsilon_c:H_c\twoheadrightarrow Q\) be the resulting
maps. Define
\[
 0\longrightarrow E_Q\longrightarrow H_\alpha\oplus H_\beta
     \xrightarrow{\epsilon_\alpha-\epsilon_\beta}Q
     \longrightarrow0.
 \tag{4}
\]
This is a Higgs-invariant kernel. On a uniformizing disk it is a
torsion-free submodule of a free module over a discrete valuation
ring, hence free. Thus \(E_Q\) is an orbifold vector bundle. Its
characteristic polynomial is \(P_\alpha P_\beta\).

Write \(s=\deg Q\). The only proper nonzero invariant generic
subspaces are the two degree-\(d\) field factors. Their saturated
subbundles are
\[
 E_{Q,c}=\ker(H_c\to Q),\qquad E_Q/E_{Q,c}\simeq H_{c'},
 \tag{5}
\]
because each \(\epsilon_c\) is surjective. Consequently
\[
 \begin{split}
 \deg E_Q&=-d(d-1)\delta-s,\\
 \deg E_{Q,c}&=-\frac{d(d-1)}2\delta-s,\\
 \mu(E_{Q,c})-\mu(E_Q)&=-\frac{s}{2d}.
 \end{split}
 \tag{6}
\]
If \(Q\ne0\), then \(s>0\), so \(E_Q\) is stable. For \(Q=0\), it
is the polystable direct sum of two stable bundles of equal slope.
The resulting projective Higgs bundle is therefore polystable in
either case. Its degree need not be zero as a vector bundle.
Projective orbifold nonabelian Hodge theory gives a reductive flat
\(\mathrm{PGL}_{2d}\)-bundle with the same characteristic data.
This uses the projective correspondence, not a claim that the
displayed vector bundle itself has a flat connection.

If \(D=\sum_i\ell_i\mathcal D_i\), where \(\mathcal D_i\) is a
stacky point divisor of order \(m_i\), and \(Q\) has length \(n_i\)
on its uniformizing disk, then
\[
 \det E_Q=K^{-d(d-1)}\otimes
                \mathcal O\left(-\sum_i n_i\mathcal D_i\right).
 \tag{7}
\]
In particular, its obstruction to an \(\mathrm{SL}_{2d}\)-lift is
\[
 w(E_Q)=-d(d-1)c_1(K)-\sum_i n_i[\mathcal D_i]
                    \quad\bmod 2d.
 \tag{8}
\]
The determinant of a torsion sheaf on an orbicurve is computed with
its uniformizing lengths, as in (7). A character twist of an individual
torsion summand does not change this formula: the determinant of
\(L|_{a\mathcal D_i}\) is \(L\otimes L(-a\mathcal D_i)^{-1}
=\mathcal O(a\mathcal D_i)\).

## 2. All intermediate quotient lengths occur

At a zero of \(q\) of uniformizing order \(\ell\), choose a coordinate
\(z\) and a frame for \(K\). Up to a unit, the common algebra is
\[
 \mathbf C\{z\}[\lambda]/(z^\ell,\lambda^d).
 \tag{9}
\]
For any integers
\[
 \ell\ge h_0\ge h_1\ge\cdots\ge h_{d-1}\ge0,
 \tag{10}
\]
take the quotient with \(j\)-th column
\((\mathbf C\{z\}/z^{h_j})\lambda^j\). The inequalities ensure
that multiplication by \(\lambda\) is well-defined. All these ideals
are invariant under the cyclic orbifold action, because \(z\) and
\(\lambda\) are character coordinates. Thus they define honest
orbifold quotients, including at a nonreduced zero.

Every total length
\[
                    0\le n\le d\ell
 \tag{11}
\]
occurs. Indeed, write \(n=a\ell+b\), \(0\le b<\ell\), and take
\(a\) columns of length \(\ell\), then a column of length \(b\),
then zero columns. For \(n=d\ell\), take all columns of length
\(\ell\). The choices at distinct zeros are independent and glue to
a finite global quotient supported on \(D\).

This proves the following concrete sufficient criterion without a
claim that local residue matching is enough:

> A prescribed class \(c\in\operatorname{Pic}(\mathcal C)/(2d)\)
> is realized by (4) whenever it has the form (8) with independently
> chosen integers \(0\le n_i\le d\ell_i\).

The following section proves that the entire global class can indeed
be matched in the two-block composed-pencil case.

## 3. The genus-zero two-block central-class theorem

Assume that the coarse curve is \(\mathbf P^1\), with cone orders
\(m_1,\ldots,m_N\), and that the degree-\(d\) orbifold coefficient
space is one-dimensional with coarse line-bundle degree zero. Its
nonzero generator \(q\) then has divisor
\[
 D=\sum_i\ell_i\mathcal D_i,
 \qquad \ell_i=m_i\left\lceil\frac d{m_i}\right\rceil-d,
 \qquad 0\le\ell_i<m_i.
 \tag{12}
\]
There are no unmarked zeros. This is the primitive differential in a
two-block composed pencil \(r=2d\) from
[the genus-zero reduction](genus_zero_near_balanced_spectral_realization.md).
Assume as above that the binomials (1) are integral.

**Theorem.** Every class
\(c\in H^2(\mathcal C,\boldsymbol\mu_{2d})
\simeq\operatorname{Pic}(\mathcal C)/(2d)\) whose restriction is zero
at each cone with \(m_i\mid d\) is the central lifting class of a
polystable projective Higgs bundle with polynomial
\(P_\alpha P_\beta\). The construction is (4); it is stable unless
the selected quotient is zero.

Here the identification and the class convention are those of
[the orbifold class-matching lemma](balancing_orbifold_inertia_preserving_central_lift.md):
the projectivization of a rank-\(r\) vector bundle has class
\(c_1(\det V)\bmod r\). Only this central class is prescribed, not
the entire local inertia conjugacy class or the full topological type
of an orbifold principal bundle.

### Proof: local residues

Put \(r=2d\), \(g_i=\gcd(m_i,r)\), and
\(b=-d(d-1)c_1(K)\). We need to choose \(n_i\) in (11) such that
\(b-\sum_i n_i\mathcal D_i=c\) modulo \(r\).

If \(\ell_i=0\), then \(m_i\mid d\), and both \(b\) and the target
have zero local residue; set \(n_i=0\). If \(\ell_i>0\), put
\(h_i=\gcd(m_i,d)\). The integer \(\ell_i\) is a positive multiple
of \(h_i\), and \(g_i\) is either \(h_i\) or \(2h_i\). Therefore
\[
 d\ell_i\ge d h_i\ge g_i.
 \tag{13}
\]
The interval in (11) realizes every residue modulo \(g_i\). Choose
the residues of \(n_i\) to match the restriction of \(b-c\) at each
cone. We next vary the representatives to match the remaining
coarse class.

### Proof: the remaining coarse class

Let \(F\) be the coarse point class. The presentation
\[
 \operatorname{Pic}(\mathcal C)=
 \langle F,\mathcal D_1,\ldots,\mathcal D_N\mid
                   m_i\mathcal D_i=F\rangle
 \tag{14}
\]
gives a surjection
\[
 \operatorname{Pic}(\mathcal C)/r\longrightarrow
                       \bigoplus_i\mathbf Z/g_i.
 \tag{15}
\]
Its kernel is generated by \(F\). If
\(M=\operatorname{lcm}_i(g_i)\), the order of \(F\) in this kernel
is exactly
\[
                         R=r/M.
 \tag{16}
\]
Indeed, a relation killing a multiple of \(F\) must use coefficients
\(a_i\) with \(m_i a_i=0\pmod r\), hence with \(a_i\) divisible by
\(r/g_i\). The attainable multiples of \(F\) are generated by
\(\gcd_i(r/g_i)=r/M\), proving (16).

Changing \(n_i\) by \(g_i\) changes the remaining coarse class by a
generator of this cyclic group: \(g_i\mathcal D_i\) belongs to the
kernel, and
\[
             (m_i/g_i)(g_i\mathcal D_i)=F.
 \tag{17}
\]
The integer \(m_i/g_i\) is prime to \(r/g_i\), and therefore prime
to \(R\). Thus (17) identifies this change with a unit multiple of
\(F\).

For a positive zero, fix a residue \(a_i\in\{0,\ldots,g_i-1\}\).
The permissible integers \(n_i=a_i+g_i t_i\) form an interval in
\(t_i\) with at least \(\lfloor d\ell_i/g_i\rfloor\) elements.
By (13) this is at least \(d/2\).

If \(M\ge4\), it is at least \(R=2d/M\), so varying one such
\(t_i\) already reaches every coarse class. If \(M=2\) or \(3\),
each \(g_i\) divides \(d\), hence \(g_i=h_i\); the number of choices
is at least \(d\), again at least \(R\).

It remains to treat \(M=1\). Then all \(g_i=1\) and \(R=2d\).
A zero with \(\ell_i\ge2\) provides all coarse classes by itself.
Otherwise every \(\ell_i\) equals one: it cannot be zero, since
\(m_i\mid d\) would imply \(g_i=m_i>1\). There are at least three
cone points because the genus-zero orbicurve is hyperbolic. Choose
two of them. Each permits \(d+1\) consecutive multiples of a unit
in \(\mathbf Z/(2d)\), hence a subset of size \(d+1\). Any two
subsets of a group of order \(2d\), each of size \(d+1\), have sum
equal to the whole group: for every \(x\), one intersects the
translate by \(x\) of the negative of the other. These two choices
therefore match the coarse class. This proves the theorem.

## 4. Arithmetic relevance

In the actual two-block adjusted pencil, the reference class satisfies
the hypothesis of Section 3. At a cone with \(m_i\mid d\), (12) gives
\(\ell_i=0\). Such a cone cannot be in the determinant-mismatch set
\(T\): membership would force every section of the one-dimensional
determinant space \(\mathbf C q^2\) to vanish at the center of its
uniformizing disk. The
reference determinant exponent must therefore equal the balanced
rank-\(2d\) exponent. Since \(2d/m_i\) is even, that exponent is
zero modulo \(m_i\). This reasoning concerns the whole adjusted
coefficient space and also covers an actual point whose determinant
coefficient is zero.

Consequently the generic two-block datum can be realized while
retaining the reference orbifold \(\boldsymbol\mu_{2d}\)-lifting
class. After pullback to a projective variety, equality of this class
retains whichever finite central lift was supplied by the original
bundle, by the finite-covering connection-lifting argument in
[the type-A1 note, Section 3](a1_monodromy_arbitrary_spectral_realization.md).
This last statement is about the specified central quotient; it does
not replace a proof that arbitrary higher topological data are equal.

For an abstract collection of more than two factors, projective pair
realizations cannot simply be added: their vector representatives
would need compatible scalar slopes, and their central classes would
need to assemble under the desired covering homomorphism. The next
section avoids that issue for the actual genus-zero reduction by
proving that its even/even case always has two factors.

## 5. An even/even composed pencil has exactly two blocks

Use the precise composed-pencil hypotheses of
[the genus-zero reduction, Section 4](genus_zero_near_balanced_spectral_realization.md).
Thus \(r=e d\), every nonzero coefficient space below degree \(r\)
has dimension one, all its nonzero degrees are multiples of \(d\),
and \(q_d\) is a nonzero holomorphic orbifold differential. The
coefficient spaces below degree \(r\) are the full spaces
\(H^0(\mathcal C,K^k)\), since the sole additional determinant
constraint is in degree \(r\). Suppose that both \(e\) and \(d\)
are even.

**Lemma.** Then \(e=2\).

**Proof.** Suppose \(e\ge4\), so \(r\ge4d\). For \(N\) cone points
the coarse line bundle for the degree-\(k\) coefficient has degree
\[
 D_k=(N-2)k-\sum_{i=1}^N\left\lceil\frac{k}{m_i}\right\rceil.
 \tag{18}
\]
For \(k<r\), a value \(D_k\ge1\) contradicts one-dimensionality,
and a nonzero space in a degree not divisible by \(d\) contradicts
the composed-pencil form. Hyperbolicity implies \(N\ge3\).

If \(N\ge5\), then \(D_2=N-4\ge1\), already a contradiction.

If \(N=4\), then \(D_2=0\), so the primitive even degree is \(d=2\).
If any cone has order at least four, then \(D_4\ge1\), contrary to
the pencil hypothesis since \(4<r\). Otherwise every order is two
or three. Let \(s\) be the number of order-three cones. Hyperbolicity
gives \(s\ge1\), while
\(D_3=s-2\). Thus \(s\ge2\) gives a forbidden degree-three
coefficient. The only case left is \((2,2,2,3)\), for which
\(D_6=1\), again a contradiction since \(6<8\le r\).

Suppose \(N=3\), with orders \(a\le b\le c\). If \(a\ge3\), then
\(D_3=0\). The primitive degree would divide three, so could not be
even. Therefore \(a=2\). Hyperbolicity excludes \(b=2\).

If \(b\ge4\), then \(D_4=0\) and \(D_2=D_3=-1\); hence \(d=4\).
For \(b\ge5\), one has \(D_5=0\). For \(b=4,c\ge6\), one has
\(D_6=0\). The remaining hyperbolic case \((2,4,5)\) has
\(D_{10}=0\). Each gives an available degree not divisible by four,
strictly below \(16\le r\).

Finally, if \(b=3\), hyperbolicity gives \(c\ge7\). Here
\(D_2=D_3=D_4=D_5=-1\) and \(D_6=0\), so \(d=6\). For \(c\ge8\)
one has \(D_8=0\); for \(c=7\) one has \(D_{14}=0\). Both degrees
are not divisible by six and are strictly below \(24\le r\).
This exhausts the signatures and proves the lemma.

Consequently the prescribed-class theorem of Section 3 covers the
entire even/even composed-pencil branch of the actual genus-zero
reduction. This conclusion does not require matching scalar slopes
between several independently constructed projective pairs.

The statement here retains the reference central class for generic
distinct nonzero factors. Any passage to degenerate parameters while
retaining a central lift must use the fixed-class closed-image or
lifted-group argument, rather than discard the class when taking a
limit. The underlying bundle in (4) and its determinant class are
independent of \(\alpha,\beta\) for the fixed choice of quotient, so
the generic construction itself has a fixed topological class.

This does not claim prescribed-class realization for every other
branch of the unrestricted orbicurve argument; some of those branches
use odd-rank or direct-sum constructions that deliberately change the
reference central class.

## 6. Primary inputs

The primary nonabelian Hodge and local-inertia inputs are the ones
already checked in
[the weighted-companion note](weighted_companion_parabolic_realization.md),
including [Biquard--García-Prada--Mundet, Theorem 7.8](https://arxiv.org/pdf/1510.04207).
The quotient-length and finite-group computations above are elementary
and independent of a generic spectral normalization theorem.
