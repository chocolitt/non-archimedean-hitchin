# The diagonal residue of a labelled first-integer neutralization

September 2, 2026.

Genuine universal coefficients can be retained while correcting an
actual comparison atlas up to its first integer. At that integer,
however, the required angular side cochains have a concrete
diagonal component: they must already give a Čech primitive of the
diagonal obstruction. In the arithmetic specialization, this is a
primitive of \(c_1(\omega_{Y/X})\bmod2\).

This conclusion does not assume that the universal obstruction is
the scalar extension of the arithmetic one. It follows from the
actual microlocal residue and the signs of genuine period labels.

## 1. The labelled coefficient system

Let
\[
 \Gamma=\operatorname{Per}(\lambda_Y)+\mathbf Z,\qquad
 \Gamma_0=\ker(\operatorname{Re}:\Gamma\to\mathbf Z),
 \qquad A=k[\Gamma_0],\qquad
 \mathsf R=A[[T]],\quad k=\mathbf F_2.
 \tag{1}
\]
The circle monomial is \(T=e^1\). An element of \(\mathsf R\)
has only finitely many labels at each \(T\)-degree.
Specialization augments \(A\) and sends \(T\) to \(t\).
All comparisons below are formed before this specialization.

The [universal-label construction](universal_action_labels_for_local_comparisons.md)
gives actual labelled relative cochains for a specified master
phase, its whole admissible comparison domains, and their endpoint
homotopies. On a domain where the real-gain inequalities hold,
these give maps of the corresponding \(\mathsf R\)-lattices.
This is the comparison input used here; an arbitrary ordinary
matrix is not being assigned labels afterwards.

For clarity, the residual microlocal coefficient line can be
described explicitly. If
\(\nu(\gamma)=\operatorname{Re}\int_\gamma\lambda_Y\in\mathbf Z\),
its monodromy is
\[
 \gamma\longmapsto
 e^{\,P(\gamma)-\nu(\gamma)}\in A^\times.
 \tag{2}
\]
The integer phase change has been compensated by the circle
period. Denote this rank-one free \(A\)-local system by
\(\mathcal L\). Its endomorphism local system is canonically
\[
                      \mathcal End_A(\mathcal L)=A_Y.
 \tag{3}
\]
The residue argument below also applies to any supplied rank-one
free \(A\)-local system with its actual labelled cap comparisons.

Assume that actual local periodic lattices \(F_i\) and actual
comparisons \(g_{ij}\) have been supplied, with these microlocal
normalizations and with triple defects in \(1+I_\epsilon\),
for a uniform \(\epsilon>0\). Here
\[
 I_c(F_i)=
 \{M:M(F_i)_s\subset(F_i)_{s+c}\text{ for every }s\},
 \qquad I_1=T I_0.
 \tag{4}
\]
The condition is imposed on an entire base neighborhood.
In particular it is an actual sheaf condition, not just a
stalkwise inequality at the chosen center.

This assumption specifies precisely the initial comparison data.
The local master-phase formulas give such labelled maps whenever
their complete domains and boundary comparisons are available.
They do not by themselves assert that every differently centered
ancestor comparison has those domains.

## 2. Labels can be kept through the preinteger corrections

Under this supplied-atlas hypothesis, the correction up to
\(I_1\) can be performed over \(A\), without forgetting labels.
The [offinteger gain theorem](ordinary_gain_bands_away_from_integers.md)
and the preinteger endpoint theorem in
[the integer note](integer_diagonal_gain_layers.md)
have the same coefficient-linear proofs:
\[
 R\Gamma\bigl(X,(I_a/I_b)_{\mathrm{desc}}\bigr)=0,
                  \qquad 0<a<b\le1.
 \tag{5}
\]
As usual the width must be at most the current positive defect
bound, so that the quotient actually descends.

Here the local finite Milnor cochains are extended from \(k\) to
\(A\). The finite-tail reduction, real-parameter continuation,
and diagonal Sato calculation are valid over this ring. The
coefficient ring is a Laurent polynomial ring in finitely many
variables: \(\Gamma_0\) is finitely generated and torsion-free.
Thus the finite constructible \(A\)-module models and the same
proper microsupport estimates apply. This argument does not use
an extension of the arithmetic universal property to
\(\mathcal L\).

If the current defect starts at \(a<1\), set
\[
                              b=\min(2a,1).
 \tag{6}
\]
Its leading term is a genuine labelled additive cocycle in
\((I_a/I_b)_{\mathrm{desc}}\). Equation (5) gives an \(A\)-valued
one-cochain whose coboundary is that term. Refine to lift its
finitely many germs to actual \(I_a\)-matrices and multiply
the comparisons by \(1+\) those lifts.

These operations take place in \(\mathsf R\). Inverting
\(1+\) a positive-gain matrix uses its real-adically convergent
geometric series. Below any fixed real bound, only finitely
many labels and products from these finitely many supplied
inputs occur. No element of \(1-e^\kappa\), \(\kappa\in\Gamma_0\),
is inverted. Iterating (6) finitely many times reaches
\[
                   g_{ij}g_{jk}g_{ik}^{-1}\in1+I_1.
 \tag{7}
\]

Thus, once the initial actual labelled maps exist, arbitrary
retrospective relabelling is unnecessary in this part of the
induction. Equation (7) does not cross the first integer.
These corrections preserve the genuine labelled cocycle
equations. They are not asserted to preserve or supply angular
side nullhomotopies; that is the additional datum tested below.

## 3. The genuine labelled diagonal at the first integer

Choose a sufficiently small \(h>0\), with \(h\le\epsilon\) and
\(h<1\), after (7). The descended additive layer is
\[
                \widetilde{\mathcal C}
                      =(I_1/I_{1+h})_{\mathrm{desc}}.
 \tag{8}
\]
The actual microlocal residue is
\[
 \rho:\widetilde{\mathcal C}\longrightarrow
 \mathcal D:=\pi_*A_Y\cdot T,\qquad
              [TM]\longmapsto T\,\mu_{\mathsf R}(M).
 \tag{9}
\]
It is compatible with the actual comparisons because their
microlocal action is the prescribed transport on
\(\mathcal L\), whose adjoint action in (3) is trivial.
The integer-band argument gives
\[
                         R\Gamma(X,\rho)
                    \text{ an isomorphism.}
 \tag{10}
\]
Equivalently, the kernel \(I_{1+}/I_{1+h}\) is globally
acyclic. This is the same coefficient-linear residue theorem,
not a new identification of a particular obstruction class.

There is a useful canonical \(k\)-linear decomposition
\[
 \mathcal D
    =\bigoplus_{\substack{\gamma\in\Gamma\\
                           \operatorname{Re}\gamma=1}}
                         \pi_*k_Y\,e^\gamma.
 \tag{11}
\]
These labels are unambiguous: at an equal spectral endpoint
the two primitive terms cancel. Changing endpoint frames
conjugates the microlocal scalar by the same unit on both
sides and does not change \(\gamma\).

Choose a generic angle as before:
\[
 \cos\theta>0,\qquad
       \Gamma\cap e^{i\theta}\mathbf R=\{0\},\qquad
       \eta(z)=\operatorname{Im}(e^{-i\theta}z).
 \tag{12}
\]
Every label in (11) has a strictly positive or strictly negative
\(\eta\)-value. Its sign is constant over \(Y\). Hence
\[
 \mathcal D=\mathcal D_-\oplus\mathcal D_+,\qquad
 \mathcal D_\pm
   =\bigoplus_{\operatorname{Re}\gamma=1,\ \pm\eta(\gamma)>0}
                         \pi_*k_Y\,e^\gamma,
 \qquad \mathcal D_0=0.
 \tag{13}
\]
The two sign summands are \(k\)-linear labelled sheaves;
they are not claimed to be \(A\)-submodules, since multiplication
by a purely imaginary label can change the sign.

## 4. The residue test for side neutralizations

Suppose the proposed actual labelled cap comparisons supply the
side objects of
[the angular relative construction](mode_specific_angular_relative_complex.md):
\[
 \widetilde{\mathcal C}_\pm\subset\widetilde{\mathcal C},
 \qquad
 \widetilde{\mathcal E}_+
    =\widetilde{\mathcal C}/\widetilde{\mathcal C}_-,
 \qquad
 \widetilde{\mathcal E}_-
    =\widetilde{\mathcal C}/\widetilde{\mathcal C}_+,
\]
\[
 0\longrightarrow\widetilde{\mathcal C}
   \xrightarrow{\iota}
       \widetilde{\mathcal E}_+\oplus
       \widetilde{\mathcal E}_-
   \longrightarrow\widetilde{\mathcal A}
   \longrightarrow0.
 \tag{14}
\]
All labels in this sequence are retained. No use is made of the
possibly intersecting specialized images of the two sign pieces.

**Residue lemma.** The actual cap projections obey
\[
               \rho(\widetilde{\mathcal C}_\pm)
                                  \subset\mathcal D_\pm.
 \tag{15}
\]
Consequently (14) maps to the split exact sequence
\[
 0\longrightarrow\mathcal D
   \xrightarrow[\sim]{(P_+,P_-)}
          \mathcal D_+\oplus\mathcal D_-
   \longrightarrow0.
 \tag{16}
\]

To verify (15), use an unramified sheet frame first. The
microlocal residue keeps only the same-endpoint scalar, and the
sign of its \(\gamma\)-term is exactly \(\eta(\gamma)\).
At a ramified source point, work in a common central critical
cluster. For a specified \(\gamma\) in (11), its nonzero
\(\eta\)-value persists after shrinking the critical-value
neighborhood. The whole same-endpoint contribution lies in
that strict-sign bin. Actual cap restrictions induce the same
scalar on the normalized microstalk.

Alternatively, after each common cap refinement the induced
microlocal map is a map of local systems on the smooth source
cluster. Its equality on the dense unramified part proves the
same equality at ramification. Each tested cochain has finite
label support, so no uniform shrinking over all of the possibly
dense group \(\Gamma_0\) is required.

Let \(\rho_\pm:\widetilde{\mathcal E}_\pm\to\mathcal D_\pm\)
be the quotient maps in (16). Their sum is an explicit
homotopy witnessing that
\[
 [\,\widetilde{\mathcal C}\xrightarrow{\iota}
     \widetilde{\mathcal E}_+\oplus\widetilde{\mathcal E}_-\,]
       \longrightarrow\widetilde{\mathcal C}
       \xrightarrow{\rho}\mathcal D
 \tag{17}
\]
is nullhomotopic: on the degree-one term take
\(\rho_++\rho_-\), and use
\[
                         (\rho_++\rho_-)\iota=\rho.
 \tag{18}
\]
The complex on the left has degrees zero and one and is
\(\widetilde{\mathcal A}[-1]\).

In particular the connecting map
\[
 H^1(X,\widetilde{\mathcal A})
            \longrightarrow H^2(X,\widetilde{\mathcal C})
 \tag{19}
\]
has zero composite with \(H^2(\rho)\).
By (10), (19) itself is zero at this integer band.
This statement concerns the supplied labelled angular
resolution, not the unrelated same-degree packet projection.

Here is the literal missing cochain. Write the first defect as
\(\widetilde c\in\check C^2(\widetilde{\mathcal C})\).
If the proposed construction supplies
\[
 \widetilde\beta_\pm\in
       \check C^1(\widetilde{\mathcal E}_\pm),
 \qquad
          \delta(\widetilde\beta_+,\widetilde\beta_-)
                                      =\iota(\widetilde c),
 \tag{20}
\]
put
\[
                 d=\rho_+\widetilde\beta_+
                         +\rho_-\widetilde\beta_-.
 \tag{21}
\]
Then
\[
                         \boxed{\delta d=\rho(\widetilde c).}
 \tag{22}
\]
Label by label this reads
\[
 \delta d^\gamma=
       \rho_\gamma(\widetilde c),\qquad
                  \operatorname{Re}\gamma=1,
 \tag{23}
\]
where \(d^\gamma\) comes from the one strict side containing
that period. These are actual scalar equations on \(Y\).

After specialization and division by the displayed \(T\),
(22) gives
\[
       \delta\left(\sum_\gamma d^\gamma\right)
                 =\operatorname{res}
                         (\operatorname{sp}\widetilde c).
 \tag{24}
\]
In the original arithmetic setting the right side represents
\(\alpha=c_1(\omega_{Y/X})\bmod2\), by
[the first-integer identification](arithmetic_first_truncation_and_integer_obstruction.md).
Thus the desired side cochains already contain a primitive
of \(\alpha\).

No claim that
\(\rho(\widetilde c)=\alpha e^1\) has been used. The universal
class can have additional components in the augmentation
kernel; knowing its specialization does not determine them.
In particular this argument does not silently extend the global
arithmetic universal property to an arbitrary universal period
local system.

## 5. What angular factorization does to this equation

The unique factorization \(G=G_-G_0G_+\) remains valid with
the genuine labels, and it is compatible with composition by
refactoring the middle factors. This controls an actual
product; it does not change that product.

At the first central layer choose a section \(s\) of the
lower-order transition data and write
\[
                    g_{ij}=(1+a_{ij})s(\bar g_{ij}).
 \tag{25}
\]
With the actual labelled transports understood, the defect is
\[
 \widetilde c_{ijk}
    =a_{ij}+\operatorname{Ad}(s(\bar g_{ij}))a_{jk}-a_{ik}
           +\kappa_{ijk},
 \quad
 \kappa_{ijk}
      =s(\bar g_{ij})s(\bar g_{jk})s(\bar g_{ik})^{-1}-1.
 \tag{26}
\]
All products here concatenate their actual labels. Factoring
each product transports \(\kappa\) into the corresponding
side equations. It supplies no one-cochain primitive for
the remaining \(\rho(\kappa)\) in (22).

An elementary labelled calculation shows how a first-integer
diagonal term can arise from lower real gains. Choose critical
phases with \(0<u=\operatorname{Re}(H_1-H_2)<1\), and put
\[
 U=1+E_{12},\qquad V=1+T E_{21}.
 \tag{27}
\]
The two actions are \(Z=H_1-H_2\) and \(1-Z\). Their gains
are \(u\) and \(1-u\), and their concatenated label is the
actual circle period \(1\). For
\(0<h<\min(u,1-u)\), direct multiplication in characteristic
two gives
\[
       UVU^{-1}V^{-1}
             =1+T(E_{11}+E_{22})\pmod{I_{1+h}}.
 \tag{28}
\]
One can choose the phases so the two root actions have
opposite strict angular signs. The diagonal term in (28)
then lies on the strict side containing \(1\), never in
the aligned factor for (12).

This is a computation in the supplied comparison algebra,
not an assertion that an arbitrary such commutator is a
particular global master-phase comparison. It isolates the
labelled contribution that a geometric homotopy must remove.
Associative refactorization retains it exactly.

## 6. The precise common-domain homotopy that is still needed

On one common admissible master domain, endpoint homotopies,
relative cochain restrictions, and characteristic-two
quadratic trace maps provide coherent comparisons of the
specified finite diagram. They retain the whole coefficient
transport. If these maps produce actual side cochains
comparing the chosen current overlap maps to a side reference
cocycle, their triple-boundary equation is precisely (20).
Taking the diagonal residue of those homotopies produces
(21)--(23).

The available local common-domain formulas have not supplied
that equation for the current atlas over all differently
centered overlaps. The concrete remaining datum at the first
integer is therefore a compatible family of labelled scalar
one-cochains \(d^\gamma\) with (23), together with side lifts
whose residue is that family. This identifies the missing
piece more narrowly than requiring a global full value sheaf.

A relative packet construction can legitimately eliminate
a regular background that is constant on a contractible
spatial pair. It may thereby give coherent packet objects
even when the full value ancestors are not equivalent.
This is useful coefficient-level progress. It does not,
on its own, lift the current comparison defect to (20).
Equations (17)--(24) are a direct test: unless that construction
also exhibits the indicated diagonal homotopy, it has supplied
the packet or its propagation, rather than the required
side neutralization of the actual first-integer class.

Thus the first-integer route remains constructive if these
common-domain side homotopies can be built. Their existence
already performs the needed diagonal cancellation; generic
angle and factorization do not perform it separately.
