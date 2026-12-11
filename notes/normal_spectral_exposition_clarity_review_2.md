# Graduate-reader clarity review, second reader

September 4, 2026.

Reviewed the front matter, numerical section, arithmetic section, and
comparison section. This is a review of the exposition as it currently
stands, rather than a new audit of every cited theorem. Line numbers refer
to the separate section files and may shift during integration. No section
was edited during this review.

## Corrections and hypothesis alignment

1. **The trivializing cover is not smooth for the trivial class.**
   In `exposition_numerical_section.tex`, the remark after `num:half`
   (currently lines 359--364) says that the cyclic trivializing cover of
   every `M_j` is smooth. Under the convention of taking the connected
   cover determined by the character, the cover for `M_0` is `Y_0` itself.
   It is singular but rational. The conclusion about geometric genus is
   unchanged. Suggested replacement: “For `j=1,2` the connected cover is
   `C^2`; for `j=0` it is the rational singularity `Y_0`. Thus the relevant
   geometric genera are zero in all three cases.”

2. **Replace the hard-coded section number.** The same remark refers to
   the finite-order formula “of §2”, but that section is not §2 in the
   integrated outline. Add a label to the finite-monodromy section and
   use it here. Its present heading has no label.

3. **Align generic multiplicity hypotheses.** The introduction says that
   the component under consideration has generic multiplicity one; the
   arithmetic section, lines 54--57, assumes that all generic spectral
   multiplicities are one. If the theorem is meant to require only the
   chosen component, say so in the arithmetic setup and explain that the
   other blocks are discarded before using rank one. Otherwise strengthen
   the introductory assumption to match the actual proposition. Also
   distinguish a reduced *spectral cycle* from a reduced underlying
   *surface*: the latter does not by itself exclude repeated weights.

4. **The cyclic-cover local model needs its ramification index.** At
   numerical lines 170--171, `s^m=t` need not describe the generic point
   of every exceptional component: the local ramification index can be
   a proper divisor `e` of the global monodromy order `m`. Use
   `s^e=t`, with `e alpha_i` integral, and take the `m`-th power afterwards.
   The displayed line-bundle formula stays the same. At a crossing one
   uses the corresponding two-variable toric normalization; it need not
   be written out to justify the codimension-one divisor computation.

5. **Remove the unexplained word “positive” for a complex square root.**
   Front lines 115--117 and the comparison's half-form paragraph speak
   of the “positive square root” of canonical forms. There is no
   positivity notion for an abstract complex line bundle. Say “the
   square root `S` with its identification `S^2 = omega_U`”. If the word
   indicates the canonical rather than inverse-canonical convention,
   explain that convention explicitly. It should not sound like an
   additional analytic choice of a positive branch.

## The numerical and intrinsic-genus discussion

6. **Tell the reader which line has finite monodromy before constructing
   its cover.** The finite-monodromy section starts with the “entire line”
   `L_U`, whereas the introduction started with the coefficient local
   system `L_k`. Add at its start: “In the application this line is
   `S tensor (L_chi tensor O_U)`, not just its coefficient factor. We will
   verify its finite monodromy locally after identifying the cubic.”
   The concluding cubic remark makes the local/global distinction, but
   that clarification arrives too late for a first reader.

7. **Separate the two uses of chi.** In the main theorem `chi` is a
   character of `k^times`; in the finite-cover section it is a deck
   character of `G`. This is not a mathematical problem, but it makes
   the bridge to the genus formula hard to follow. Renaming the deck
   character `eta`, or explicitly noting this temporary reuse, would
   prevent a reader from trying to identify two different groups.

8. **Expand the intrinsic-genus remark by its exact sequence.** The
   remark at numerical lines 235--259 is correct in its intended
   interpretation but asks the reader to supply its most informative
   step. First identify `omega_W` as the reflexive extension of
   holomorphic two-forms from the smooth locus. Then, with
   `Q=R^1 h_* O_{hat W}`, state the equivariant short exact sequence

   ```tex
   0\longrightarrow h_*\omega_{\widehat W}
   \longrightarrow\omega_W
   \longrightarrow Q^\vee\longrightarrow0.
   ```

   Here `Q^vee` is the dual finite-length module supplied by local
   duality; on its finite-dimensional complex representation it is the
   contragredient dual. Explain in one sentence that the quotient
   measures two-forms holomorphic on the punctured surface which fail
   to become holomorphic on a resolution. Then the inverse-character
   formula is immediate. Cite local duality/GR vanishing precisely or
   display the triangle obtained by dualizing
   `O_W -> Rh_*O_hatW -> Q[-1]`. This makes the requested intrinsic
   interpretation considerably more concrete.

9. **Give two short local calculations in the proof of the local/global
   formula.** The graduate algebraic-geometer reader will know GRR,
   but currently has to reconstruct two special identities:

   * For the blowup, display
     `0 -> beta^* Omega_Z -> Omega_Z' -> O_B(-2) -> 0` and explain
     that duality gives the tangent contribution `-O_B(1)`. This
     proves the claimed difference of derivative complexes directly.
   * For codimension-one cancellation, give the Smith form of `dg`
     over the generic DVR, with entries `t^a,t^b` in an isotropic
     summand. Both cohomology modules then have length `a+b`.

   These additions explain the otherwise surprising constants `3`
   and `1/24` without changing the scope of the proof.

10. **Define the remaining specialized numerical language once.** The
    “full pullback on a resolution principalizing M” at numerical
    lines 43--44 can be replaced by the line bundle obtained from
    `mu^*M` after removing torsion on a resolution where it is
    invertible. Explain that `len_y` is length over `O_{Y,y}` and
    `chi` for sheaves supported on the exceptional curves is the
    alternating sum of their coherent cohomology dimensions. The
    negative intersection matrix also merits the one-line meaning of
    “rational exceptional divisor”: a rational linear combination of
    the curves over that point.

## The arithmetic construction

11. **The building is piecewise Euclidean, not globally Euclidean.**
    Arithmetic lines 31--35 call its metric Euclidean. Say that its
    apartments are Euclidean and that the whole building has its
    nonpositively curved piecewise Euclidean metric.

12. **Give a rank-one norm-filtration example.** Immediately after
    constructing `P`, take `V=K` and `nu_x(1)=a(x)`. Between adjacent
    lattices the quotient is extension by zero of `k` from
    `{t<a(x)}`. Its only nonzero conormal points in the direction
    `dt-da`. This example explains simultaneously the strict
    inequality, the sign of the lift, the finite-field coefficient,
    and what the later Lipschitz estimate is generalizing.

13. **Unpack the derivative flat and the fixed flags.** The derivative
    flat `F_0` and “opposite partial flags” are introduced at arithmetic
    lines 169--203 too tersely for a reader who has only just met a
    building. Say that `F_0` is the Euclidean factor carrying the
    first-order part of the map at the point. For a generic direction
    in it, ordering its distinct weights gives one filtration, and
    the opposite direction gives the reverse filtration; intersecting
    them isolates the fixed weight spaces. Define “active block” as
    one whose lattice filtration jumps at the chosen height. This
    supplies the linear-algebra content of the lemma before the
    assertion about all nearby norms.

14. **Explain the phase and the contactification quotient.** In
    arithmetic lines 231--258, say explicitly that the “phase” is the
    real height modulo the valuation period `1`, not a new complex
    phase or a monodromy character. More importantly, identify the
    positive cotangent cone `tau>0` modulo positive rescaling with
    the contactification, by setting `tau=1`. Thus the microsheaf on
    `Lambda^+_{Y_0}` is exactly the object viewed on the Legendrian
    graph in contactification used in the next section. This is the
    principal missing explanatory bridge between the actual sheaf
    on `B_R x R` and the contact-geometric object.

15. **Define subanalytic at its first essential use.** Real
    constructibility and the microsupport criterion are reasonably
    stated, but “subanalytic” is still undefined. A short reminder
    that these sets are locally projections of relatively compact
    real-analytic inequalities is sufficient. Explain that the
    holomorphic finite spectral parametrization and the holomorphic
    primitive give this property here, while it is not assumed for
    the original harmonic map.

16. **Mark the key limiting argument explicitly.** In the proof of
    `arith:clean-germ`, write the elementary limit
    `|xi - tau da_beta| <= L_epsilon tau`, with
    `L_epsilon -> 0`. This makes visible why no extra cotangent
    directions survive at the singular point. The current prose
    says to intersect cones but does not display the moving flat
    contribution, which is the main point of the construction.

## The comparison section

17. **Give the Hamiltonian calculation behind radial constancy.** The
    proof of `comp:radial` says that support preservation forces the
    cotangent coordinate in the isotopy parameter to vanish. Add the
    direct reason here: the contact Hamiltonian of the dilation is
    `(dt-Re lambda)(E/2+t partial_t)=t`, and is zero on `C x {0}`.
    The suspended microsupport's parameter covector is its negative.
    This makes the use of the conicity theorem verifiable, rather
    than a general-sounding assertion about every support-preserving
    motion.

18. **Define the three category-theoretic qualifiers used in applying
    GPS.** Before or inside `comp:action`, explain:

    * In this example “Weinstein” is supplied by the radial Liouville
      field and the function `|z|^2`; its ordinary core is the origin.
    * A stable polarization is a choice of Lagrangian subbundle after
      adding trivial symplectic directions; the constant tangent
      bundle here supplies it.
    * “Compact microsheaf” is categorical compactness, meaning that
      `RHom` out of it commutes with filtered colimits. It does not
      mean compactly supported ordinary sheaf.

    Then explain that a compact microstalk corepresentative acts on
    all objects in the ambient category, so the sentence “whether or
    not F is compact” follows. This is likely the hardest otherwise
    undefined terminology in the comparison.

19. **Avoid making the reader learn CE twice.** The disk section
    already defines Reeb chords, based-loop chains, the group ring,
    the homological grading, and CE. The first half of
    `comp:algebra-subsection` repeats almost all of it. Retain the
    notation identification `A=...` and the coefficient map, and
    refer to `disk:section` for the definitions. The new content here
    is the action and path compatibility; let it begin sooner.

20. **Half-form symbols need one explanatory sentence.** The claim
    about “symbols of simple microlocal generators” is otherwise the
    first appearance of that language. Explain that the symbol is
    the leading coherent line obtained from a filtered quantization,
    and that its transition functions include the square root of the
    canonical Jacobian. This is exactly why the coefficient line is
    multiplied by `S` before computing the coherent defect. The
    reader need not reconstruct the microdifferential theory, but
    should know what mathematical object the comparison refers to.

## Small integration checks

* My disk section already has `disk:section`.
* Its citation for the based-loop construction should be `ELDuality`,
  not `EkholmSurgery`, if the intended source is arXiv:1701.01284.
* Its swept-segment display currently contains `S^7,qquad`; add the
  missing backslash. This compiles but incorrectly prints letters.
* Align the field hypotheses in the disk and comparison corollaries;
  the intended application `p>3` is enough. The integral-count remark
  should not seem to extend a categorical comparison to a field not
  covered by its hypotheses.

The three most valuable explanatory additions are the rank-one
filtration example, the `tau=1` identification with contactification,
and the exact sequence in the intrinsic geometric-genus remark. They
turn the principal bridges between the four subjects into explicit
mathematical operations.
