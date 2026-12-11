# A disk-free prequantization lift and augmentation existence

September 2, 2026.

This note proves the unperturbed action argument and the finite-field
inverse-limit lemma, and separates the analytic bridges between them.
The calibrated rotated structure is only tame for the fixed contact
curvature.  The cited compactness theorem in §4 does not automatically
apply: the precise additional analytic step is recorded in §7.
No completed CE augmentation or global quantization is claimed here.

## 1. Geometric setting

Write \(B=T^*M\), \(V=B\times\mathbb R/\mathbb Z\), and
\[
 \alpha^\circ=ds+\ell,\qquad \omega=d\alpha^\circ=d\ell.
\]
The sign of the compatible almost complex structure is chosen for this
\(\omega\).  Let \(L\subset B\) be a compact embedded Lagrangian, with
\(\ell|_L=df\) for a circle-valued function \(f\), and let
\(\Lambda=\{(y,-f(y)):y\in L\}\). Reversing \(s\) gives the
\(ds-\ell\) convention. Assume that a tame \(J_B\) has no
nonconstant disks with boundary on \(L\).  In our holomorphic spectral
application this is the calibrated generic-angle structure.

Use the cylindrical lift \(J^\circ\) for which \(B\)-projection is
pseudoholomorphic.  We also use the audited radial exhaustion from
[calibrated_rotation_with_radial_barrier.md](calibrated_rotation_with_radial_barrier.md):
outside a compact set, a proper function \(\rho\) on \(B\) is
\(J_B\)-plurisubharmonic.  All auxiliary perturbations below have compact
support in a fixed \(\rho\)-sublevel.

Every positive \(\alpha^\circ\)-Reeb chord of \(\Lambda\) has an integer
length \(n\geq1\), and its two endpoints project to the same point of \(L\).
The length-\(n\) Morse--Bott family is a copy of \(L\).

## 2. There are no one-positive, zero-negative buildings

For a punctured \(J^\circ\)-disk \(u\), Stokes' formula gives
\[
 \sum_{\text{positive }c}\ell(c)
   -\sum_{\text{negative }c}\ell(c)
       =\int(\pi u)^*\omega.                                      \tag{1}
\]
This is the angle-change formula [BCSW II, equation (14), preceding
Theorem 2.9](https://arxiv.org/html/2401.13021).
All projection punctures are removable: the asymptotic Reeb chords are
vertical, their endpoints agree in \(L\), and the projection has finite
energy.  Thus the projected disk extends to a disk on \(L\).  It is
constant by hypothesis, so the right side of (1) is zero.

In particular a disk with exactly one positive chord and no negative
chords cannot exist.  This proves the proposed logarithm argument without
having to choose a vertical logarithm.

The conclusion also holds for a finite Morse--Bott cascade or broken
building with that external puncture data.  Apply (1) to every surface
component and add.  Internal chord actions cancel.  A gradient edge lies
in one fixed-length chord family, so its two endpoint actions agree.
Ordinary boundary nodes and Morse edges on \(\Lambda\) have action zero.
Projected sphere components are constant because \(B\) is exact.  The
result would be
\[
                      \ell(c_{\mathrm{external}})=0,
\]
which is impossible.  Inserting constant ghost disks does not change
this calculation.  It therefore rules out a constant-cascade contribution
to the zero-length word, rather than only ruling out smooth disks.

Constant vertical disks with several punctures are not excluded and
should not be discarded.  Their positive and negative lengths balance.
BCSW II, Proposition 2.17, identifies the elementary rigid vertical
disk with chord concatenation; it has nonempty negative output.

The based-loop coefficient algebra has its usual trivial-module
augmentation: every loop zero-simplex maps to \(1\), and positive chains
map to zero.  No disk in §2 can contribute a chord-free term to which
this augmentation would assign a nonzero value.

For the additional classical Morse generators in BCSW's model,
[BCSW II, Lemma 3.21](https://arxiv.org/html/2401.13021)
says that the differential is the Morse boundary plus words of length
at least two.  Sending these generators to zero is therefore compatible
with the differential as well.

## 3. Closed Reeb orbits and the noncompact base

Closed vertical Reeb orbits have nonzero winding in the \(s\)-circle.
They are not contractible in \(V\), and none bounds a holomorphic plane.
This persists for suitable compactly supported contact perturbations.
Indeed, for
\[
                       \alpha=f\alpha^\circ
\]
and the fiberwise Euler field \(Z=p\partial_p\), direct solution of the
Reeb equations gives
\[
                    ds(R_\alpha)=\frac{f+Zf}{f^2}.                 \tag{2}
\]
Choose \(3/4<f<5/4\) and \(|Zf|<1/4\).  Then \(ds(R_\alpha)>0\), so
every closed Reeb orbit has strictly positive circle degree.

There is a simple uniform no-escape arrangement.  Take \(f-1\) and the
almost-complex perturbation to be supported in \(\{\rho<R_0\}\);
outside that set use exactly \((\alpha^\circ,J^\circ)\).
The base projection of the Reeb vector field is zero outside this
compact set.  Its flow starting over \(\Lambda\) cannot exit the support
region in finite time, by uniqueness of the ordinary differential
equation.  Thus all relevant asymptotic chords stay in one compact set.

For an individual punctured disk the base projection extends
continuously to the boundary intervals in the real blow-up at its
punctures, by the prescribed chord asymptotics.  Consequently
\(\rho\circ\pi u\) attains a finite maximum.  Above \(R_0\) it is
subharmonic, since the data there are the unperturbed lifted data.
The maximum principle bounds it by a fixed sublevel containing
\(\Lambda\) and the perturbation support.  This bound is independent of
the small perturbation parameter and of the curve.

One may therefore perform the finite-action construction in a compact
contact region with pseudoconvex boundary.  Only Reeb chords there need
to be nondegenerate.  Unused closed vertical orbits outside that region
need not be made nondegenerate: they cannot occur in the disk moduli
under discussion.  This local formulation avoids pretending that a
compactly supported perturbation makes every closed orbit of the
noncompact \(V\) nondegenerate.

For the compatible case of the pertinent analytic framework, see
[BEHWZ, Theorem 11.1, §11.2 Theorem 11.4, and §11.3](https://arxiv.org/pdf/math/0308183):
pseudoconvex confinement, degeneration to Morse--Bott data, and relative
Legendrian boundary conditions.  The no-plane condition is stronger
than the condition used to omit interior orbit punctures in
[KPS, Remark 5.1](https://arxiv.org/html/2406.08852v3).

## 4. The analytic bridge to cutoff augmentations

**Analytic input required in this section.** A relative Morse--Bott
compactness and ordinary CE regularization theorem must apply to
the chosen degenerating structures.  The usual compatible framework
is the natural source of these facts, but does not apply verbatim
to the calibrated tame lift; see §7.

Fix \(A<\infty\).  Choose ordinary chord-generic contact data
\((\alpha_\delta,J_\delta)\) converging to
\((\alpha^\circ,J^\circ)\), with the support and bounds of §3.
The perturbations can be chosen so that below \(A\) the chords are the
Morse perturbations of the finitely many integer-length families.
Additional generic perturbations of the almost complex structure may
tend to zero faster than the contact perturbation.

**Consequence of that analytic input.** For all sufficiently small
\(\delta\), there is no disk of
positive action below \(A\), with one positive chord and no negative
chords.

Otherwise choose such disks for \(\delta_j\to0\).  Their Hofer energies
are bounded by the positive action, the preceding maximum principle
confines them uniformly, and relative Morse--Bott compactness gives a
stable generalized building.  The positive chords converge, after a
subsequence, to an integer-length chord of positive length; in
particular the positive action cannot tend to zero.  The limiting
building is precisely one of the impossible buildings in §2.

This uses compactness only.  It does not require a gluing theorem
identifying every perturbed rigid disk with a Morse--Bott cascade.
Within the ordinary CE construction, the sub-DGA generated by chords
of action below \(A\) consequently admits the augmentation which is
zero on chords and trivial on based-loop coefficients.

The claim concerns actual empty moduli spaces.  Coherent
regularization can be chosen small enough on a fixed action window
to preserve this emptiness; it is not an assertion obtained by
cancelling virtual counts.

## 5. From varying cutoff models to a fixed ordinary DGA

Here is a separate algebraic step which avoids assuming that the
smallness bound on \(\delta\) works at all actions simultaneously.
Fix one chord-generic contact form \(\alpha_*=f_*\alpha^\circ\)
with the bounds and support of §3 and its ordinary CE algebra
\(\mathcal A_*\).  Write \(\mathcal A_*^{<L}\) for the sub-DGA
generated by chords of action below \(L\).

There are finitely many such chords: the Reeb flow of the compact
\(\Lambda\) over a compact time interval has compact image, there is
a positive minimum chord length, and the chords are nondegenerate.
After fixing the trivial augmentation on based-loop coefficients,
augmentations of \(\mathcal A_*^{<L}\) into \(k=\mathbb F_2\) form a
finite set.

Choose a constant \(C>0\), independent of \(\delta\), such that
\[
                         Cf_*>f_\delta.
\]
The region in the symplectization between the two contact graphs
\[
          r=\log f_\delta,\qquad r=\log(Cf_*)
\]
is an exact contact-form cobordism.  Its intersection with
\(\mathbb R\times\Lambda\) is the exact trivial cylinder, because
the Liouville form restricts to zero.  The ordinary exact-cobordism
construction gives
\[
       \mathcal A(C\alpha_*)\longrightarrow\mathcal A(\alpha_\delta).
                                                                    \tag{3}
\]
It restricts to the identity on the based-loop coefficient algebra.
Stokes' formula bounds the total output action in (3) by the input
action, so a chord of \(\alpha_*\)-action below \(L\) has outputs of
\(\alpha_\delta\)-action below \(CL\).

Choose \(\delta\) using §4 with cutoff \(CL\).  Compose (3) with the
zero augmentation there, identifying the generators for
\(C\alpha_*\) and \(\alpha_*\).  This supplies an augmentation of
\(\mathcal A_*^{<L}\) whose based-loop restriction is trivial.
It need not be zero on the fixed \(\alpha_*\)-chords.

Let \(L_j\to\infty\) avoid the action spectrum.  Each finite set
\[
 S_j=\operatorname{Aug}_{\mathrm{triv}}\bigl(
                   \mathcal A_*^{<L_j},\mathbb F_2\bigr)
\]
is nonempty.  Restriction gives maps \(S_{j+1}\to S_j\).
These maps need not be surjective.  The tree of all finite compatible
strings has finite branching and arbitrarily large depth, so it has
an infinite branch.  The resulting compatible augmentations define
\[
                  \mathcal A_*\longrightarrow\mathbb F_2.           \tag{4}
\]
Every generator and every differential equation occurs at some
finite cutoff, which proves that (4) is an actual DGA augmentation.
For disconnected \(\Lambda\), use a rank-one module on each
component and the same finite matrix-valued argument.

The analytic inputs in this step are the ordinary
exact-cobordism CE map and its action bound, not a curved
\(A_\infty\) equivalence.  The underlying exact-cobordism
framework over \(\mathbb F_2\), including energy and good-end
compactness, is developed in
[Ekholm, JEMS 10 (2008), Appendix B](https://ems.press/content/serial-article-files/31638).
The based-loop version is the CE construction used in
[Ekholm--Lekili, §3.2](https://arxiv.org/html/1701.01284)
and in KPS Proposition 5.9.

## 6. What this does and does not use

The source geometric statement is the absence of ordinary disks on
\(L\), rather than merely the existence of a nonzero bounding cochain.
The action argument then excludes every constant-word contact disk
and cascade in the unperturbed model. With the additional analytic
input in §4, fixed-action compactness and exact cobordism maps would
pass this exclusion to an ordinary CE augmentation. Finite-field
compactness removes the all-action uniform-smallness problem.

Under the analytic scope of §4, this supplies the rank-one module on
the contact side using the ordinary holomorphic-curve framework.
It does not give an explicit
constructible gluing of the Milnor lattice models.  Passing from
this module to a sheaf still uses the CE/partially-wrapped/sheaf
correspondence; it is a bypass of KPS Proposition 5.12, not a
construction avoiding holomorphic curves.

BCSW's results should not be misquoted as the missing comparison:
[BCSW II, Remark 4.34](https://arxiv.org/html/2401.13021)
explicitly leaves comparison with the generic-contact-form CE
complex outside that paper's scope.  The finite-action argument
above is designed not to require that comparison.

## 7. The exact remaining analytic interface

The linear algebra and radial homogeneity in
[calibrated_rotation_with_radial_barrier.md](calibrated_rotation_with_radial_barrier.md)
check directly.  With \(\Omega=d\lambda_{\mathbb C}\), the constructed
\(J_\theta\) satisfies
\[
 \begin{split}
 d^c_{J_\theta}r
     &:=-dr\circ J_\theta
       =\operatorname{Re}(e^{-i\theta}\lambda_{\mathbb C}),\\
 dd^c_{J_\theta}r
     &=\omega_\theta:=\operatorname{Re}(e^{-i\theta}\Omega),\\
 \omega_\theta(v,J_\theta v)&=g(v,v),\\
 \operatorname{Re}\Omega(v,J_\theta v)&=\cos\theta\,g(v,v).
 \end{split}                                                       \tag{5}
\]
Thus the radial barrier in §3 holds, and \(J_\theta\) is tame for
the fixed \(\omega=\operatorname{Re}\Omega\) when
\(\cos\theta>0\).  It is compatible with \(\omega_\theta\);
in general it is **not compatible with \(\omega\)**.

This distinction matters for the cited punctured-curve analysis.
BEHWZ §2.2 defines an adjusted cylindrical structure by compatibility
on the contact distribution.  Compatible structures cannot converge
to an incompatible \(J_\theta\).  Moreover, compatibility with the
auxiliary \(\pi^*\omega_\theta\) at \(\delta=0\) does not immediately
repair §4: after a generic contact-form perturbation, the perturbed
Reeb field need not lie in the kernel of this auxiliary two-form.

This is not just a terminological difference in the sources.
[Wendl's SFT lectures, footnote to Definition 6.18](https://www.mathematik.hu-berlin.de/~wendl/Sommer2020/SFT/lecturenotes.pdf)
points out the role of compatibility in making the asymptotic
operators symmetric.  The proof of Theorem 4.5 in
[Charest--Woodward, *Fukaya algebras and the minimal model program*](https://sites.math.rutgers.edu/~ctw/rflips.pdf)
also records the missing general tame asymptotic statement and uses
a relative-divisor compactification in its particular setting.

One possible specialized repair would define the circle-invariant
Morse--Bott disk model using ordinary projected disks in \(B\),
their vertical lifts, and Morse trajectories.  The unperturbed
lift extends over the zero and infinity divisors in the associated
\(\mathbb P^1\)-bundle.  One would then need a coherent continuation
of this model through tame base structures to an \(\omega\)-compatible
base structure, followed by the compatible Morse--Bott-to-generic
comparison.  Ordinary disk compactness and the vertical lift formula
are promising ingredients, but the coherent model and comparison
are additional work; neither the action calculation nor the finite
augmentation-set argument supplies them.

Accordingly the verified conclusions are: no one-positive/no-negative
unperturbed disks or cascades, a fixed radial barrier, and a complete
finite-cutoff-to-full algebraic argument once actual cutoff
augmentations of one ordinary DGA have been supplied.
Obtaining those cutoff augmentations from the calibrated tame lift
still requires the analytic bridge just specified.
