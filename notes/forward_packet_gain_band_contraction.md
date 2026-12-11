# Actual gain inclusions and relative band acyclicity

September 2, 2026.

On a central window of the forward-rectangle construction, the
actual gain-inclusion maps are precisely the complete packet's
local-system continuation maps. Consequently the proper relative
cochains of every gain band contained in that window vanish. The
argument uses one sheaf map over a closed parameter triangle,
including its identity boundary at gain width zero.

## 1. The actual family of inclusions

Retain the square \(D\), its full forward collar \(E\), and the
actual sheaf
\[
 \mathscr B\subset\operatorname{pr}^{-1}\mathscr A
\]
from [the forward-rectangle theorem](forward_rectangle_gain_packet_criterion.md).
Here \(\mathscr A\) lives on the spatial variables \((w,y)\), and
\(a\) is the original real gain parameter. Let \(J\) be an open
interval on which
\[
 K=\mathfrak R_{D,E}(\mathscr B)[1]
\]
is the genuine local system supplied by that theorem. The same
argument works for a bounded local system of complexes.

Choose any compact interval \(I=[\ell,u]\subset J\), and use the
closed triangle
\[
 \Sigma_I=\{(a,h):\ell\le a\le a+h\le u\}.
\]
On the spatial variables times this triangle define
\[
 b(w,y,a,h)=(w,y,a+h),\qquad
 q(w,y,a,h)=(w,y,a).
\]
There is one canonical monomorphism of ordinary sheaves
\[
                    \Phi:b^{-1}\mathscr B
                               \longrightarrow q^{-1}\mathscr B.
 \tag{1}
\]

To check the assertion, both sheaves are subsheaves of the same
pullback of \(\mathscr A\). At every point of the triangle, gain
monotonicity gives the inclusion of image stalks
\[
            \mathscr B_{(w,y,a+h)}
                       \subset \mathscr B_{(w,y,a)}
                       \subset\mathscr A_{(w,y)}.
\]
For subsheaves of one ambient sheaf, these nested image stalks
give a unique sheaf inclusion. This proves (1) on the entire
triangle, not merely on its individual constant-width slices.

Ordinary inverse image is exact, including along the closed face
\(h=0\). On that face the two embeddings into the ambient sheaf
coincide, so
\[
                            \Phi|_{h=0}=\mathrm{id}.
 \tag{2}
\]
No extension by zero in the \(h\)-variable is used. In particular
there is no moving-open-endpoint direct-image calculation here.

## 2. Proper relative cochains identify the map with continuation

Apply proper relative cochains in \(w\) to (1). The maps from
\(D\) and \(E\) to the remaining parameters are proper. Proper
base change therefore applies to \(b\), \(q\), and the closed
faces of \(\Sigma_I\), giving one morphism
\[
                  \Psi:b_0^{-1}K\longrightarrow q_0^{-1}K
                  \quad\text{on }U_y\times\Sigma_I,
 \tag{3}
\]
where \(b_0(y,a,h)=(y,a+h)\) and \(q_0(y,a,h)=(y,a)\).
Its restriction at \(h=0\) is the identity by (2).

The source and target in (3) are local systems. The cone of (3)
is therefore locally constant. Every point of \(\Sigma_I\) is
joined to its zero-width boundary by
\[
                    (a,h)\longmapsto(a,sh),\qquad 0\le s\le1.
\]
The cone vanishes at that boundary, so it vanishes throughout the
triangle. Thus every map in (3) is an isomorphism.

More precisely, it is the canonical local-system transport from
\(a+h\) back to \(a\). Use the interval path
\(s\mapsto a+(1-s)h\) to identify the two local systems in (3).
Under this identification, (3) is a locally constant endomorphism
whose value at \(h=0\) is the identity. It is therefore the
identity everywhere. We have proved
\[
 \boxed{
 \mathfrak R_{D,E}\bigl(\mathscr B(a+h)\to\mathscr B(a)\bigr)[1]
       =\operatorname{PT}_{a+h\to a}
       \quad\text{whenever }[a,a+h]\subset J.}
 \tag{4}
\]
Here the notation means the map of the actual sliced sheaves,
with the proper base-change identifications above. For a local
system of complexes, the same uniqueness statement follows from
the deformation retraction of the triangle onto its zero-width
edge, applied to the category of locally constant complexes.

## 3. Vanishing of the actual relative gain band

Define the ordinary family quotient
\[
 \mathscr Q_I=
             q^{-1}\mathscr B\big/b^{-1}\mathscr B
                    \quad\text{on }(D\times U_y)\times\Sigma_I.
 \tag{5}
\]
Its restriction to a fixed \(h\) is exactly the actual band
\(\mathscr B/T_h^{-1}\mathscr B\). Exactness of inverse image also
identifies its endpoint restrictions, including \(h=0\).

Applying the derived relative functor to the short exact sequence
defining (5), and using (3), gives
\[
 \boxed{
       \mathfrak R^{\Sigma_I}_{D,E}(\mathscr Q_I)[1]
                 \simeq \operatorname{Cone}(\Psi)
                 \simeq0.}
 \tag{6}
\]
This is vanishing of one derived sheaf on the closed parameter
triangle. It implies, by proper base change, that
\[
 \mathfrak R_{D,E}
       (\mathscr B/T_h^{-1}\mathscr B)=0
 \quad\text{on }\{(y,a):[a,a+h]\subset J\}.
 \tag{7}
\]
In particular all cohomology groups of the corresponding actual
relative band vanish at every fixed remaining parameter. No
ordinary exactness of relative cohomology is assumed: (6) uses
its exactness as a derived functor and the actual short exact
sequence of sheaves.

## 4. Coherence and the source data covered by the result

For nonnegative \(h_1,h_2\) whose endpoints remain in \(I\), the
original inclusions satisfy
\[
 \Phi_{a,h_1}\,\Phi_{a+h_1,h_2}
                   =\Phi_{a,h_1+h_2}.
 \tag{8}
\]
This is an equality of the family maps on the corresponding
closed parameter simplex: both are the unique inclusion into the
same ambient sheaf. The same assertion holds for arbitrarily
many increments, with zero increments giving identities. These
strict diagrams precede the proper derived functor, so their
images supply all composition coherences for (4).

The contraction to zero width is a homotopy inside these closed
parameter simplices. After modeling the locally constant proper
pushforwards by cochains of local systems, the usual prism maps
realize the associated continuation homotopies, compatible with
subdivision and with (8). This is not an assertion that the
unintegrated spatial sheaf is constant during the homotopy.
Equivalently, in the derived
locally constant category, restriction to the zero-width edge
is an equivalence; the extension of its specified identity is
unique up to coherent homotopy. The derived contraction (6) is
therefore compatible with the supplied actual chart and cap
comparison maps.

This proves that a relative cocycle already represented in one
of the actual bands (5) admits a primitive on the complete
forward pair. Choosing a particular primitive or a literal
contracting homotopy on a chosen complex still entails the usual
cochain-model choices; the derived vanishing and continuation
identifications above are canonical.

The result does not turn an arbitrary matrix-valued obstruction
into such a relative packet cocycle. It supplies neither missing
off-alignment neutralizations nor a global compatible label
system. Those are additional source data, separate from the
local band acyclicity proved here.
