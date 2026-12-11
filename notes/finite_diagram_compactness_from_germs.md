# Adic compactness from local germs and one period fiber

September 2, 2026.

The fixed local-model cover in
[the finite-order compactness argument](finite_order_existence_and_adic_compactness.md)
can be weakened.  A common finite constructible stratification
turns point germs into data on fixed simplicial stars.  Moreover,
for the requested singular support and microstalk, only the
first two coefficient reductions need to be checked after
taking the limit.  Exact circle period is a separate condition;
one whole-circle germ on each connected base component suffices.

None of these arguments constructs a finite-order realization.
They remove a uniform-neighborhood requirement from the
passage from finite realizations to an ordinary lattice.

## 1. Standing finite data

Put
\[
 N=X_{\mathbf R}\times S^1,\qquad
 B=\mathbf F_2[[t]],\qquad R_n=B/(t^n),\qquad K=B[1/t].
 \tag{1}
\]
Let \(\Lambda\subset T^*N\setminus0\) be the fixed smooth
conic lift of the spectral front, with its fixed microlocal
degree normalization.  The normalized microlocal category
along \(\Lambda\) is understood as in the local Milnor models.

Choose a finite triangulation \(\mathcal T\) of the compact
space \(N\), sufficiently fine that every constructible
finite realization under consideration is constant on its
open simplices.  This is available when those realizations
have singular support in the fixed subanalytic \(\Lambda\):
take a compatible Whitney stratification and a finite
triangulation.  Refine it to accommodate the finitely many
reference models and fibers used below.

The relevant inputs are ordinary sheaves, with free
rank-\(r\) \(R_n\)-stalks.  Their cellular description is
therefore a finite diagram of \(r\)-by-\(r\) matrices over
\(R_n\), with the face-composition relations.  We use the
same ordinary cellular description as in the preceding
compactness note.

After taking a further barycentric subdivision, each
specified subcomplex may be assumed **full**: its intersection
with every simplex is either empty or one face.  In
particular this can be arranged simultaneously for finitely
many fixed fibers \(\{x_j\}\times S^1\).

## 2. Germs along a full subcomplex extend to its fixed star

Let \(A\) be a full subcomplex of the finite triangulation.
Write
\[
 \operatorname{St}(A)
   =\bigcup_{\sigma\cap A\ne\varnothing}\sigma^\circ .
 \tag{2}
\]
This is the open simplicial star.  On each simplex, let
\(y_A\) be the sum of barycentric coordinates at vertices
belonging to \(A\).  Fullness gives
\[
 \operatorname{St}(A)=\{y_A>0\},\qquad
 A=\{y_A=1\}.
 \tag{3}
\]
The functions agree on faces and hence define one continuous
function on the whole finite complex.

For \(0<\delta<1\), put
\[
                 V_\delta=\{y_A>1-\delta\}.
 \tag{4}
\]
These are a neighborhood basis of compact \(A\).  Indeed,
outside any neighborhood of \(A\), compactness and (3)
bound \(y_A\) strictly below \(1\).

Every incident open simplex has a connected convex
intersection with \(V_\delta\).  All its incidences with
other retained simplices are unchanged.  Consequently both
\(\operatorname{St}(A)\) and \(V_\delta\), with these
cellular stratifications, have the same finite
face-poset description for ordinary constructible sheaves.
Restriction is an equivalence
\[
 \operatorname{Sh}_{\mathcal T}(\operatorname{St}(A);R)
       \xrightarrow{\ \sim\ }
 \operatorname{Sh}_{\mathcal T|V_\delta}(V_\delta;R)
 \tag{5}
\]
for any coefficient ring \(R\).

One can see the unchanged cellular geometry explicitly.
For barycentric coordinates \(b_v\) and \(y=y_A>0\), set
\[
 b'_v=
 \begin{cases}
 (1-\delta+\delta y)b_v/y,&v\in A,\\
 \delta b_v,&v\notin A.
 \end{cases}
 \tag{6}
\]
This gives a homeomorphism
\(\operatorname{St}(A)\to V_\delta\) preserving every open
simplex and fixing \(A\).  Inclusion induces the identity
on the incident face-poset diagram.  In particular (5)
retains all monodromy already present along \(A\); it is
not a comparison of stalk ranks alone.

**Germ extension lemma.** Two \(\mathcal T\)-constructible
sheaves on \(\operatorname{St}(A)\) that have isomorphic
germs along \(A\) are isomorphic on the entire fixed star.
A specified germ isomorphism has a unique extension.

**Proof.** Represent the germ isomorphism on an open
neighborhood of \(A\), and choose \(V_\delta\) contained
there.  Apply full faithfulness and essential surjectivity
of (5).  Two choices give the same extension after restricting
to a smaller \(V_\delta\). \(\square\)

Fullness is substantive.  Without it, a simplex may meet
the chosen subcomplex in two disjoint corners.  Its
intersection with a small neighborhood can then be
disconnected, and independent germ maps at the two
corners need not extend across that simplex.

For a single vertex, the lemma says that a local germ
isomorphism extends to a fixed open star.  Thus, if
\(F_n\) is locally isomorphic to the prescribed Milnor
model near every point, neighborhoods depending on \(n\)
cause no problem.  Choose a fixed reference model on the
star of each of finitely many vertices.  Its germ agrees
with \(F_n\) there, and the lemma supplies an isomorphism
on that whole star.  No uniform original neighborhood
was required.

This last conclusion assumes actual isomorphism of local
sheaf germs with the references.  It does not assert
that microstalk ranks classify local Milnor sheaves.

## 3. A finite-free microstalk is determined here by two reductions

For a finite constructible diagram with free stalk modules,
each fixed local Morse test is computed by a bounded
complex of finite free modules.  One can take cellular
relative cochains on a sufficiently small subanalytic
Morse pair.  This description commutes with coefficient
reduction and localization.

We need the following elementary local-ring calculation.

**Two-reduction lemma.** Let \(C\) be a bounded complex
of finite free \(B\)-modules.  Suppose
\[
 \begin{split}
 H^j(C\otimes_B k)&=
  \begin{cases}k,&j=-1,0,\\0,&\text{otherwise},\end{cases}\\
 C\otimes_B R_2&\simeq
                 [R_2\xrightarrow{\ t\ }R_2]
                    \quad\text{in degrees }-1,0.
 \end{split}
 \tag{7}
\]
Then \(C\simeq k\) in degree \(0\).
In the second line it suffices to know that both nonzero
cohomology groups have \(k\)-dimension \(1\), in those degrees.

**Proof.** Cancel every unit entry in the differentials
by elementary row and column operations and splitting
off contractible two-term summands.  The remaining bounded
finite-free complex is minimal: every differential entry
is in \((t)\).  Its reduction modulo \(t\) has zero
differential.  The first line of (7) therefore says that
the entire minimal complex is
\[
                         [B\xrightarrow{\ a(t)\ }B],
                          \qquad a(t)\in tB,
 \tag{8}
\]
in degrees \(-1,0\).  If \(a(t)\in t^2B\), its reduction
modulo \(t^2\) has zero differential, and both cohomology
groups have \(k\)-dimension \(2\), contrary to (7).
Thus \(a(t)=t\,u(t)\) with \(u(t)\in B^\times\).
Changing one basis gives \([B\xrightarrow{t}B]\), whose
only cohomology is \(k\) in degree \(0\). \(\square\)

We will also use derived Nakayama in this same elementary
form: if \(C\otimes_B k\) is acyclic, the minimal complex
has no terms, so \(C\) is acyclic.

These statements do not require uniform choices of Morse
neighborhoods as \(n\) varies.  For the limiting
constructible sheaf, choose one Morse pair at the
covector being tested.  Its finite-free complex reduces
to the corresponding test of every finite sheaf.

## 4. Finite diagrams and a weaker admissibility condition

Here is a sufficient finite-order hypothesis which avoids
specifying a fixed whole local-model cover.

For arbitrarily large \(n\), suppose there is an ordinary
\(\mathcal T\)-constructible \(R_n\)-sheaf \(F_n\) such that:

1. Every stalk is \(R_n^r\).
2. \(SS(F_n)\subset 0_N\cup\Lambda\).
3. At every normalized nonzero covector of \(\Lambda\),
   its derived microstalk is
   \([R_n\xrightarrow{t}R_n]\) in degrees \(-1,0\).
4. On each connected component of \(X\), choose one
   \(x_j\).  The germ of \(F_n\) along the **whole**
   fiber \(A_j=\{x_j\}\times S^1\) is isomorphic to
   \(L_j/t^nL_j\), where \(L_j\) is a fixed ordinary
   full-circle Milnor model with the specified geometric
   period.

The original finite-order realization problem implies
all four conditions, even if its spatial neighborhoods
depend on \(n\).  The pointwise germ hypothesis discussed
in §2 is stronger than Conditions 2--3 and can be used
instead if actual local-model isomorphisms are wanted
in the final object.

Choose the fixed stars of the \(A_j\) inside the domains
of the \(L_j\).  By §2, Condition 4 supplies actual
isomorphisms on these fixed stars.

At every simplex frame the stalk as \(R_n^r\), and
include these finitely many star isomorphisms in the
data.  There are only finitely many such framed diagrams
and witnesses because \(R_n\) is a finite ring.  Let
\(S_n\) be the subset satisfying Conditions 1--4.
Finiteness does not require a chosen finite algorithm
for checking every covector in Conditions 2--3.

Reduction gives maps \(S_{n+1}\to S_n\).  Freeness of
stalks makes reduction ordinary.  Singularity conditions
are preserved by coefficient base change, and the
microstalk complex in Condition 3 reduces to the
same two-term complex at the lower order.  The chosen
star isomorphisms reduce as actual isomorphisms.

The finite-branching tree argument from the earlier
compactness note therefore gives a compatible path
\[
                  s_n\in S_n,\qquad
                         s_{n+1}\bmod t^n=s_n .
 \tag{9}
\]
Taking inverse limits of the finitely many matrix
entries gives an ordinary \(\mathcal T\)-constructible
\(B\)-sheaf \(F\), with stalks \(B^r\).  The star
isomorphism matrices converge to invertible matrices,
so
\[
                      F|_{\operatorname{St}(A_j)}
                         \simeq L_j .
 \tag{10}
\]
There is no exchange of an arbitrary stalk with an
inverse limit in this construction: the limiting
object is the sheaf of the limiting finite diagram.

If one also includes the finitely many vertex-star
isomorphisms from the last paragraph of §2, their
limits give actual local Milnor-model isomorphisms.

## 5. Singular support, microstalk, and localization of the limit

The limiting diagram has ordinary reduction
\(F/t^nF=F_n\).  For any fixed Morse test, its bounded
finite-free complex \(C\) satisfies
\[
               C\otimes_B R_n
                    =\text{the corresponding complex for }F_n.
 \tag{11}
\]

Outside \(0_N\cup\Lambda\), the reduction modulo \(t\)
is acyclic on the relevant Morse tests.  Derived
Nakayama from §3 therefore gives
\[
                       SS(F)\subset SS(F_1)
                                      \subset0_N\cup\Lambda .
 \tag{12}
\]
At a point of \(\Lambda\), Conditions 3 and (11)
give exactly (7).  The two-reduction lemma implies
that the normalized microstalk of \(F\) is \(k\)
in degree zero.  Thus the nonzero singular support
is precisely \(\Lambda\).  Under the standing
microlocal normalization these microstalks form a
rank-one \(k\)-local system on \(Y\), and it is
constant because \(k^\times=\{1\}\).

Localization also commutes with the finite Morse
complexes.  Hence
\[
                \mu(F[1/t])
                     =(\mu F)\otimes_B K=0 .
 \tag{13}
\]
The localized sheaf has no singular support outside
\(\Lambda\), by (12), and none on \(\Lambda\), by
(13) and the local microlocal description along a
smooth conic Lagrangian.  It is therefore an
ordinary rank-\(r\) \(K\)-local system \(E\).

The natural map \(F\to E\) is injective on stalks,
because those stalks are finite free \(B\)-modules.
Thus \(F\) is the required ordinary lattice
subsheaf of its localization.  No uniform
pseudo-inverse bound on every cellular
generization map is needed for this conclusion.

## 6. Why the whole-fiber datum is retained

Local germs and normalized microstalk alone do not fix
the circle period.  On a circle with one marked front
point, a rank-one cellular sheaf can have the two
generization arrows
\[
                         (\mathrm{id},\,t\,u(t)),
                             \qquad u(t)\in1+tB.
 \tag{14}
\]
It has the same local Milnor germ as
\((\mathrm{id},t)\): on a small interval the left
and right chambers can be reframed independently.
It also has the same singular support and
microstalk \(k\).  But its localized increasing-circle
holonomy is \((t\,u(t))^{-1}\), with the convention
of the original local model.  The unit factor
cannot be removed by a global circle reframe.

Condition 4 removes exactly this issue.  Equation
(10) implies that the localized circle holonomy
is \(t^{-1}\mathrm{id}\) at the chosen fiber in
each connected component.  For the local system
\(E\) on \(X\times S^1\), the circle monodromies
at different base points are conjugate by
parallel transport along \(X\).  Being the
specified scalar, this holonomy is therefore
\[
                           t^{-1}\mathrm{id}
                   \quad\text{on every circle fiber}.
 \tag{15}
\]
In a flat frame along the real-time cover, the
actual pulled-back lattice then satisfies
\[
                              F_{s+1}=tF_s.
 \tag{16}
\]
Thus the geometric period and the oriented-circle
holonomy are both retained with their original
conventions.

The strengthened conclusion is consequently the
ordinary periodic lattice with
\[
 \boxed{\quad
  SS(F)\setminus0=\Lambda,\qquad
  \mu F=k_Y,\qquad
  F\hookrightarrow E,\qquad
  E\text{ an ordinary rank-}r\ K\text{-local system}.
 \quad}
 \tag{17}
\]
Its only existence input is the stated supply of
actual finite-order sheaves.  The compactness
argument does not replace the unresolved
construction of those sheaves.
