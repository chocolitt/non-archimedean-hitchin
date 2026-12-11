# The integral half-form sign on a Puiseux normalization component

5 September 2026.

The exact comparison with raw quotient monodromy is
\[
                 \boxed{\ \rho_C=(-1)^{e_C-1}T_C^{\rm raw}\ },
 \tag{1}
\]
when the normalized microline is defined using the relative half-form
object extending over the smooth normalization disk. Here \(e_C\)
is the degree of that component over the base disk, not the degree
of an unnecessarily large common splitting cover. This is an integral
sign, so the same formula applies before and after reduction modulo two.

The extension convention matters. The square-root gerbe on the smooth
punctured locus alone does not choose a rank-one trivializing object.
Section 4 compares the normalization convention with extension of the
finite spectral dualizing line across a singular plane curve.

## 1. The two half-form objects being compared

Let \(\nu:\widetilde Y\to Y\) be the normalization of a local
spectral curve, and take one component, with coordinate \(w\),
on which
\[
                       \pi(w)=z=w^e.
 \tag{2}
\]
We work on its punctured disk, where it is a smooth spectral branch
and \(\pi\) is etale. For a generic divisorial surface germ, add
a parameter \(s\), with map \((w,s)\mapsto(w^e,s)\); every
calculation below is unchanged.

The relative canonical line on the punctured branch is
\[
 \mathscr L=\omega_{Y^{\rm reg}}\otimes\pi^*\omega_X^{-1}.
\]
It has an etale trivializing section \(\delta=\det(d\pi)\).
Under the identification with the normalization's relative canonical
line, put
\[
 \kappa=dw\otimes(dz)^{-1},\qquad
               \delta=e w^{e-1}\kappa.
 \tag{3}
\]
For the product bidisk, replace the numerator and denominator by
\(dw\wedge ds\) and \(dz\wedge ds\).

The **etale half-form object** is the trivial square root with
square section \(\delta\). The **normalization-extending
half-form object** is the square root with square section
\(\kappa\), extending over the normalization disk or bidisk.
Its isomorphism class as a square-root object extending there is
unique: that neighborhood is contractible. Changing its holomorphic
coordinate or a frame by a unit extending across the center does
not change the comparison sign.

The isomorphism torsor between the two square-root objects is
the torsor of square roots of
\[
                            J=e w^{e-1}.
 \tag{4}
\]
On one positive loop in \(w\), a local square root of \(J\)
returns multiplied by \((-1)^{e-1}\). Tensoring a local coefficient
with this sign torsor proves (1). The inverse torsor has the same
sign, so the direction of the Hom convention does not alter (1).

## 2. Why this is the microlocal comparison sign

Use the ordinary graph Morse generator on every etale spectral
chart as the calibration of the smooth microlocal descent functor.
Its coefficient is the raw subspace-to-quotient line: continuation
across an actual height crossing is the inclusion-projection map
or its inverse, with no additional sign. These are the explicit
maps fixed in
[the rank-two boundary note, Section 1](rank_two_gallery_fixed_boundary_monodromy.md).

Smooth microlocal descent describes the remaining integral twist
by relative oriented frames. Its fiber monodromy is the sign
character of the stable frame group; see
[Guillermou, Theorem 11.5 and Definition 11.8](https://arxiv.org/pdf/1212.5818).
For underlying real bundles of complex lines, a loop of complex
frame changes acts by the parity of its determinant winding.
Here the frame change from the normalization frame to the etale
projection frame is exactly (4). One full complex rotation lifts
to the nontrivial endpoint in the spin double cover, giving the
sign in (1). The extra real contact direction and any unchanged
\(s\)-direction have constant frames and contribute no sign.

Thus (1) is the change from the graph-calibrated raw coefficient
to the coefficient defined by the specified normalization-extending
relative half-form object. It is not an inference from equality
of two cohomology classes. The square-root torsor description
is also the explicit construction of
[Weinstein, Section 2 and Proposition 3.1](https://arxiv.org/pdf/math/0312274).
The complex Maslov grading fixes the degree convention; the sign
here is the remaining relative frame sign.

## 3. The rank-two primitive calculation

Consider
\[
 H_\pm=\pm z^{m/2},\qquad
 \xi_\pm=\pm\frac m2 z^{m/2-1},\qquad m\ge2.
 \tag{5}
\]
Its raw wall braid is \(\sigma_1^m\).

If \(m=2\ell\) is even, there are two normalization components,
each with \(e=1\). Formula (1) has sign \(+1\) on both.
Thus the normalized boundary monodromies are the raw units
\(T,T^{-1}\). The order of tangency of the two components does
not affect this normalization-extending sign.

If \(m\) is odd, there is one normalization component with
\[
       z=w^2,\qquad H=w^m,\qquad
                        \xi=\frac m2 w^{m-2}.
 \tag{6}
\]
It closes after two base turns. Literal quotient continuation
has \(T^{\rm raw}=-1\), independently of the actual line
gallery. Since \(J=2w\), the normalization-extending sign
is \(-1\), and
\[
                             \rho=(-1)(-1)=1.
 \tag{7}
\]
This holds for the smooth Airy case \(m=3\) and for all the
higher odd singular cases. In residue characteristic two,
\(\bar\rho=1\) has Teichmuller lift \(1\); its required
raw lift is nevertheless \(-1\), exactly the available raw
monodromy. There is no division by two in this coefficient
calculation: \(2w\) in (3) is a complex geometric Jacobian,
and the associated coefficient torsor has transition signs
\(\pm1\) defined over \(\mathbf Z\).

## 4. A different extension can give a different answer

On a punctured normalization component the half-form objects form
a torsor under \(H^1(\Delta^*,\mu_2)\). Replacing the chosen
square-root object by its nontrivial sign twist changes the
ordinary coefficient's monodromy by \(-1\). The underlying
\(H^2\) gerbe class does not distinguish these choices.

In (5), the finite spectral curve is
\[
                \xi^2=c^2z^{m-2},\qquad c=m/2.
\]
Its dualizing canonical line has generator
\(dz/(2\xi)\). This need not give the same extending
half-form object as the normalization's canonical line.

For odd \(m\), pulling this generator to (6) gives
\[
                 \frac{dz}{2\xi}=c^{-1}w^{3-m}dw.
 \tag{8}
\]
The exponent \(3-m\) is even, so this change of frame is a
square on the punctured component. The two half-form conventions
give the same sign \(-1\).

For \(m=2\ell\), each unramified component instead gives
\[
                \frac{dz}{2\xi}
                    =(\pm2c)^{-1}z^{1-\ell}dz.
 \tag{9}
\]
Consequently a half-form object extending with this dualizing
generator has comparison sign \((-1)^{\ell-1}\) on each
component, whereas the normalization-extending object has sign
\(+1\). At the node \(m=4\), these signs differ on both
components. This is a distinction between extensions of the
same line on the punctured smooth locus, not a contradiction
between the two gerbe classes there.

In particular the phrase "the half-form normalization" must
specify its square-root object. Formula (1) refers to the
normalization-extending object and makes no assertion of a
canonical global trivialization on \(Y^{\rm reg}\).

More generally, for a monic reduced plane spectral equation
\(F(z,\xi)=0\), the dualizing frame is \(dz/F_\xi\).
On a normalization component \(z=w^e\), it differs from
\(dw\) by \(e w^{e-1}/F_\xi(w)\). Thus its comparison sign is
\((-1)^{\operatorname{ord}_w F_\xi}\), whereas the
normalization-extending sign is \((-1)^{e-1}\). This formula
compares the specified extending objects on the punctured
component; it does not equate their extensions across the
singular point.

## 5. General cycles and the determinant equations

Let a full-flag gallery's strand permutation have cycles
\(C\), of lengths \(e_C\). These are the degrees of the
individual normalized spectral components over the punctured
base disk. Formula (1) applies to each cycle, regardless of
its Puiseux contact orders with the other cycles.

Restrict to a common flag-endomorphism idempotent summand
of dimension \(r_a\), with \(c_a\) cycles and \(\ell_a\)
same-summand crossings. Its raw quotient continuation obeys
\[
 \prod_{C\subset a}T_C^{\rm raw}=(-1)^{\ell_a}.
 \tag{10}
\]
Indeed an adjacent rank-one crossing has determinant one on
the ordered associated-graded space: in compatible determinant
coordinates its two nonzero entries are \(-D\) and \(D^{-1}\),
in an antidiagonal matrix. The determinant of the final
permutation matrix with cycle transports is
\(\operatorname{sgn}(\sigma_a)\prod_C T_C^{\rm raw}\).
Thus it equals one precisely as in (10). Also
\[
 \prod_{C\subset a}(-1)^{e_C-1}
       =(-1)^{r_a-c_a}
       =\operatorname{sgn}(\sigma_a)=(-1)^{\ell_a}.
 \tag{11}
\]
The normalized monodromies therefore satisfy
\(\prod_{C\subset a}\rho_C=1\).

Now let \(k\) be finite, put \(A=W(k)\), and write \([u]\)
for Teichmuller lifting. Set
\[
 \epsilon_C=(-1)^{e_C-1},\quad
 \rho_{0,C}=\bar\epsilon_C T_{0,C}^{\rm raw},\quad
                  t_C=\epsilon_C^{-1}[\rho_{0,C}].
 \tag{12}
\]
These units reduce to the prescribed raw units. Multiplicativity
of Teichmuller lifting and (10)--(11) give
\[
 \prod_{C\subset a}t_C
       =\left(\prod_{C\subset a}\epsilon_C\right)^{-1}
          \left[\prod_{C\subset a}\rho_{0,C}\right]
       =(-1)^{\ell_a}.
 \tag{13}
\]
Hence all determinant/sign equations for the raw targets hold
in every residue characteristic, including two.

**Prescribed-monodromy corollary.** Let a closed nonfolded full-flag
gallery over a finite field have positive word divisible by a full
twist. With the normalization-extending half-form convention of
Sections 1--2, it admits a lift over \(W(k)\) whose normalized
monodromy is exactly \([\rho_{0,C}]\) on every component.

Indeed, apply [the prescribed-raw-monodromy theorem, Section 6](closed_gallery_prescribed_monodromy_witt_lifts.md)
to the targets (12). Equation (13) verifies its determinant
condition on every actual common-idempotent summand, in every
residue characteristic. The resulting raw monodromy is \(t_C\),
so its normalized monodromy is
\(\epsilon_C t_C=[\rho_{0,C}]\). The same conclusion holds
under that theorem's weaker longest-segment rewriting hypothesis.

For the actual multiplicity-one Puiseux norm residues of
[the full-twist note](puiseux_full_twist_actual_norm_residue_lifts.md),
this lifts the prescribed full residual gallery and then its
ordinary sheaf with the unchanged strict heights. Coherent
transport gives the corresponding parameter-bidisk statement
under the analytic hypotheses of
[the prescribed-monodromy note, Section 9](closed_gallery_prescribed_monodromy_witt_lifts.md).
No prescribed higher-rank packet-monodromy theorem is inferred.

It concerns local monodromy about the normalization divisors.
It does not prescribe arbitrary additional loops, trivialize the
global half-form gerbe, or identify normalization-extending
half-forms with a different previously fixed extension convention.

## 6. A nodal characteristic-two example requiring ramification

Take the actual diagonal norm germ with primitive heights
\[
                         H_\pm=\pm z^2.
 \tag{14}
\]
It maps into one rank-two apartment. Over \(k=\mathbf F_2\),
its four strict-height sectors give the alternating gallery
\[
                 L_0=\langle e_1\rangle,\quad
                 L_1=\langle e_2\rangle,\quad
                 L_2=L_0,\quad L_3=L_1,\quad L_4=L_0.
 \tag{15}
\]
The spectral curve is the node \(\xi^2=4z^2\), with two
unramified normalization components. The normalization-extending
half-form signs are \(+1,+1\), and the constant alternating
lift realizes their normalized Teichmuller monodromies \(1,1\).

Now fix instead the half-form object extending with the spectral
dualizing generator \(dz/(2\xi)\). Section 4 gives its signs
\(-1,-1\). In characteristic two these reduce to \(+1,+1\),
so the normalized residual monodromies are again \(1,1\).
Prescribing their Teichmuller lifts \(1,1\) with this fixed
dualizing convention requires the raw targets
\[
                          T=T^{-1}=-1.
 \tag{16}
\]

Every lift of (15) over an unramified Witt DVR can, by changing
the ambient basis using its first two complementary lifted
lines, be written
\[
 v_0=(1,0),\quad v_1=(0,1),\quad
                v_2=(1,a),\quad v_3=(b,1),
                         \qquad a,b\in2W(k).
 \tag{17}
\]
The literal quotient formula is
\[
                              T=1-ab.
 \tag{18}
\]
Hence \(T\equiv1\pmod4\), whereas \(-1\not\equiv1\pmod4\).
The target (16) is impossible already over \(W(k)/4\), and
therefore impossible over the unramified Witt ring itself.

It is realized over the ramified DVR
\[
                  \mathcal O=\mathbf Z_2[\sqrt2],
                  \qquad\varpi=\sqrt2,
 \tag{19}
\]
by taking \(a=b=\varpi\) in (17). The four adjacent determinants
are \(1,-1,-1,-1\), all units, and
\(T=1-\varpi^2=-1\). Reduction modulo \(\varpi\) is exactly
(15). Both raw boundary units are \(-1\), so both normalized
units in the chosen dualizing convention are \(1\). Reversing
the loop orientation does not change this conclusion, because
\((-1)^{-1}=-1\).

Using these lifted lines with the original strict heights (14)
constructs a stalkwise free ordinary residue lift with the
prescribed reduction. The usual finite Morse-complex argument
preserves its clean microsupport. Thus this is an explicit local
example where ramification is necessary and sufficient for the
specified residual gallery, extension convention, and unit
targets. It is not a failure of characteristic-zero existence,
and no global arithmetic spectral counterexample is asserted.

The ramified lift mixes the two residual common-idempotent
summands: the lines \(\langle(1,\varpi)\rangle\) and
\(\langle(\varpi,1)\rangle\) are not preserved by the two
coordinate projections. The componentwise determinant equations
used in Section 5 are a sufficient criterion realized by a
decomposition-preserving lift. They are not a necessary condition
for all lifts that can mix residual summands. The example makes
this distinction concrete; it does not weaken the
normalization-extending corollary proved above.
