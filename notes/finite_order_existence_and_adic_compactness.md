# Finite-order existence is enough over a finite coefficient field

September 2, 2026.

The global construction can be reduced to **separate existence at
arbitrarily high finite orders**. The constructions at those orders
need not initially be compatible. In particular, their auxiliary
angles may differ. This uses the finite coefficient field and a fixed
finite cellular presentation of the local Milnor lattices.

It does not prove existence at any new order. The first integer
obstruction, and the higher obstructions to individual finite-order
objects, remain actual existence conditions.

## 1. The fixed local realization problem

Let \(N=X_{\mathbf R}\times S^1\),
\(k=\mathbf F_2\), \(B=k[[t]]\), and
\(R_n=B/(t^n)\). Fix the local ordinary \(B\)-lattice models
\(F_i\) on a finite cover \(V_i=U_i\times S^1\) of \(N\),
where the \(U_i\) are spatial charts. Their stalks are
free of rank \(r\), their geometric period map is multiplication
by \(t\), and their normalized microstalks are \(k\).
Write \(F_{i,n}=F_i/t^nF_i\).
With \(F_{s+1}=tF_s\), the increasing-circle holonomy of the
localized sheaf is \(t^{-1}\); it is distinct from this period map.

Use one finite triangulation of \(N\) adapted to the local models
and the cover, shrinking the finitely many subanalytic spatial charts
inside their original domains if necessary. Each \(V_i\) is a union
of open simplices. All the \(F_{i,n}\) then have presentations on
the same finite face posets. We retain the full circle in each
\(V_i\), so an isomorphism there compares the geometric period
map as well. This is the same finite-presentation input
used in the [completion lemma](dense_wall_completion_lemma.md).
It is available for the fixed analytic front and the actual local
Milnor models: their constructible stratification is fixed before
reducing the coefficient ring.

An ordinary sheaf constructible on the open simplices of a finite
triangulation is described by its stalk modules and its generization
maps along face relations, satisfying the composition relations.
For this cellular description, see
[Curry, Section 2](https://www2.math.upenn.edu/~jucurry/papers/co_sheaf_dereq.pdf).
We use ordinary sheaves, so no choice of higher chain homotopies is
part of this description.

Call an \(R_n\)-sheaf **admissible** if its restriction to each
\(V_i\) is isomorphic to the corresponding \(F_{i,n}\).
These are isomorphisms of the complete local sheaf diagrams,
including the prescribed period map. Merely specifying the ranks
of the microstalk groups is a weaker condition and is not used here.

## 2. Finiteness and compatible choices

**Proposition.** If admissible ordinary \(R_n\)-sheaves exist for
arbitrarily large \(n\), then there is an ordinary \(B\)-sheaf
\(F\) with \(F|_{V_i}\simeq F_i\). Consequently it has the
specified rank, period, singular support, and normalized microstalk.

**Proof.** At every cell choose an identification of its stalk with
\(R_n^r\). A framed cellular diagram is now a finite list of
matrices in \(\operatorname{Mat}_r(R_n)\), subject to the finite
composition relations. There are only finitely many such lists:
\(R_n\) is a finite ring.

Include in the data an isomorphism to \(F_{i,n}\) on each
\(V_i\). After fixing cellwise bases for the local models, each
isomorphism is a finite list of invertible matrices satisfying finite
intertwining relations. There are again only finitely many choices.
Denote the resulting finite set of diagrams with local
identifications by \(S_n\). Its nonemptiness is exactly the stated
ordinary local realization problem at order \(n\).

Coefficient reduction defines an actual map

\[
 S_{n+1}\longrightarrow S_n.                                      \tag{1}
\]

Indeed, all stalks are free, so reduction is ordinary tensor product;
it preserves every diagram relation, local identification, and period
map. The maps (1) need not be surjective. Nonemptiness at arbitrarily
high orders implies nonemptiness at every lower order by reduction.

Make a rooted tree whose vertices at level \(n\) are the elements
of \(S_n\), with a vertex joined to its reduction. Add a single root
at level zero. This tree has finite branching and vertices at every
depth. The elementary infinite-path lemma gives a compatible sequence

\[
 s_n\in S_n,\qquad s_{n+1}\bmod t^n=s_n.                         \tag{2}
\]

For completeness, choose at the root a child having descendants at
arbitrarily large depths. Such a child exists because there are only
finitely many children. Repeat the same choice at the selected child.
This constructs (2); it does not presume that every finite object
extends to the next order.

Take the inverse limit of each matrix entry in (2). At each cell the
module becomes \(B^r\). Every composition relation holds in the
limit because it holds modulo all powers of \(t\), and
\(\bigcap_n t^n B=0\). The resulting finite diagram defines an
ordinary \(B\)-sheaf \(F\).

The local identifications included in \(S_n\) also converge entry by
entry. Their reductions modulo \(t\) are invertible, so their limits
are invertible matrices over \(B\). They intertwine all the limiting
generization and period maps. Thus they give actual isomorphisms
\(F|_{V_i}\simeq F_i\). In particular, no interchange of arbitrary
stalks with an inverse limit, and no lifting theorem for the local
automorphism groups, is needed. \(\square\)

## 3. Application to the lattice and its localization

The proposition preserves the **whole** local model. It therefore
gives

\[
 F_{s+1}=tF_s,\qquad
 \mu_B F\simeq k_Y,\qquad
 F[1/t]\text{ a rank-}r\ k((t))\text{-local system}.               \tag{3}
\]

The microstalk assertion in (3) uses the actual local Milnor models.
After normalization these microstalks form a rank-one \(k\)-local
system on \(Y\); it is constant because \(k^\times=\{1\}\).
Each local model embeds into its localization. These local
injections identify \(F\) with a lattice subsheaf of \(F[1/t]\).

At finite order the microstalk is the two-term complex

\[
 [R_n\xrightarrow{\ t\ }R_n]
 \quad\text{in degrees }-1,0.                                   \tag{4}
\]

Its two cohomology groups are both \(k\). Replacing (4) by just one
of these groups would change the local realization problem and
would not justify the proposition's application.

## 4. What may vary with the order

Suppose an independent geometric argument produces, for each
arbitrarily large \(n\), a global ordinary \(R_n\)-sheaf with the
specified local models. That argument may choose a different angle
\(\theta_n\), different cutoffs, different local frames, or a
different subdivision at each order. Only its final sheaf is used
in the finite sets \(S_n\).

A variable subdivision causes no problem when the resulting sheaf
is locally the fixed \(F_{i,n}\): it is then constructible for the
fixed triangulation as well. Extra walls used to present a local
system are auxiliary; they do not become new singular-support
strata of the resulting sheaf.

Consequently one need not first construct a common angle or
continuation data compatible for all \(n\). Separate finite-order
ordinary realizations suffice. By contrast, partial wall diagrams,
objects only in a microlocal quotient, or objects with additional
singular support are not elements of \(S_n\).

The finite field is used essentially in this argument. Over an
infinite field, a tree of possible finite lifts can have infinite
branching and arbitrarily long finite branches but no infinite
branch. Additional compactness would then be needed. The local
geometric constructions themselves are not asserted to require a
finite field for this reason.

The contrapositive is useful: failure of this fixed local realization
problem over \(B\) is detected by emptiness of \(S_n\) for some
finite \(n\). This gives no effective bound on that \(n\), and does
not remove the need to prove the finite-order existence assertions.
