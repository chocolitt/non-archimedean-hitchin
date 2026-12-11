# Extending an actual lattice sheaf across an isolated base point

September 2, 2026.

There is a positive extension result for the input in this note. The
construction is the ordinary direct image, identified with a unique
Lipschitz completion of the corresponding norms. Its identification
with the full Milnor model uses harmonic-map regularity and the
zero-stalk Sato comparison; it is not a conclusion of norm completion
alone.

## 1. Precise input and conclusion

Let \(U\subset\mathbb C^2\) be a sufficiently small ball, put
\(U^\times=U\setminus\{0\}\), and let
\[
 j:U^\times\times S^1\hookrightarrow U\times S^1.
\]
Let \(Y\hookrightarrow T^*U\) be a smooth embedded holomorphic
Lagrangian, finite of degree \(r\) over \(U\). Choose its real
primitive phases \(\vartheta:Y\to S^1\). Write
\[
 B=\mathbb F_2[[t]],\qquad K=\mathbb F_2((t)).
\]

Suppose an actual ordinary sheaf \(F\) on \(U^\times\times S^1\) has:

1. free rank-\(r\) \(B\)-stalks and a rank-\(r\) localized local
   system \(E=F[1/t]\);
2. the strict full-period Milnor lattice convention, with geometric
   period equal to multiplication by \(t\);
3. precisely the positive spectral microsupport, including over the
   branch locus, and normalized microstalk \(k=\mathbb F_2\);
4. local identifications with the actual Milnor lattice models,
   preserving their phases and the full-circle convention.

The second condition is part of the proposed full-period atlas. It
should not be inferred merely from the existence of a \(B\)-action.

**Proposition.** After shrinking \(U\), \(F\) has a unique extension
within this class, with its restriction to \(U^\times\) fixed. It is
\[
                         \overline F=j_*F                        \tag{1}
\]
as an ordinary sheaf. It has free rank-\(r\) \(B\)-stalks, its
localization is the extension of \(E\), and its full microsupport
and microline are the prescribed ones over all of \(U\). After a
constant \(K\)-basis change it is the actual full Milnor lattice
model at the central fiber.

Here \(j_*\) means the underived direct image. In general
\(Rj_*F\) is not this extension.

## 2. Recovering the norm map

The punctured four-ball is simply connected. After pulling back the
circle to \(\mathbb R_s\), extend and trivialize \(E\) as the constant
space \(K^r\). The full-period convention gives the scalar deck
identification with \(t\).

The injection \(F\hookrightarrow E\), the strict local models and
their period supply additive norms
\[
 \nu_x(v)=\sup\{s:v\in F_{(x,s)}\},\qquad
 F_{(x,s)}=\{v:\nu_x(v)>s\},\qquad
 \nu_x(tv)=1+\nu_x(v).                                            \tag{2}
\]
These are splittable norms: their lattice chains in one period are
flags between a lattice \(L\) and \(tL\), and a residue basis adapted
to the flag lifts to a basis of \(L\).
Thus \(x\mapsto\nu_x\) is a map \(u\) to the enlarged Euclidean
building \(\mathscr B_r(K)\).

A local Milnor construction has an actual sublevel-cohomology
embedding \(W\subset V\). If its phase functions change uniformly
by at most \(\delta\), the sublevel inclusions, with their common
lower comparison space retained, give
\[
 W_x(s+\delta)\subset W_{x'}(s)\subset W_x(s-\delta).
\]
This proves local continuity and local Lipschitz regularity of (2)
on \(U^\times\). It uses actual sublevel maps, not eigenline
choices at a ramification point. See
[general_local_milnor_lattice_models.tex](general_local_milnor_lattice_models.tex),
the section on strict lattices.

We next prove the uniform estimate needed near the missing point.
This also checks why these particular sheaves cannot give folded,
nonharmonic building maps.

## 3. Clean microsupport excludes a folded phase crossing

On the étale spectral locus, the phase weights have local lifts
\(a_i\) satisfying
\[
                        da_i=\operatorname{Re}\lambda_i.          \tag{3}
\]
Away from phase ties the lattice chains give a fixed apartment.
At a generic phase-tie hypersurface, isolate one cluster of \(q\)
coincident phases by constant outer lattices \(L_-\supset L_+\).
The active residue is an ordinary subsheaf of
\[
                       V=L_-/L_+\simeq k^q.
\]
Its stalk at the simultaneous critical height is zero by the
strict convention.

Take a transverse two-disc with coordinates \((h,s)\). Its
restriction is noncharacteristic, because its conormal has zero
circle component. Up to straightening the ordered phase graphs,
the fronts are
\[
                   s=c_1h,\ldots,s=c_qh,\qquad
                   c_1<\cdots<c_q.
\]
The two sides determine flags \(P_\bullet,Q_\bullet\) in \(V\).
For \(c_j<c<c_{j+1}\), the local Morse complex in direction
\(d(s-ch)\) is, up to a common shift,
\[
         [\,P_{q-j}\oplus Q_j\longrightarrow V\,],\qquad
                       (v,w)\longmapsto v+w.                     \tag{4}
\]
Indeed the negative half-disc has a left and a right end carrying
these subspaces and a middle overlap carrying \(V\); its
Mayer--Vietoris complex is (4).

The intermediate direction is absent from the prescribed
microsupport. Hence (4) is acyclic:
\[
                         P_{q-j}\oplus Q_j=V.
\]
The flags are opposite. Their common adapted basis lifts to a
constant lattice basis in which the two adjacent chambers lie
in one apartment, with the analytically continued weights (3).
For several phase clusters this is done in the separate graded
pieces of the coarse lattice chain.

This is an explicit no-folding argument. For example, using the
same line on both sides of a two-sheet collision would give the
folded weights \(\pm|\operatorname{Re}z|\), but (4) would have
nonzero kernel and cokernel. Such a sheaf has extra microsupport
and is excluded by hypothesis.

The branch locus, intersections of different tie hypersurfaces,
and \(0\) lie in a closed subanalytic set
\(\Sigma\subset U\) of real codimension at least two. Coincident
tie-hypersurface germs were handled by (4). Outside \(\Sigma\),
the whole nearby image of \(u\) is in one fixed apartment, whose
weights are real parts of holomorphic functions.

An apartment is convex. Projection of a competitor onto that
apartment cannot increase its energy. The apartment map is the
ordinary Euclidean harmonic map with those weights; consequently
it is locally energy minimizing as a building-valued map. This
proves the needed converse locally, without importing the
arithmetic harmonic-to-Milnor implication.
The expanded flag computation is in
[clean_lattice_sheaf_harmonic_converse.tex](clean_lattice_sheaf_harmonic_converse.tex),
§3; nothing there uses mixed characteristic.

## 4. Uniform Lipschitz completion and genuine minimization

Finiteness of \(Y\to U\) bounds all the covectors in (3) on a
smaller closed ball. Thus the derivatives of the apartment maps
are bounded by one constant \(C\), with only a rank-dependent
change of constant for the building metric.

A closed subanalytic set of real codimension at least two can
be avoided by paths of length arbitrarily close to a short
straight segment. For endpoints outside the set, choose a
generic nearby intermediate point: the bad choices lie in the
cones from the endpoints over \(\Sigma\), of dimension at most
three. The two connecting segments can then avoid \(\Sigma\).
Integrating the apartment bound along these paths and using
continuity at punctured exceptional points gives
\[
                d(u(x),u(x'))\le C|x-x'|,
                   \qquad x,x'\in U^\times.                     \tag{5}
\]
The enlarged building is complete. Therefore (5) defines a
unique Lipschitz extension \(\bar u:U\to\mathscr B_r(K)\).

Here is the variational argument across \(\Sigma\); it proves
energy minimization, rather than only a formal Euler equation.
On a smaller ball let \(v\) be the Dirichlet energy minimizer
with boundary values \(\bar u\). Existence and uniqueness for
the present complete, locally finite building are the local
Dirichlet theorem of
[Gromov--Schoen, Corollary 4.3](https://www.numdam.org/item/PMIHES_1992__76__165_0.pdf).
Set
\[
                            w=d(\bar u,v).
\]
This belongs to \(H^1\), has zero boundary trace, and is weakly
subharmonic off \(\Sigma\): both maps there are locally energy
minimizing. This distance inequality is their Lemma 5.3.

The set \(\Sigma\) has local \(W^{1,2}\)-capacity zero. One uses
logarithmic normal cutoffs for smooth codimension-two strata,
ordinary radial cutoffs for higher codimension, and a locally
countable exhaustion of the finite subanalytic stratification.
Take cutoffs \(\chi_n\) vanishing near \(\Sigma\), tending to
one, with \(\|\nabla\chi_n\|_{L^2}\to0\).
Testing the subharmonic inequality with \(\eta\chi_n\) gives
an error bounded by
\[
 \|\eta\|_\infty\|\nabla w\|_{L^2}
                       \|\nabla\chi_n\|_{L^2}\longrightarrow0.
\]
Thus \(w\) is weakly subharmonic on the whole ball.
The maximum principle with its zero boundary trace gives
\(w=0\). Hence \(\bar u=v\) and is an actual energy minimizer.

In particular an isolated missing point does not support a
new harmonic defect. The coefficient field enters this step
only through its locally finite Euclidean building.

## 5. The extension is an ordinary lattice sheaf

Let \(\bar\nu_x\) be the norms of \(\bar u\). Define \(\bar F\)
as the sheaf of locally constant \(K^r\)-valued sections with
\[
                          \bar\nu_x(v)>s.                         \tag{6}
\]
Continuity makes its stalks precisely the strict balls (6).
They are free \(B\)-lattices of rank \(r\); the scalar period
is preserved by taking the uniform norm limit.

This sheaf equals the ordinary \(j_*F\). Indeed a section over
a small punctured product neighborhood is one constant vector
\(v\). If \(\bar\nu_0(v)>s_0\), continuity gives such a section
on a neighborhood of \((0,s_0)\). Conversely, if
\(\bar\nu_0(v)\le s_0\), every product neighborhood contains a
point with \(x\ne0\) and
\(s>\nu_x(v)\); the vector cannot be a section there. This
proves equality at the missing stalks, including exactly at
a critical height.

The distinction from a derived direct image is visible even
on a collar with no front: there \(F\) is a constant lattice
and a small punctured spatial neighborhood retracts onto
\(S^3\). Its third cohomology is that lattice. Thus \(R^3j_*F\)
need not vanish. No assertion that noncharacteristicity makes
\(F\simeq Rj_*j^{-1}F\) is used.

## 6. Full microsupport and the central Milnor model

We record the extra regularity input which upgrades (6) to
the claimed spectral sheaf. The local harmonic-building
splitting gives an actual product containing the entire
nearby image: a flat first-order factor and a residual factor
whose Lipschitz constants tend to zero on shrinking balls.
The primary statements are
[Gromov--Schoen, Lemma 6.2, Theorem 6.3(ii), and Theorem 2.4](https://www.numdam.org/item/PMIHES_1992__76__165_0.pdf).

At a fixed norm height, opposite flags in the first-order flat
split the relevant residue space into weight blocks. Constant
lattice lifts split all the nearby norms in that product.
On one such block subtract its smooth flat height \(a_\beta(x)\).
The residual norm-lattice sheaf has, on sufficiently small
neighborhoods, the estimate
\[
 \operatorname{SS}\subset
 \{(\xi,\tau):\tau\ge0,\ |\xi|\le\varepsilon\tau\},
                   \qquad\varepsilon\longrightarrow0.           \tag{7}
\]
This cone estimate follows directly from membership subgraphs
of the Lipschitz norms. It can be applied to a finite quotient
between two constant lattices, so all coefficients involved
in the local calculation are finite.

Restoring the flat heights and intersecting the bounds (7),
the only possible nonzero covectors at a central height are
\[
                         \tau(ds-da_\beta(0)),\qquad\tau>0.
\]
Their weights equal the limits of the apartment weights (3);
the residual derivatives tend to zero. Hence these are
exactly the covectors prescribed by \(Y\) above \(0\).
Equality of the full nonzero microsupport follows by closure
from \(U^\times\). Smooth-Lagrangian microlocal propagation
then extends the normalized microline \(k\) across the finitely
many missing points of \(Y\).

This argument, including the finite-quotient proof of (7), is
written out in
[harmonic_lattice_microsupport.tex](harmonic_lattice_microsupport.tex).
It applies to \(K=\mathbb F_2((t))\): it uses finite residue
spaces, norms and the building, not arithmetic characteristic
zero. The finite local quotients are constructible once their
microsupport is contained in the given subanalytic Lagrangian.

Finally isolate a central phase \(c\) by constant collar
lattices \(L_-\supset L_+\) in a window of length less than
one. The active quotient
\[
                    R=\bar F/L_+\subset L_-/L_+
\]
is a finite \(k\)-sheaf with \(R_{(0,c)}=0\).
The direct sum \(G\) of the full Milnor residues for all
spectral points over \(0\) with phase \(c\) also has zero
central stalk, and has the same smooth microsupport and
microline.

The Sato triangle kills the ordinary-background term at that
zero stalk. The relevant cosphere fiber is finite, so proper
base change lifts the microline identifications to an actual
ordinary isomorphism germ \(R\simeq G\). Over \(k=\mathbb F_2\)
this germ is unique. Its constant map on the lower collar
recovers the ambient residue-space map. Lifting an adapted
basis of the finitely many central phase residues gives the
constant \(K\)-basis change for the full periodic lattice.
This is the proof of the local comparison in
[actual_harmonic_milnor_local_comparison.tex](actual_harmonic_milnor_local_comparison.tex);
its Sato argument is over an arbitrary field and the lattice
lifting works equally over \(B\).

## 7. Uniqueness and the remaining global problem

Any extension satisfying the same actual local-model
conditions gives a continuous norm map agreeing with \(u\)
on \(U^\times\). Its value at \(0\) is forced by (5), hence its
strict lattice sheaf is (6). An isomorphism fixed on
\(U^\times\) is unique: after inverting \(t\) it is fixed on
the extended local system, and the free lattice sheaves
inject into that system.

This proposition requires an already glued ordinary sheaf
on the entire punctured ball. Compatible data on one
transverse circle or on only part of the boundary do not
constitute that input. The result removes the isolated-point
extension problem after such a sheaf has been constructed;
it does not produce the punctured sheaf from unrelated
incoming wall coefficients.
