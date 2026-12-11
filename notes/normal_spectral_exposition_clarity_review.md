# Graduate-reader clarity review

September 4, 2026. This is an exposition review of the six separate
section drafts, with particular attention to the geometry section and
to the passage between subjects. It supplements
`normal_spectral_exposition_clarity_review_2.md`; its front, numerical,
and arithmetic recommendations are not repeated in full. No other
author's section was edited. The comparison recommendations assigned to
me have been implemented in `exposition_comparison_section.tex`.

The intended reader can be expected to know coherent sheaves, basic
intersection theory, and graduate commutative algebra. The text should
state the particular external theorems it uses, while giving short
definitions for the genuinely new microlocal and symplectic terms. It
need not reconstruct Floer theory or resolution of singularities.

## Corrections and integration points

1. **Two literal TeX typos in the geometry equations.** In
   `exposition_geometry_section.tex`, the remaining Tyurina family is
   displayed as `x(y+w^k)-yw^m,qquad yz-... ,qquad xz-...`. Both occurrences
   of `qquad` need their backslash. The disk section has the analogous
   `S^7,qquad` typo, already reported separately.

2. **A harmless zero-subspace convention should be explicit.** In the
   arithmetic bar-resolution proof, the function `h_S` is written as a
   minimum over a basis of `S`. This is undefined when `S=0`. Either
   omit the zero subspace from this diagram (its coefficient summand is
   zero), or say that `h_0=+infinity`. This avoids a literal edge case in
   the statement being estimated.

3. **All requested comparison additions are now made.** The section
   explicitly computes the radial contact Hamiltonian `t`, defines an
   exact Lagrangian, a stop, Weinstein geometry, stable polarization and
   categorical compactness, and explains the leading coherent symbol.
   Repeated CE definitions were removed. It uses the ordinary spin
   normalization and says “square root of the canonical Jacobian,”
   rather than “positive square root.” The grammar collision in the
   GPS paragraph is fixed. The reader should see these revised contents
   in the flattened draft, rather than an earlier cached version.

4. **Keep the already requested hypothesis corrections visible.** The
   second review records the connected trivializing-cover issue for
   `M_0`, the ramification-index correction `s^e=t`, and the difference
   between a reduced spectral support and generic multiplicity one.
   These are corrections to the mathematical formulation, unlike the
   optional definitions below. Its hard-coded `section 2` reference
   should also be replaced by a label. The intended field scope in the
   disk and comparison consequences is `p>3`.

## Geometry: the most valuable short additions

5. **Explain minimal embedding before using it.** Immediately before
   or after Lemma `geom:ci`, say that the embedding dimension is
   `dim_C(m_R/m_R^2)`, and that a minimal embedding has this many ambient
   coordinates. The equivalence between this intrinsic vector space and
   the ambient cotangent space is used in each of the next three
   arguments. Also recall, at the first use of “Gorenstein,” that for
   this Cohen--Macaulay normal surface it means that the canonical
   module is free of rank one. The proof later needs exactly this
   interpretation.

6. **Make the two uses of normality in the primitive argument explicit.**
   The current proof is brief and complete, but the transition after it
   would read more smoothly as “After shrinking, the singular locus of
   a normal surface germ is just the origin. Hence its local flow fixes
   the origin.” Also expand “simple normal crossing divisor” once as
   smooth exceptional curves meeting transversely, with no three
   through one point. These clauses explain why the topology in the
   preceding paragraph is the topology of a finite union of curves.

7. **Unpack the Pfaffian weight argument.** Just before the first use of
   “Pfaffian,” identify it as the coefficient of `Omega wedge Omega` in
   the coordinate volume form, up to a nonzero constant. One sentence
   then suffices: the lower-weight constant terms vanish, so a nonzero
   product of constant terms of total weight `W` can only pair weight
   `W/2` with itself. This makes the conclusion that `Omega_k` is
   symplectic immediate to a reader unfamiliar with skew matrices.

8. **Describe what the second Moser change preserves.** The first
   Moser flow preserves `Y`, whereas the second flow is only said to
   commute with the grading. Add: “It may move `Y`, but its image is
   still weighted homogeneous because the coordinate change commutes
   with the grading action.” This is the precise property needed in
   Proposition `geom:homogeneous`, and prevents a reader from trying to
   prove the second primitive vanishes on `Y`.

9. **Explain the extreme graded pieces in the Hilbert--Burch argument.**
   After dualizing the displayed resolution, one sentence should say
   that generators of least ideal degree and generators of least
   canonical degree have no relations in those degrees: every entry in
   the minimal resolution has positive degree. This explains both
   `dim I_s=u` and `dim(omega_R)_{-a}=v`; otherwise the three identities
   in that sentence appear as unexplained shift bookkeeping.

10. **Separate two reasons why the contraction degree is positive.**
    At `geom:bilinear`, add “A negative degree is impossible because the
    contraction is nonzero and the grading is positive.” The existing
    paragraph then rules out degree zero by freeness of the canonical
    module. This small addition closes the apparent logical jump from
    treating `e=0` to asserting `e>0`. It is not a new mathematical
    argument.

11. **Tell the reader what happens on the maximal-weight subspace.**
    Before introducing `H`, remind the reader that a polynomial of
    weight at most `w_max` can restrict nontrivially to `H` only in
    weight exactly `w_max`, when it is linear. This is the reason only
    the indicated matrix corner survives. The short `m=2` plane
    argument is substantially clearer than a further row-by-row
    classification; retain it.

12. **The Cohen--Macaulay claim for the first two tangent cones can be
    dropped or justified.** Their reducedness, pure dimension and
    multiplicity are visible from the union-of-planes descriptions.
    Cohen--Macaulayness of a connected Stanley--Reisner path is less
    immediate to a graduate reader, and is not needed in the following
    kernel argument. The simplest edit is to remove “Cohen--Macaulay”
    from the list of properties claimed for all three ideals. If it is
    retained, add a small Hilbert--Burch matrix or identify the standard
    fact being used. The essential pure/reduced/multiplicity argument
    remains unchanged.

13. **Explain the two normal-cone assertions at the end.** Add that a
    normal surface cone is smooth away from its vertex after shrinking,
    so its projective curve is smooth; and normality of its standard
    graded coordinate ring gives projective normality. The subsequent
    genus-zero argument using the resolution and the complete degree
    three linear series is concise and transparent. It avoids a new
    classification theorem for Legendrian curves.

## Cross-subject readability

14. **The disk section needs a short analytic vocabulary paragraph.**
    Before the first assertion that a disk is regular, define:
    regularity means surjectivity of the linearized Cauchy--Riemann
    operator; its Fredholm index is kernel dimension minus cokernel
    dimension; a rigid disk is isolated after the prescribed
    reparametrizations; and its orientation is determined by the line
    `det(kernel) tensor det(cokernel)^(-1)`. These definitions explain
    the roles of “regular,” “rigid,” “index,” and “determinant line” in
    the perturbation proof without adding technical analysis. When
    defining the Maslov index, say that a trivialization over the disk
    turns the boundary tangent spaces into the loop whose determinant
    is being measured.

15. **Explain extension of the local perturbation off the swept set.**
    In the disk section, the swept interior `N x (0,1/4)` has positive
    codimension in `S^7`. The instruction to choose a function there
    should say that it is extended in normal directions using a cutoff.
    This clarifies how it becomes the ambient contact-form perturbation
    used in the operator calculation.

16. **Use exact labels rather than section numbers for bridges.** The
    comparison is meant to use the arithmetic Legendrian graph after
    setting `tau=1`, the ordinary CE algebra from the disk section, and
    the numerical modules `M_j`. Those label references are present.
    Keep the one-sentence explanations at each bridge; they carry more
    information for the intended reader than extra citations would.

17. **Do not add more independent notation to the flattened version.**
    The same objects acquire geometric, arithmetic, and coherent names
    for good reasons, but the reader benefits from one explicit chain:
    the actual sheaf `P` gives a microsheaf on the contact lift; its
    spin-normalized microstalk line is `L_k`; applying the character
    gives `ell`; the coherent line is `S tensor ell`; its reflexive
    extension is `M_chi`. The front matter and comparison already state
    most of this. A single displayed chain near the three-step roadmap
    would be more useful than repeating the definitions in every
    section, if the integrated draft still feels difficult to navigate.

The new geometry proof supplies its main intermediate theorems before
using them, and the arithmetic and comparison sections now state the
precise objects that cross categorical boundaries. The remaining
suggestions above target first-use terminology and two short graded
algebra calculations; they do not call for enlarging the proof with a
general introduction to microlocal sheaf theory or Floer theory.

## Recheck of the assembled draft

I subsequently read `normal_spectral_surfaces.tex`, including the finite
jet appendix. The three literal `qquad` typos are corrected there, all
comparison revisions are present, and the numerical/arithmetic changes
reported by the parent have been integrated. In particular, the deck
character has separate notation, the duality exact sequence is written
out, the contactification chart is identified by `tau=1`, and the
limiting cone estimate is displayed. Points 1 and 4 above therefore
record earlier corrections, not outstanding defects in the assembled
version inspected.

The appendix gives the actual necessary jet equations, includes the
nonconstant coefficients and ideal multipliers in one linear system,
and explains why the parameter truncations cover the infinite families.
Its three remaining weighted arguments are stated separately. The
geometry proof invokes that appendix only after proving rationality
and multiplicity three, so there is no circular use of the cubic
classification in that step. The arithmetic use of a holomorphic
primitive comes after geometry; the disk module corollary is expressly
conditional on an algebra action; and the comparison supplies that
action before concluding the main theorem. These proof dependencies are
now explicit and in the correct order.

I found no new mathematical gap in this clarity pass. The outstanding
suggestions with the best ratio of explanatory value to length are
items 5, 7--10, and 14, together with the zero-subspace convention in
item 2. This statement is an exposition recheck, not an independent
recomputation of all twenty-nine appendix matrices.

## Disposition in the delivered exposition

The substantive corrections and terminology additions above were incorporated
in `normal_spectral_surfaces.tex`, together with the second reader's numerical
and arithmetic suggestions. The final source is a single self-contained TeX
file, including its bibliography and the finite linear-algebra appendix.

Validation: the 33-page PDF compiled with no LaTeX warnings, overfull boxes,
undefined references, or duplicate labels. All 33 final pages were rendered
and visually inspected. The delivered PDF is
`output/pdf/normal_spectral_surfaces.pdf`.
