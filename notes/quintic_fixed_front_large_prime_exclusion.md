# Large-prime exclusion at a fixed quintic front

6 September 2026.

This note proves the arithmetic corollary of the
[quintic-cone exclusion theorem](quintic_cone_exclusion.md): the fixed
whole multiplicity-one quintic model cannot occur for an actual
rank-five building norm map in sufficiently large residue
characteristic. No Cohen--Macaulay symbol hypothesis is used, and no
all-prime conclusion is claimed.

## 1. The complex input and the arithmetic conclusion

Fix once and for all the embedded quintic cone
\[
                  Y_5=(u^5,u^4v,uv^4,v^5)\subset\mathbf C^4
\tag{1}
\]
and a finite linear cotangent polarization
\(\mathbf C^4\simeq T^*\mathbf C^2\). Write \(x=(x_1,x_2)\)
for the base coordinates, \(\ell\) for the tautological covector,
and \(H\) for the primitive of the Liouville form on the cone,
normalized to vanish at its vertex. It is a quadratic polynomial in
the ambient linear coordinates restricted to the cone. Define its
positive real lift by
\[
 \Lambda_5=
 \{(\pi(q),\operatorname{Re}H(q);
               -\tau\operatorname{Re}\ell(q),\tau):
                                      q\in Y_5,\ \tau>0\}.
\tag{2}
\]
This is a fixed semialgebraic conic Lagrangian in the nonzero
cotangent bundle of \(\mathbf C^2_{\mathbf R}\times\mathbf R\).
Its smooth locus away from the vertex ray is connected.

**Complex input.** There is no complex real
constructible sheaf germ with nonzero microsupport contained in
\(\Lambda_5\), whose microlocal restriction to the connected
smooth locus is rank one in the ordinary graph-Morse degree, with
the canonical complex Maslov data. This follows from the
[complex exclusion theorem](quintic_cone_exclusion.md), which excludes
every clean rank-one complex microsheaf on the whole lift. Its two
main proof ingredients are the
[equivariant-lattice construction](quintic_torus_equivariance_and_weight_lattices.md)
and the [torus-weight obstruction](quintic_torus_weight_obstruction.md).
In particular the exclusion applies to ordinary sheaves embedded
in a constant five-dimensional sheaf with the boundary conditions
specified in Section 2.

The word *real* here is substantive. The
[weight-one microlocal comparison](quintic_weight_one_microlocal_comparison.md)
supplies the real-to-complex enhancement needed to apply the
microdifferential argument to such real microsheaves.
Nonexistence of a Cohen--Macaulay quantization alone is insufficient.

**Corollary.** There is a nonzero integer \(N\), depending only
on the fixed polarized front, such
that the following is impossible for every residue characteristic
\(p\nmid N\): an actual rank-five pluriharmonic norm map with the whole
local spectral germ equal to (1), of generic multiplicity one, in
the specified finite linear cotangent coordinates. The same applies
to an already isolated rank-five norm block with this spectral germ.

The conclusion holds over every finite extension of \(\mathbf F_p\),
with the same \(N\). It is independent of the ramification of the
nonarchimedean coefficient field and of the radius on which its
norm germ was initially defined. The proof is non-effective: no
numerical value of \(N\) is computed here.

## 2. The actual rank-five representative

Assume an arithmetic germ as in the corollary exists. Its actual
strict norm-lattice sheaf has, in one central phase window, the
ordinary quotient
\[
              F=\mathcal P/L_+\ \hookrightarrow\ W_M,
              \qquad W=L_-/L_+,\qquad\dim_k W=5.
\tag{3}
\]
The common limiting phase is unique because the spectral germ is
irreducible with multiplicity one. Translate this phase to height
zero. Continuity and the adjacent-lattice construction give (3),
and every stalk of \(F\) has dimension at most five.
This is an ordinary quotient, not the derived reduction
\(\mathcal P\otimes^L k\).

The [actual norm-sheaf theorem](clean_harmonic_norm_microsupport_arbitrary_spectra.md)
supplies
\[
                 \operatorname{SS}(F)\setminus0=\Lambda_5
\tag{4}
\]
in the phase window. On each etale graph chart its microstalk is
one copy of \(k\) in the ordinary graph-Morse degree. Along the
connected smooth Legendrian these microstalks form a local system,
with the usual orientation/half-form conventions; their rank remains
one, including over smooth ramification points. No character value
is prescribed or transferred in the present argument.

Choose a base ball and a height interval whose lower collar lies
below all primitive heights and whose upper collar lies above them.
On the lower collar the embedding in (3) is an isomorphism; on the
upper collar \(F=0\). At the central vertical line its stalk is
\(W\) for negative height and zero for nonnegative height.
In particular \(F_{(0,0)}=0\). These are actual boundary data,
not choices of an unbounded representative of a localized object.

## 3. There is one field-independent geometric model

The front (2) obeys the weighted dilation
\[
                         (x,t)\longmapsto(rx,r^2t),
                                      \qquad r>0.
\tag{5}
\]
Indeed \(H\) has degree two. Pullback by (5) identifies the
fronts and preserves ordinary stalk dimensions, injections into
the constant space, boundary conditions, and local Morse ranks.

Fix a small standard base ball and a standard height interval
containing all its primitive heights, with larger collars on every
side. Given any field-dependent germ radius or phase gap, take
\(r\) small enough that the image of this entire fixed window
under (5) lies in the original arithmetic phase window. Thus every
arithmetic germ yields (3) on the same standard window.
No uniform lower bound on its original radius or phase gap is needed.

Choose a finite subanalytic Whitney triangulation on a compact
neighborhood of a smaller standard window, adapted to the lower and
upper collars, the central vertical line, and (2), so that
\(\Lambda_5\) is contained in its conormals. This choice depends
only on the fixed real geometry. By
[Ganatra--Pardon--Shende, Proposition 4.8](https://johnpardon.com/manuscripts/15_wrappedconstructible.pdf),
microsupport containment in these conormals forces constructibility
for the chosen stratification. Hence (4) forces every arithmetic
\(F\) to use this same triangulation. One does not triangulate
the individual residue subspaces or use the number of subspaces
of \(k^5\), which grows with the residue field.

Compact boundary artifacts cause no problem. For instance extend
the restricted sheaf by zero from a slightly larger fixed window
into a compact ambient manifold, and add its fixed boundary strata
to the triangulation. This is exact on ordinary sheaves and does
not increase stalk dimensions. Impose microsupport containment only
on the smaller interior window; all conormal directions over the
external boundary may be allowed. Thus no artificial boundary
condition is imposed at a base cutoff.

## 4. Integral finite tests and the solution scheme

Let \(P\) be the finite face poset of this triangulation, with
\(s\) simplices. There are at most \(6^s\) possible ordinary
dimension vectors satisfying the stalk bound. For one such vector,
choose a basis at every simplex. A sheaf diagram is then a finite
collection of matrices of size at most five, with integral polynomial
composition relations. Compatible embeddings into the constant
\(k^5\) are additional matrices subject to commutativity equations
and full-rank conditions. Lower-collar isomorphisms, upper-collar
vanishing, and the central zero stalk are finite rank conditions too.

There is also a finite list of integral perfect Morse tests imposing
the required interior microsupport. To see finiteness, take one test
in each connected component of the smooth conormal Legendrian of
the triangulation. Microstalks are locally constant on such a
component. Vanishing there excludes that component; smooth-point
detection excludes an additional microsupport component supported
only in the singular part. This is the argument in
[the fixed-triangulation finite-test note](finite_microsupport_tests_for_fixed_triangulation.md).
The needed integral perfect representatives and detection statements
are provided by
[Ganatra--Pardon--Shende, Proposition 4.10, Proposition 4.20, and Corollary 4.22](https://johnpardon.com/manuscripts/15_wrappedconstructible.pdf).

At a fixed smooth graph point of \(\Lambda_5\) in the interior,
impose one-dimensional Morse cohomology in the chosen graph degree
and zero in other degrees. Equivalently, impose these conditions
on the finitely many relevant smooth conormal pieces. Once clean
support is imposed, connectedness of the smooth part of (2) makes
the microlocal rank one throughout. In particular the complex
output cannot lose all microsupport near the vertex.

Each perfect test evaluates to a bounded finite complex of sums
of the diagram stalk spaces. Its differentials have entries that
are integral polynomial expressions in the diagram matrices.
Acyclicity and prescribed cohomology dimensions are finite unions
of locally closed matrix-rank conditions. If a perfect representative
uses a direct summand, its integral idempotent and induced rank
conditions are included. All these constructions commute with
extension to any coefficient field.

Taking the finite disjoint union over dimension vectors and the
necessary rank conditions produces a scheme
\[
                        \mathscr X\longrightarrow\operatorname{Spec}\mathbf Z
\tag{6}
\]
of finite type. Its points over a field encode based ordinary
diagrams with exactly the properties needed here. A quotient by
change of basis is unnecessary. In particular, existence of (3)
over any residue field gives a point of \(\mathscr X\) over
that field.

The fixed front is not being reduced modulo \(p\). It is fixed
real semialgebraic geometry used to construct integral incidence
and Morse matrices. Its complex polynomial coefficients and the
size of the finite-field building introduce no parameter in (6).

## 5. Arithmetic specialization

The complex exclusion theorem implies \(\mathscr X(\mathbf C)=\varnothing\):
a complex point would give an ordinary sheaf on the fixed window
whose microlocal germ at the vertex contradicts that theorem.
Consequently the generic fiber \(\mathscr X_{\mathbf Q}\) is empty.

Take a finite affine cover \(\mathscr X=\bigcup_j\operatorname{Spec}A_j\).
Since \(A_j\otimes_{\mathbf Z}\mathbf Q=0\), some nonzero
integer \(N_j\) kills \(1\) in \(A_j\). Put
\(N=\prod_jN_j\), omitting empty charts. If \(p\nmid N\),
none of the rings \(A_j\) has a point over any field of
characteristic \(p\). Thus no arithmetic representative (3)
exists in that characteristic. This proves the corollary.

This is an existence transfer of the entire finite diagram. It
does not apply a multiplicative character to its entries, lift a
prescribed residual sheaf, or assume a particular normalized
microline monodromy. It also makes no assertion at the finitely
many primes dividing \(N\).

## 6. Exact scope under coordinate changes

The immediate conclusion is for the one fixed finite linear
cotangent model chosen in Section 1. It is uniform in the residue
extension and in all actual norm maps with that model. For any
other *fixed* finite linear polarization, the same argument gives
its own finite exceptional set; a finite collection of fixed
models is handled by their union.

A base coordinate diffeomorphism and its cotangent lift preserve
ordinary sheaf degrees and stalk dimensions by pullback. A height
translation induced by a fixed closed base one-form is harmless
as well. Thus identifications of this kind can be included whenever
they identify the front with the chosen model and its boundaries.

An arbitrary holomorphic symplectic identification may mix base
and fiber coordinates. Its sheaf counterpart is generally an
integral transform, which need not preserve the ordinary degree-zero
representative or the bound five on its stalks. Complex microlocal
nonexistence can transport under the appropriate contact equivalence,
but the uniform arithmetic bound proved here does not automatically
transport with it. In particular this note does not prove a single
prime bound uniform over all nonlinear symplectically equivalent
germs, or over an arbitrarily varying family of linear polarizations.

The [earlier cubic transfer gate](cubic_bounded_stalk_characteristic_transfer.md)
has the same restriction; it does not supply the missing bound for
transformed representatives. Additional controlled integral kernels
or a verified finite-family microlocal model would be needed for
that stronger uniformity claim.

Finally, no statement here applies to a quintic component coupled
to other components at the same phase-space point, or with larger
generic multiplicity, unless an actual isolated rank-five block
with the stated clean support has first been constructed.
