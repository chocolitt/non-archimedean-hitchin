# Composition before spatial packet extraction

September 2, 2026.

There is a value-level evaluation and composition construction for the
supplied Milnor complexes. Its normalization retains the diagonal
period objects \(J_\gamma\). Finite stationary excision can be applied
to an entire composition diagram, using actual central value-sheaf
maps and compatible cutoff domains.

Spatial relative packet extraction is a different operation. It kills
the convolution unit and every \(J_\gamma\) pulled back from the value
plane, and its kernel is not an ideal. A positive-action matrix example
exhibits the lost first-integer diagonal term explicitly.

## 1. The normalized value category and its two convolutions

Work locally over a contractible oriented base \(U\), with
\(n=\dim_{\mathbf R}U\) and coefficient field \(k=\mathbf F_2\).
Use the finite constructible value complexes already supplied by
the Milnor models: their nonzero singular covectors have nonzero
value component, and their exterior value collars are local systems
in base and value. These conditions are preserved by the duality
and convolutions used below. In particular the fibered tensor
products are noncharacteristic: the two input value variables
are independent.

Write
\[
 P(F)=\operatorname{Cone}(p^{-1}Rp_*F\longrightarrow F),
 \qquad D'F=D_{U\times\mathbf C}F[-n-2],
 \qquad \delta F=P(D'F),
 \tag{1}
\]
as in [the complex difference note](local_complex_difference_convolution.md).
Objects \(p^{-1}L\), with \(L\) a finite local-system complex on \(U\),
are the value-constant backgrounds. They form an ideal under both
ordinary and compactly supported convolution:
\[
 (p^{-1}L)*F=p^{-1}(L\otimes Rp_*F),\qquad
 (p^{-1}L)*_!F=p^{-1}(L\otimes Rp_!F).
 \tag{2}
\]
The indicated base direct images are local systems by the same
microsupport and regular-collar argument. Thus these backgrounds
can be killed before arbitrary further convolution.

There is a natural map
\[
                         F*_!G\longrightarrow F*G.
 \tag{3}
\]
Its cone is a value-constant local-system complex in this local
setting. On a bounded output window write the second input as
\(z-u\). At large \(|u|\), the integrand is a local system in
\((x,z,u)\); the difference of the two extensions at the radial
boundary is consequently locally constant in \((x,z)\).
This holds on every finite output window. It is the actual
boundary comparison, with its maps, not an equality of stalk
dimensions. Applying \(P\) makes (3) an isomorphism.

The quotient by value-constant backgrounds can be represented by
the normalized complexes \(Rp_*F=0\). On these put
\[
                   F\odot G=P(F*_!G)[1]\simeq(F*G)[1].
 \tag{4}
\]
The unit is
\[
                     J_0=j_!k_{\mathbf C\setminus\{0\}}.
 \tag{5}
\]
Indeed \(P(k_{\{0\}})=J_0[1]\), and the exact triangle at zero
gives \((F*J_0)[1]\simeq F\) for normalized \(F\).

The normalization is essential here. Ordinary convolution of
the difference complexes has a shift:
the degree-zero composition below has source
\((C_{tu}*C_{st})[1]\), not the unshifted convolution.

## 2. Evaluation, unit, and composition on actual value complexes

For a normalized middle object \(C_t\), proper Verdier evaluation
on the common anti-diagonal, followed by integration in the value
variable, gives
\[
       (\operatorname{rev}^{-1}D'C_t)*_!C_t
                    \longrightarrow k_{\{z=0\}}[-2].
 \tag{6}
\]
Concretely, on the zero fiber it is the actual pairing
\[
 Rp_!(D'C_t\otimes C_t)\longrightarrow
 Rp_!k_{U\times\mathbf C}\longrightarrow k_U[-2].
 \tag{7}
\]
Adjunction for the closed zero section supplies (6). The shift is
the real dimension two of the complex value plane.

The map \(D'C_t\to\delta C_t\) has a value-constant cone.
Its **ordinary** convolution with \(C_t\) is zero, since
\(Rp_*C_t=0\). Combining this fact with (3), applying \(P\), and
shifting by \([1]\), turns (6) into the specified evaluation
\[
 \boxed{\quad
 \mathrm{ev}_t:
  (\operatorname{rev}^{-1}\delta C_t)\odot C_t
                      \longrightarrow J_0 .
 \quad}
 \tag{8}
\]
This is an actual derived zigzag of proper trace and normalization
maps. It does not choose an identification of a Milnor space with
its dual.

There is also the dual coevaluation
\[
         J_0\longrightarrow
              C_t\odot(\operatorname{rev}^{-1}\delta C_t).
 \tag{9}
\]
Before normalization, its ordinary-convolution form is the kernel
map dual to (6), equivalently the map corresponding to the identity
of \(C_t\). The canonical comparison (3) converts ordinary and
compactly supported convolution after normalization.
The evaluation and coevaluation obey the triangle identities.
These are the usual two-convolution Verdier adjunction identities:
compactly supported convolution supplies evaluation, ordinary
convolution supplies coevaluation, and (3) identifies them after
the stated background is killed. This mechanism is formalized in
[Boyarchenko--Drinfeld, Proposition 3.4 and Corollary 3.6](https://arxiv.org/html/1108.6020#S3.SS2).
Here the noncharacteristic fibered tensor products and the regular
collars are what justify that comparison for the supplied family.
No rigidity assertion for all constructible sheaves without these
conditions is being used.

Thus the dual for (4) is
\[
                       C_s^\vee=\operatorname{rev}^{-1}\delta C_s.
 \tag{10}
\]
For a genuine label \(\gamma\), write
\[
                       C_{st,\gamma}=T_\gamma(C_s^\vee\odot C_t).
 \tag{11}
\]
Contraction of the common middle factor gives
\[
 \boxed{
 \mu_{s,t,u}:
 C_{tu,\gamma_2}\odot C_{st,\gamma_1}
            \longrightarrow C_{su,\gamma_1+\gamma_2}.}
 \tag{12}
\]
The unit of \(C_{ss,0}\) is (9), with the factors interchanged.
Associativity follows by contracting the two middle factors
in the same tensor product: the proper trace maps commute, and
convolution associativity and their comparison maps are coherent.
Equivalently these are the ordinary internal-Hom composition maps
in the normalized value category. On graph models, (12) is the
usual contraction
\(\operatorname{Hom}(V_t,V_u)\otimes
  \operatorname{Hom}(V_s,V_t)\to\operatorname{Hom}(V_s,V_u)\).

The actual complex labels add in (12), and the real parts add.
In particular a return with label \(1\) has target \(J_1\);
it is not removed by value normalization.
Identifying every term with a prescribed ordinary lattice
endomorphism complex additionally uses the supplied real-cap
comparison. The construction here does not assign labels to an
arbitrary lattice map or to an arbitrary overlap defect.

## 3. Stationary localization of a whole multiplication diagram

The [two-input stationary-excision theorem](stationary_excision_for_reduced_difference_packets.md)
constructs actual comparison maps with locally constant cones.
It is important to localize an entire finite multiplication
diagram, not to convolve arbitrary previously reduced output
germs.

For \(N\) input occurrences, choose radii with
\[
 R_j>\sum_{i<j}R_i+N\delta+\rho,\qquad j>1,
 \quad R_1>N\delta+\rho,
 \tag{13}
\]
where \(\delta\) bounds the variation of each critical value and
\(\rho\) is the output radius. All radii are chosen small compared
with the nonzero separations between the relevant central sums,
and inside the domains of the actual input maps. For fixed finite
\(N\) these requirements are compatible after shrinking the base
and output window.

In a stationary tuple using at least one artificial cutoff circle,
let \(j\) be the largest circle radius which occurs. Its vector
cannot be canceled by all smaller circle vectors and the
critical-value variations, by (13). Hence it cannot contribute
to the selected output germ. Tuples with nonselected central sums
are excluded by their fixed center gap. All tuples with the
selected genuine sum are retained, including equal-endpoint
returns and all coincident sums. The proper cochain comparison
therefore has locally constant cone on that output germ.

Both parenthesizations of a triple product are computed by the
same proper multi-input diagram. Common refinements and finite
parameter simplices give their associativity homotopies. The
same construction applies to any fixed finite diagram, using
one simultaneous radius hierarchy. The inequalities in (13)
define a convex region of choices once the small upper bounds
are fixed. A common still smaller choice compares finitely
many independently chosen diagrams as output germs.

Evaluation has an additional concrete naturality check. For a
middle-block comparison use **one actual map**
\[
                         q_t:C_t|_D\longrightarrow R_t
 \tag{14}
\]
on a full value disc containing every cutoff occurrence of that
middle block. The actual Verdier pairings satisfy
\[
 \mathrm{ev}_{C_t}(Dq_t\otimes1_{C_t})
       =\mathrm{ev}_{R_t}(1_{DR_t}\otimes q_t).
 \tag{15}
\]
This is the evaluation identity for a map and its dual. Restrict
it to the common anti-diagonal and apply proper trace. Even when
the two occurrences have unequal radii, their common
anti-diagonal lies inside the smaller disc, where the same map
\(q_t\) is defined. Thus (15) is a cochain-level comparison of the
localized evaluations. Normalization and (3) preserve this
diagram. Duality gives the coevaluation comparison. No
critical-stalk calculation is substituted for (15).

For several middle critical points over one central value, use
the actual critical-point excision of \(R_t\) into its finite
direct sum. Duality and evaluation give its block-diagonal
pairing. This retains each actual endpoint-pair summand; an
off-diagonal middle pair is not silently identified with a
diagonal one merely because the two critical values coincide.

It follows that the supplied full central value-sheaf
comparisons from the generating-family models give coherent
**value-germ** endomorphism algebras/correspondences, including
(12) and the unit, for every finite diagram of genuine labels
and critical clusters. This means actual complexes on common
value discs, together with the displayed maps and their
coherences after shrinking. It does not assert a single
unreduced ambient value sheaf over the whole action plane.
Genuine primitive translations must be matched before forming
the diagram.

There is a simple reason for the finite-diagram qualification.
\(J_1\) is locally constant near value \(0\), but
\[
                           J_1\odot J_{-1}=J_0.
 \tag{16}
\]
Discarding the germ of the first factor near \(0\), then
convolving without retaining its actual critical value \(1\),
would miss the return at \(0\). Stationary localization avoids
this by keeping all relevant input centers and their sums.

## 4. Spatial relative extraction is not an algebra operation

Now let
\[
 \mathfrak R_{D,E}(F)=
  \operatorname{Cone}\bigl(Rp_{D*}F\to Rp_{E*}F\bigr)[-1]
 \tag{17}
\]
for a compact contractible base rectangle and its contractible
forward collar. For every complex \(K\) pulled back from the
value plane alone,
\[
                              \mathfrak R_{D,E}(K)=0.
 \tag{18}
\]
In particular it kills \(J_0\), the convolution unit, and
every period translate \(J_\gamma\).

For a separated linear graph \(Z(x)=z_*+x_1\), the complete
relative packet
\(\mathfrak R_{D,E}(J_Z)[1]\) is nonzero: on the inner value
window it is \(k\). Consequently
\[
 \mathfrak R(J_0)=0,\qquad
 \mathfrak R(J_0\odot J_Z)=\mathfrak R(J_Z)\ne0.
 \tag{19}
\]
The kernel of spatial relative extraction is therefore not a
convolution ideal. An equivalence detected only after this
operation cannot in general be multiplied.

Here is a positive-action, genuine-period version using actual
two-sheet lattices. On a base neighborhood put
\[
 Z=H_1-H_2,\qquad 0<\operatorname{Re}Z<1,
 \qquad M=E_{12},\quad N=T E_{21}.
 \tag{20}
\]
Their gains are \(\operatorname{Re}Z\) and
\(1-\operatorname{Re}Z\). The label of \(T\) is the actual
circle period \(1\), and ordinary matrix composition gives
\[
          MN=T E_{11},\qquad (MN)M=T E_{12}.
 \tag{21}
\]
The corresponding graph value factors have actions
\[
                      Z,\quad 1-Z,\quad Z.
 \tag{22}
\]
Their first product is the diagonal period kernel \(J_1\),
constant in the base, and is killed by (17). Their triple
product has kernel \(J_{1+Z}\), whose complete separated
relative packet is nonzero. Thus a discarded intermediate
diagonal term can contribute to the next genuine positive
product. This is an actual graph/lattice calculation and
does not involve ramification or arbitrary matrix labels.

For \(0<h<\min(\operatorname{Re}Z,1-\operatorname{Re}Z)\),
the characteristic-two commutator gives
\[
 (1+M)(1+N)(1+M)^{-1}(1+N)^{-1}
        =1+T(E_{11}+E_{22})\pmod{I_{1+h}}.
 \tag{23}
\]
Its diagonal residue is nonzero on each relevant sheet. The
two root actions can have opposite strict angular signs.
For a generic angle the period \(1\) is itself off the aligned
ray, so (23) belongs to the side containing that period.
The exact residue equation is the one in
[the first-integer side calculation](labelled_first_integer_side_residue.md).

This does not contradict stationary excision: its error cones
are locally constant in **value and base** on the specified
window. The diagonal \(J_1\) is singular in value at \(1\).
It is removed only by the stronger spatial operation (17),
which is precisely the operation that fails the ideal test.

## 5. What has and has not been supplied

Value normalization is compatible with convolution and retains
the diagonal periods. On supplied common domains, proper
duality and stationary localization give the coherent
value-level composition diagram above. Spatial relative
cohomology remains useful for propagation of separated
packets, but cannot be used to discard intermediate diagonal
terms in that diagram.

An endomorphism algebra, even with its unit and coherent
composition, does not by itself provide a global module or a
neutralization of the scalar gluing class. At the first integer
one still needs the actual labelled scalar homotopy whose
coboundary is the diagonal residue. Equations (21)--(23)
exhibit the contribution that such a homotopy must retain and
cancel.
