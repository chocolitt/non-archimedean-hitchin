# Composition and refinement of finite block factorizations

This note proves the multi-input algebraic extension of the finite block
Stokes factorization note. The inputs are actual matrices in an acyclic
root algebra; no globally chosen total matrix is required.
It also states exactly what compatibility prescribed boundary data need.

## 1. Strict composition: a matched pair of groups

Let \(G=1+N\), with the transitive acyclic root pattern considered in the
previous note. Fix a fine order \(\sigma\), and put
\[
 A=G_-^\sigma,\qquad B=G_+^\sigma.
\]
The previous factorization theorem gives a polynomial bijection
\[
 F_\sigma:G\longrightarrow A\times B,\qquad
 U\longmapsto(L_U,P_U).
\]
For \(b\in B\), \(a\in A\), define
\[
 ba=(b\triangleright a)(b\triangleleft a),
 \quad b\triangleright a\in A,\quad b\triangleleft a\in B.
 \tag{1}
\]

**Composition law.** If \(F_\sigma(U)=(L_U,P_U)\) and
\(F_\sigma(V)=(L_V,P_V)\), then
\[
 F_\sigma(UV)=
 \bigl(L_U(P_U\triangleright L_V),
       (P_U\triangleleft L_V)P_V\bigr).
 \tag{2}
\]
Thus \(A\times B\) becomes a group, usually called the matched-pair or
bicrossed product, with multiplication
\[
 (a,b)\star(a',b')
   =\bigl(a(b\triangleright a'),(b\triangleleft a')b'\bigr).
 \tag{3}
\]
It is strictly associative. This follows by multiplying the matrices:
the two products of three pairs both have product \(UVW\), and uniqueness
of factorization identifies the pairs.

More explicitly, uniqueness gives the identities
\[
 \begin{aligned}
 (bb')\triangleright a&=b\triangleright(b'\triangleright a),\\
 b\triangleleft(aa')&=(b\triangleleft a)\triangleleft a',\\
 b\triangleright(aa')
   &=(b\triangleright a)((b\triangleleft a)\triangleright a'),\\
 (bb')\triangleleft a
   &=(b\triangleleft(b'\triangleright a))(b'\triangleleft a).
 \end{aligned}
 \tag{4}
\]
These are the compatibility identities for refactoring several inputs.
An arbitrary ordered list of incoming maps can therefore be processed
successively by (2), with the same output for every parenthesization.

**An actual group action.** For \(g\in G\), \(a\in A\), write
\[
 ga=(g\cdot a)c(g,a),\qquad g\cdot a\in A,\quad c(g,a)\in B.
\]
Then
\[
 (gh)\cdot a=g\cdot(h\cdot a),\qquad
 c(gh,a)=c(g,h\cdot a)c(h,a).
 \tag{5}
\]
This is a strict action groupoid together with a \(B\)-valued transport
cocycle. It gives successive state updates from incoming maps.
The residual \(c(g,a)\) must be retained: the negative state alone does
not retain the full transport.

## 2. Why componentwise multiplication is wrong

In rank three choose \(\sigma=231\). Then
\[
 A=\langle x_{12},x_{13}\rangle,\qquad B=\langle x_{23}\rangle.
\]
For \(U=x_{23}(b)\) and \(V=x_{12}(a)\),
\[
 F_\sigma(U)=(1,x_{23}(b)),\qquad
 F_\sigma(V)=(x_{12}(a),1),
\]
but
\[
 F_\sigma(UV)
   =\bigl(x_{12}(a)x_{13}(-ab),x_{23}(b)\bigr).
 \tag{6}
\]
The extra root \(x_{13}(-ab)\) is essential. In particular, \(U\) and
the identity have the same negative factor, while their products with
\(V\) have different negative factors. A composition procedure carrying
only the negative chamber gauges cannot work.

Formula (2) was checked for all \(64^2\) pairs of upper unipotent
\(4\times4\) matrices over \(\mathbf F_2\) and all 24 fine orders:
98,304 cases. The proof works over every commutative coefficient ring.

## 3. More than two output factors and strict refinements

There is a useful stronger normal-form theorem. Suppose the allowed
root set is an ordered disjoint union
\[
 \mathcal R=\mathcal R_1\sqcup\cdots\sqcup\mathcal R_m,
\]
where each \(\mathcal R_\nu\) is transitive and hence defines a
subalgebra \(N_\nu\). Put \(G_\nu=1+N_\nu\).
Then multiplication is a polynomial bijection
\[
 G_1\times\cdots\times G_m\xrightarrow{\sim}G.
 \tag{7}
\]

To prove this, work by increasing index gap \(j-i\) in the original
acyclic numbering. The \((i,j)\) entry of a product of the \(m\)
factors equals the sum of their \((i,j)\) entries plus terms involving
only smaller gaps. Exactly one factor permits that root. Its entry
is therefore uniquely determined by the target matrix and the entries
already computed. Transitivity excludes unwanted disallowed roots.

If one subset \(\mathcal R_\nu\) is further partitioned into ordered
transitive subsets, factor the corresponding \(G_\nu\)-factor using
that partition. Inserting these factors consecutively is exactly the
factorization for the refined ordered partition. Nested refinements
commute strictly, by uniqueness.

For example, any prescribed ordering of the individual roots gives
a polynomial bijection from the product of their elementary root
groups to \(G\). No convex-order hypothesis is needed for this
unitriangular matrix statement.

Every such normal form inherits the multiplication of \(G\), as in
(3). Refinement is a group isomorphism between these normal-form
models, with those inherited multiplications.

## 4. Fine-order changes and Picard–Lefschetz comparisons

Let \(H_\sigma\) denote \(A_\sigma\times B_\sigma\) with multiplication
(3). Changing the fine order defines a group isomorphism
\[
 R_{\tau\sigma}=F_\tau F_\sigma^{-1}:H_\sigma\longrightarrow H_\tau.
 \tag{8}
\]
These satisfy \(R_{\rho\tau}R_{\tau\sigma}=R_{\rho\sigma}\).
They preserve the full multi-input multiplication, not componentwise
multiplication of the two factors.

Now let \(S\) be a block-diagonal Picard–Lefschetz change of basis.
For the full interblock Hom algebra, \(S^{-1}NS=N\).
Even if it does not preserve \(N_+^\sigma\) and \(N_-^\sigma\)
separately, define
\[
 \Phi_{S,\sigma\to\tau}
     =F_\tau\circ\operatorname{Ad}_{S^{-1}}\circ F_\sigma^{-1}.
 \tag{9}
\]
This is a group isomorphism. For successive basis changes \(S_1,S_2\),
\[
 \Phi_{S_2,\tau\to\rho}\Phi_{S_1,\sigma\to\tau}
     =\Phi_{S_1S_2,\sigma\to\rho}.
 \tag{10}
\]
Thus coherent geometric basis comparisons induce a strict functor
on the full factorization data. If \(S\) also preserves the selected
root subalgebras, (9) reduces to componentwise conjugation, recovering
the simpler local statement in the previous note.

At a simultaneous external-wall and internal-basis change, (9) says
to conjugate the full matrix and refactor. Simple conjugation of the
negative factor alone is not the general rule.

## 5. Refining an intermediate Milnor block

Suppose an actual decomposition \(V_b=\bigoplus_\beta V_{b,\beta}\)
has been supplied, with inclusions \(\iota_\beta\) and projections
\(\pi_\beta\). For composable block maps
\[
 P:V_b\to V_a,\qquad Q:V_c\to V_b,
\]
the refinement law is
\[
 PQ=\sum_\beta(P\iota_\beta)(\pi_\beta Q).
 \tag{11}
\]
This is exactly the correction in the elementary block relation
\[
 (1+P)(1+Q)=(1+Q)(1+PQ)(1+P)
 \tag{12}
\]
when \(a,b,c\) are distinct blocks in the acyclic order.
Further refinements merely subdivide the sum in (11). Associativity
of matrix composition and of finite sums proves strict compatibility.
Changing the intermediate basis sends \(P\) to \(PS\) and \(Q\)
to \(S^{-1}Q\), so the total correction is unchanged.

For a concrete multiplicity-two example over \(\mathbf F_2\), take
\(P=(1,1)\) and \(Q=(1,1)^{\mathsf T}\).
Then \(PQ=0\), although the two refined contributions are each \(1\).
A refinement rule must sum both paths; choosing one loses the
characteristic-two cancellation.

If refinement merely subdivides existing Hom blocks and preserves their
sign selection, the factorization is unchanged: it is the same matrix
algorithm with finer labels. If one also allows new internal roots
inside an old block, one has enlarged the group. Old elements still
factor as before, because their factors already lie in the old
sign-selected subgroups and factorization in the larger group is unique.

New internal factors must be retained. They can be regarded as
automorphisms of the old block: writing a refined upper-block matrix
as \(CD\), with \(C\) external unipotent and \(D\) block diagonal,
gives the strict semidirect-product law
\[
 (C,D)(C',D')=(C(DC'D^{-1}),DD').
 \tag{13}
\]
Simply deleting the internal entries is not a composition law.

## 6. Boundary data: a positive completion statement and its exact limit

Suppose finitely many incoming boundary faces carry matrices, in a
specified cyclic order. Let their ordered product be \(W\).
No pre-existing total matrix has to be supplied: compute \(W\) from
the inputs, using (2) if working in factorization coordinates.

If a consecutive remaining boundary arc has free outgoing faces whose
allowed groups \(G_1,\ldots,G_m\) form a factorization (7), there is
a unique completion making the boundary product the identity:
assign to those faces the factors of \(W^{-1}\).
Regrouping the incoming word or refining an output factor gives the
same completion. This is a strict local multi-input response.

If all boundary faces have already been prescribed, extension over a
disc is possible exactly when their cyclic product is the identity.
For a simply connected cell complex, compatible edge transports can
be integrated along a spanning tree; the identity-product relations
on the two-cells make the resulting transport independent of paths.
This constructs the total transports rather than assuming them.

The first noncommutative obstruction appears in rank three. Prescribe
two routes around a square to have products
\[
 x_{12}(1)x_{23}(1)\quad\text{and}\quad
 x_{23}(1)x_{12}(1).
\]
They differ by \(x_{13}(1)\ne1\). Hence these fully prescribed data
cannot extend across the square. A free outgoing \(13\)-root factor
repairs the discrepancy, exactly by (12). Without a free face or an
allowed correction, refactorization does not repair it: vertex gauges
only conjugate boundary holonomy. Nonidentity boundary holonomy can
already occur in rank two; rank three is the smallest example forced
by the order of two incoming root operations.

Finally, closure of the negative state in the action (5) is weaker
than closure of the full transport: a nonidentity element of \(B\)
fixes the state \(1\in A\). Its positive residual remains. All boundary
compatibility statements above concern the complete group element.

The algebra therefore supplies strict composition, refinement, and
completion when the specified outgoing root groups permit it. The
remaining geometric input is to supply the actual incoming comparison
maps, the allowed outgoing supports, and the coherent Milnor-block
decompositions. These are not consequences of finite nilpotence alone.
