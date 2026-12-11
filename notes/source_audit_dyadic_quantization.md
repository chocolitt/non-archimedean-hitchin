# Primary-source audit of the dyadic quantization argument

August 29, 2026. This supplements, and narrows the scope of, the earlier audit.

**Superseded verdict:** the subsequent [localization proof audit](kps_localization_audit.md) identifies an actual gap in the formal argument used to prove KPS Proposition 5.12, with a countermodel. Thus the findings below about stated hypotheses remain relevant, but their lack of a detected hypothesis violation is no longer an adequate signoff. The general smooth dyadic argument is now explicitly conditional on the missing contact-geometric localization input.

## Verdict

The earlier response overstated both the completeness of its coefficient check and the case against an elementary proof. Neither overstatement is justified.

The audit has not found an explicit hypothesis of the discrete KPS theorem violated by the proposed application. It would therefore also be unjustified to announce a refutation, or to introduce an extra mathematical hypothesis solely because one of KPS's analytic precursors has a narrower coefficient scope. The correct distinction is between **using the comparison as an external theorem** and **independently establishing its analytic foundations**. The draft does the former, not the latter.

## 1. The precise use of KPS

[KPS v3](https://arxiv.org/html/2406.08852v3), Section 3.1 permits field coefficients. Definition 4.3 and Theorem 7.18 state no relative-spin requirement. Theorem 7.18 includes the discrete group `G = Z`; it is not merely an almost-category statement.

The application retains that discrete stage, passes through the finite-valued module comparison, and then realizes linking-disc values as actual sheaf microstalks. Preservation of the coefficient local system is an additional compatibility argument in the draft, not a consequence of an arbitrary abstract equivalence.

The source audit does not certify every underlying quilted analytic construction independently. It also does not establish that the stated theorem excludes `F2`.

## 2. The coefficient paragraph that was too strong

The draft previously argued that exactness excludes spheres and a distinguished output removes finite automorphisms of rooted discs, and concluded that all later comparisons therefore work over `F2` without relative-spin data. The conclusion does not follow from that observation alone.

[FOOO, Theorem 1.1 and Section 13.2](https://arxiv.org/abs/1105.5124) supplies the ordinary-disc mod-two theory and the componentwise-time continuation construction. This is relevant to constructing and transporting the bounding cochain. It does not by itself construct all the quilted moduli spaces, compatible perturbations, and gluing maps used by the comparison.

In particular, [Fukaya's 2025 correspondence paper, Definition 2.1, printed page 9](https://sigma-journal.com/2025/031/sigma25-031.pdf), explicitly uses real coefficients and a de Rham model for its geometric applications. No change-of-scalars argument turns such a real-coefficient construction into one over `F2`.

This identifies an overclaim in our verification, not a restriction proved for KPS's own theorem. The revised appendix invokes the latter directly and no longer claims that the rooted-disc check independently justifies every comparison.

## 3. A separate reference gap with a short repair

Guillermou's sign-cocycle calculation is relevant, but citing its ordinary stack formulation alone does not explain the enhanced, unbounded descent used in the argument. The needed repair is local.

On a small contractible Legendrian chart, choose a simple integral generator. Its microlocal endomorphism complex is `A` in degree zero, where `A = Z_2`; the local large category is `D(A)`. Coefficient-linear overlap equivalences are tensor products with invertible complexes. The grading removes shifts. Choosing bases leaves a triple-overlap cocycle in `A^*`. There are no higher automorphisms of the generator, so this cocycle determines the enhanced gluing. Apply coefficient extension to these same generators and comparisons.

This uses the generator cocycle computed in [Guillermou, Theorem 11.5, Definition 11.8, and Corollary 11.9](https://arxiv.org/abs/1212.5818). The large-category formulation is explained in [Jin–Treumann, Sections 1.8 and 2.1](https://arxiv.org/html/1704.04291). One must not replace global derived local systems by the derived category of ordinary local systems. The standalone TeX now includes this bridge.

## 4. What the formal argument actually requires

Let `k = F_2`, let `Q = P/2P`, and let `G` be the right adjoint of microlocalization `mu`. The lattice-sheaf comparisons supply

\[
Q\simeq G(k_S),\qquad
k_S[1]\longrightarrow\mu Q\longrightarrow k_S
\xrightarrow{\alpha}k_S[2],
\quad\alpha=c_1(\omega_{S/X})\bmod2.
\]

An actual ambient sheaf `F` with `mu F = k_S` supplies, by adjunction, a section of the counit. Under the comparison with the displayed triangle, its degree-zero map is an isomorphism, so the triangle splits and `alpha = 0`. This implication does not require any further Floer theory. It does require the actual coefficient action and the actual ambient object, not just an object of a local or quotient category.

Independent counterchecks of the coefficient calculation agree: the one-front circle model gives the split two-term reduction, while a nontrivial sign cocycle gives a nonsplit two-extension. Thus local splitting does not erase the obstruction globally.

## 5. What can be said about elementary proofs

Failure to find an elementary construction is not an argument that one is unavailable. The remaining simplification target is concrete: replace the global existence step for `F`, or prove the required parity directly.

For comparison, if `S` is globally the regular zero locus of a relative one-form on a smooth morphism `Y -> X` of relative dimension `m`, with `S -> X` finite, then adjunction gives

\[
\omega_{S/X}\simeq
\omega_{Y/X}|_S\otimes\det(\Omega^1_{Y/X}|_S)
\simeq(\omega_{Y/X}|_S)^{\otimes2}.
\]

This is an elementary sufficient condition. No such global presentation has been constructed for an arbitrary representation in the current argument. Local critical-locus presentations alone do not supply it.

The source re-audit therefore supports a narrower conclusion than the previous assurance: the formal reduction survives and there is no demonstrated misapplication of KPS's stated theorem, but the claimed independent analytic verification and the claim of unavoidable non-elementarity have been withdrawn.
