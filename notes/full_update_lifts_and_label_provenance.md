# Prescribed comparison lifts in the full current update

September 2, 2026.

The full update can be made without introducing independent higher-order
period coefficients. The required prescription is an actual local
linear lift of the angular common preimage, followed by the nonlinear
current-frame construction. It uses the finite cohomological
representatives already retained in the current presentation. It is
not a choice of an arbitrary lift through a quotient of formal matrix
groups.

This note supplies the word invariant used in
[the mixed-transport estimate](mixed_branch_transport_label_compactness.md),
Section 6, for that prescribed update. The existence of the packet
primitive and its stated geometric transfer maps are inputs; they are
not consequences of the algebra below.

## 1. Actual data and working precision

Fix a target real gain precision \(I_N\), a fixed auxiliary ACTUAL
wall precision \(I_H\) with \(H>N\), and a current band
\[
 0<a<b\le 2a,\qquad b-a<\delta.
 \tag{1}
\]
Here \(\delta\) includes the previously retained positive changes
between current and intrinsic frames. Work with genuine coefficients
before ordinary specialization. On a common graph chamber write
\[
 h_{ij}=B_i B_j^{-1},\qquad g_{ij}=(1+R_{ij})h_{ij},
                      \quad R_{ij}\in I_a.
 \tag{2}
\]
Reference transports and primitive recuts are inserted in (2) when the
reference trivializations differ. Thus \(h\) is one strict labelled
cocycle. All physical wall identities are maintained modulo the
actual \(I_H\), even while spatial flatness is being improved only
toward \(I_N\). Each expression is computed to a still larger central
working cutoff, for example above \(H+2\varepsilon\) in the flag
sandwich. This puts the discarded tail in actual \(I_H\) on the
chosen collars. The auxiliary actual ideal and the central
computational cutoff are different bounds.

The finite source diagram retains the following actual maps, as well
as their quotient classes:

* the current comparisons, frames, panel words, and their restrictions;
* the complete-face representatives producing the closed-side cochain
  \(\beta\), and the actual higher-gain relations proving its extension;
* the supplied cohomological transfer producing a packet primitive
  \(\alpha\), its local homogeneous whole-block lifts \(M_i\), and
  their actual cap and refinement maps.

All these maps have their source and target primitive calibrations.
The local operations allowed on this diagram are restrictions, common
cohomological bin maps, sums, the specified primary comparison maps,
and multiplication and inversion of positive automorphisms. A finite
diagram of quotient vector spaces without these representatives would
not be this input.

In particular an output from a complete branch tube is transferred to
the local atlas by first recentering its source and target as the
corresponding finite \(W\)-blocks. Use their prescribed \(k\)-cohomology
comparisons on the small representative star, and only then apply the
matched primitive and circle recuts. An arbitrary full-period
tube-to-ancestor map agreeing with this one modulo some small
\(I_{\varepsilon_T}\) is not an allowed replacement. Any external
ancestor thimble change is retained as its actual calibrated primary
comparison, not an unspecified higher-order lift.

The tube charts are AUXILIARY: the ordinary objects being glued remain
the original atlas objects. More precisely, the supplied phase
reduction/excision and stable central comparisons give end maps
\(a_s,a_t\). For a tube output \(M\) put
\[
                     M_{\rm orig}=a_t M a_s^{-1}
 \tag{2a}
\]
in the original source and target adapted chains. On an active
separated block its central order is \(g>a\). The original-chain
sandwich, after \(2\varepsilon<g-a\), makes (2a) an actual
\(I_a\)-map. The band comparison with the auxiliary packet is the
supplied cohomological one, with \(b-a<\varepsilon_T\) when that
small comparison gap is needed. This does not require \(a_s,a_t\)
themselves to extend to full ordinary lattice isomorphisms between
the tube models and the original atlas. It never conjugates the
current atlas by an arbitrary full tube comparison.

Use the descended angular sequence
\[
 0\longrightarrow C=I_a/I_b\xrightarrow{\iota}E_+\oplus E_-
                          \xrightarrow{\partial}A\longrightarrow0.
 \tag{3}
\]
Suppose \(d\beta=\iota c\), \(\partial\beta=v\), and
\(d\alpha=v\). The supplied lifts give
\(\lambda_i=(q_+M_i,0)\). There is a unique band cochain \(b_{ij}\)
such that
\[
                 \iota b=\beta-d\lambda.
 \tag{4}
\]
The issue addressed here is how to lift this particular \(b\).

## 2. A local common-preimage lift using only the supplied maps

First take one entry of (4) on a common complete packet star. Let
\(m_+,m_-\in I_a\) be the actual prescribed representatives of its
two side components. They may be chosen explicitly as
\[
 \begin{split}
 m_+&=\widetilde\beta_{+,ij}-M_i+
                              \operatorname{Ad}_{g_{ij}}M_j,\\
 m_-&=\widetilde\beta_{-,ij}.
 \end{split}
 \tag{5}
\]
The coefficient transports in the band are those of \(g\). Using
\(h\) instead makes the same band class, but (5) retains the actual
higher terms of the chosen transport. The closed-side representative
\(\widetilde\beta_+\) is the value of the given current expression
on its connected complete positive test face, continued in the common
end space. Its definition is not a fresh unspecified lift of an
\(E_+\)-section. The analogous convention holds for the negative side.

Put \(d_0=m_+-m_-\). Equation (4) says its packet class is zero.
On a smaller common star the actual central-bin decomposition gives
\[
 d_0=N_b+N_++N_-,\qquad
 N_b\in I_b,\quad N_\pm\in I_a\cap\mathscr H_\pm.
 \tag{6}
\]
More explicitly, use the supplied regular cohomological cuts around
the strictly positive, zero, and strictly negative CENTRAL action
bins, with projectors \(P_+,P_0,P_-\). Then
\[
             N_\pm=P_\pm d_0,\qquad N_b=P_0d_0.
 \tag{7}
\]
These are the common-bin maps of
[the actual packet realization](current_packet_primitive_wall_realization.md),
Section 7. The strictly signed central bins stay strictly signed after
shrinking. The zero-bin difference has zero packet germ, hence lies
in \(I_b\) as an actual germ; shrink once more for that membership.
Every operation preserves the original all-height gain condition.
One does not split a ramified block into independently continued Morse
lines.

Define
\[
 \boxed{\quad
 \widetilde b=m_+-N_-
             =(P_++P_0)m_++P_-m_-.
 \quad}
 \tag{8}
\]
This is an actual \(I_a\)-map. Its positive side image equals that of
\(m_+\), since their difference is in \(\mathscr H_-\). Its negative
side image equals that of \(m_-\), since
\[
                  \widetilde b-m_-=N_b+N_+.
 \tag{9}
\]
Thus (8) lifts precisely the unique common preimage (4). It uses no
inverse of a quotient map and adds no independently chosen element of
\(I_b\).

The construction is linear in the supplied representatives. On a
finite coefficient and relation diagram choose common regular cuts
and refine the actual germs. All identities in (6)--(9) are then
literal identities of its cohomological maps. This asserts local
lifting on that finite refinement, not surjectivity on sections of
an arbitrary preassigned overlap. The refined atlas retains every
new face and restriction. Agreement of its lifts is required in the
current band; any actual higher discrepancy is retained as the
specified difference of these expressions.

## 3. Thresholds, zero components, and diagonal periods

For two distinct central source points, a homogeneous copy of the
whole-block Hom space has central action \(Z_0\). Its current
coefficient germ can be nonzero only for
\[
                         a<\operatorname{Re}Z_0\le b.
 \tag{10}
\]
On such a germ the strict lower margin makes the entire required
constant Hom space an actual \(I_a\)-space on a smaller star. At the
upper equality the coefficient is retained. The complete test faces
can be chosen arbitrarily near the center, with a small negative real
displacement and the required imaginary sign. These are the actual
fixed-slice and full-block estimates used in the earlier lift theorem.

Decompose the finite diagram into its genuine homogeneous central
blocks before making the lift. If the current quotient component is
zero as a germ, set its new lift to zero on a smaller star. The
already retained higher-order term of \(g\), \(h\), or a relation is
not erased from its original expression. It remains an inherited
residual; it is simply not reinserted as a fresh coefficient of (8).

For a same-source positive period, \(\eta\gamma\ne0\) at the chosen
angle. The entire central copy has one strict sign, so (3) has only
one nonzero side and \(A=0\). Formula (8) just selects the supplied
representative of that side. In particular it uses the actual
\(I_a\)-germ at an integer threshold, rather than replacing it by a
full Hom space or invoking (10). Scalar constant-action terms of gain
exactly \(a\), when present in \(I_a\), already have their actual
whole-neighborhood maps. They need no separated-endpoint extension
argument. None of these terms is turned into a diagonal aligned wall.

Precisely, at \(a=m\) the retained same-source component is a germ in
\(t^m\operatorname{End}(W)\), with all the finite \(W\)-cap conditions,
as required in
[the pointwise-reference induction](pointwise_preferred_frame_induction.md),
Section 3. It is not an arbitrary element of
\(t^m\operatorname{Hom}(V,V)\). The one-sign choice in (8) is the
identity or zero on this actual germ.

Here is a direct verification that the supplied physical presentation
furnishes the germ, including an upper integer endpoint. For this
verification choose the harmless strict step bounds
\[
                  b<2a,\qquad b<a+\delta.
 \tag{10a}
\]
Let \(m=\operatorname{Re}\gamma\in[a,b]\), and put
\(q=\min(2a,a+\delta,H)>b\). Shrink the whole central block so that
all its internal real critical-value differences have absolute value
less than \((q-m)/3\), and their imaginary differences are smaller
than \(\lvert\eta\gamma\rvert/3\). The period-\(\gamma\) copy then
has no own angular wall. All the nonlinear, positive-adjoint, and
auxiliary-remainder terms discarded in the current panel calculation
have actual gain at least \(q\). They have no coefficient in this
period copy, since all its fine gains are strictly less than \(q\).

The remaining inhomogeneous term is the supplied actual aligned
panel word. Its monomials are aligned on that panel, whereas this
entire period copy has strictly nonzero imaginary action there.
Hence it also has no such coefficient. These are statements about
the actual panel expressions through \(I_H\), not just their images
modulo \(I_b\). They identify all chamber representatives LITERALLY
in the common end space. Internal branch changes use the supplied
whole-block identifications. Thus there is one constant end map \(M\).

If \(m>a\), the strict central gain gives an actual \(I_a\)-germ
immediately. Its true \(I_b\)-quotient is retained. In particular,
when \(b=m\), that quotient can be a Hom space modulo an actual
\(\operatorname{End}(W)\) subspace; it is not replaced by the full
Hom space. Merely equating chamber classes modulo \(I_b\) would not
give this literal representative at the upper endpoint.

It remains to check the actual ramified flag values, not just dense
graph tests, when \(m=a\). All graph-chamber values of \(M\) then
preserve \(W\). For any ramified \((x,s)\), the finite Milnor sheaf is
right-continuous in its height: choose a sufficiently small regular
level \(s'>s\), crossing no larger critical value, so that its actual
subspace \(W(x,s)\subset V\) equals \(W(x,s')\subset V\). This is the
closed-level deformation statement in
[the local Milnor construction](general_local_milnor_lattice_models.tex).
At the regular level \(s'\), the cap subspace is constant for nearby
parameters and equals its generic graph-parameter subspace. The map
\(M\) preserves the latter, so it preserves \(W(x,s)\). This works
at every height and every ramified parameter in the star.
Consequently \(M\) is an actual endomorphism of \(W\), and \(t^mM\)
has the required \(I_m\)-germ. Zero-stalk uniqueness may further
identify its normalized scalar, but is unnecessary for this lift.

This argument uses all the retained panel equalities and the actual
closed-level cap maps. Matching unrelated chamber quotient classes,
without that whole-block physical presentation, would not supply it.

The strict working precision is chosen using the actual central flag
sandwich. A sufficiently high homogeneous tail lies in \(I_H\) on
the whole retained collar. Truncating that tail gives a finite witness
of (8) there. When a larger target is subsequently used, one continues
the same prescribed expressions; one does not fill the omitted tail
by arbitrary coefficients.

## 4. The complete update is an expression in those same inputs

Construct \(G_i=1+L_i\) from \(M_i\) using
[nonlinear current angular factorization](nonlinear_current_angular_factorization.md).
Its first band is the common off-wall preimage of \(\lambda_i\).
Its exact wall jumps to the working precision are genuine aligned
words in the matched current frames. Define
\[
 g'_{ij}=(1-\widetilde b_{ij})g_{ij},\qquad
 B'_i=G_iB_i,\qquad h'_{ij}=G_i h_{ij}G_j^{-1}.
 \tag{11}
\]
Choose an orientation for the atlas edges and define the reverse
comparison by the actual inverse, rather than making an unrelated
second higher-order lift on the reverse edge. Inverse terms are
included in the same expression diagram.

There is the following exact identity on each common graph chamber:
\[
 \boxed{\quad
 1+R'_{ij}
  =(1-\widetilde b_{ij})(1+R_{ij})
             (1+\operatorname{Ad}_{h_{ij}}L_j)(1+L_i)^{-1}.
 \quad}
 \tag{12}
\]
Its linear part is
\[
       R_{ij}-\widetilde b_{ij}
                       +\operatorname{Ad}_{h_{ij}}L_j-L_i.
 \tag{13}
\]
Equation (4) makes (13) zero in \(I_a/I_b\). All other terms have
gain at least \(2a\). Hence \(R'\in I_b\), and the usual actual
triple calculation gives new curvature in \(I_b\). The preferred
\(h'\) remains a strict cocycle with genuine labels because the
updated \(B'_i\) telescope.

More than these band equalities is retained. Inversion in (12) is its
positive-gain geometric series. The \(L_i\) are the prescribed
factorization series. Formula (8) is a finite linear expression in
the supplied cohomological maps and (5). Thus every coefficient of
(12), and every coefficient of the new actual triple defects and
panel mismatches, is obtained by the following operations:

1. retaining an existing term and applying an actual restriction,
   cohomological bin/refinement map, or matched primitive transport;
2. adding finitely many such terms;
3. multiplying retained positive terms, or making one of the
   prescribed primary changes of frame.

No extraction of an arbitrary new formal-group lift occurs between
these operations. At any fixed working precision the expressions are
finite. A later collection of aligned coefficients uses the same
actual homogeneous and bin maps, and so has the same property.

The lift \(\widetilde b\) need not itself be an aligned root word.
It corrects the actual comparison. The physical current wall words
are those of the updated frames \(B'_i\), established by nonlinear
factorization through the auxiliary actual \(I_H\). Their comparison
with the new \(g'\) is (12). Calling
every off-ray entry of \(\widetilde b\) a new physical wall would be
an incorrect extra step.

## 5. Word weights and the three kinds of linear term

Retain atomic positive packet lifts with their birth weights
\(e\ge a_0>0\), their actual domains, and their input certificates.
Expressions in these atoms carry parentheses and their specified
cohomological and frame-change maps. The following distinctions are
part of the prescription.

An old coefficient surviving above the present cut keeps its old
expression, domain, label, and certificate. It is not a new atom of
birth \(a\). The same rule applies to higher linear differences
already appearing in the actual relations (6).

A fresh linear quotient lift, or a linear common-bin refinement of
one, uses the output of the supplied cohomological transfer. Within
one central source block its fine endpoints change by the exact local
primitive formula. Its direct local certificate is described below.
No new period is chosen for that refinement.

Every nonlinear factorization or inverse term remains a WORD in the
atomic inputs. For example a term of degree \(q\) in a fresh \(M\)
has weight \(qa\), not weight \(a\). A conjugation term involving
one earlier positive gauge has both that gauge's factors and the
new input. The expression is not flattened into a new atomic matrix
merely because it is used on one panel. Products add the actual
connector charges and their birth weights. On a common collar,
\[
         \operatorname{gain}(W)\ge\sum_{\nu} e_\nu.
 \tag{14}
\]
Thus a word contributing to an acting coefficient of gain at most
\(b\) has \(\sum e_\nu\le b\). New active quotient data can be
assigned birth \(a\) with the inherited complexity of those inputs;
their later nonlinear tails continue to carry word weights.

This last birth assignment is made only for active quotient inputs
whose words satisfy that bound. A high residual is not assigned
birth \(a\) merely because it appears in the same full matrix.
Word weights are also actual whole-star gain bounds. For a fresh
separated lift of strict central order \(g>a\), a term of degree
\(\ell\) has actual gain at least
\(\ell g-2\varepsilon\ge\ell a\), after
\(2\varepsilon<g-a\). A word containing earlier factors of total
weight \(E\) and at least one fresh factor has the corresponding
bound \(E+g-2\varepsilon\ge E+a\). This is the central-flag estimate,
not a claim about ranks on the graph locus. Shrink the common
representative star so that all finitely many retained word-weight
bounds hold. Old terms without a fresh factor retain their previously
supplied actual gain domains. The same-source integer terms use the
actual germs just described, with identity/zero sign projections.

Native primary Picard--Lefschetz changes are treated differently from
inserted positive packet atoms. Internal changes are retained in
the actual whole block. Other native primary changes remain the
specified calibrated primary-switch operations, with their real-gain
charge. They are not declared to be new \(a_0\)-weight leaves: such
a declaration would fail when their gains approach zero at a branch.
The separate small-switch and mixed-path estimates apply to those
operations. No unbounded inverse of an arbitrary change-of-basis
matrix is inserted in (8).

The same distinction covers a fixed tube-to-ancestor comparison whose
positive discrepancy has order \(\varepsilon_T<a_0\). It is not
promoted to an \(a_0\)-weight generator. With the recentered prescription
of Section 1, its central \(k\)-cohomology comparison and its inverse
are linear maps inside the same source block. Their fine components
have the exact local endpoint primitives, so a repeated composition
on one small star still has a direct common-star certificate.
For the fresh output (2a), preservation of its birth gain follows
from the strict central margin in the ORIGINAL adapted chain, not
from a claim that the whole tube comparison preserves every lattice.
External parts are the retained primary conversions. This uses the
canonical recentered comparisons themselves; mere congruence modulo
\(I_{\varepsilon_T}\) would not control their tails.

For clarity, when an acting word also contains native positive
factors of charges \(p_\mu\), its finer accounting is
\[
             \sum_\nu e_\nu+\sum_\mu p_\mu\le b.
 \tag{14a}
\]
The charges here are the real action increments of the prescribed
calibrated primary conversions. Internal whole-block operations
remain the common-block refinements, with their local certificate
cost; they are not assigned fictitious positive charges. If existing
atom complexity is at most \(K e\) and native conversion complexity
at most \(C p\), the input complexity of this word is bounded by
\[
             K\sum_\nu e_\nu+C\sum_\mu p_\mu
                         \le \max(K,C)b.
 \tag{14b}
\]
Taking \(K\ge C\) gives the \(Kb\) input bound in the mixed recurrence.
Using only \(\sum e_\nu\le b\) while leaving the native conversion
cost uncounted would not give that estimate. Small changes of the
evaluation point made during the local realization are included in
the short collar error below.

Consequently the finite word bound at a fixed target is a bound for
positive atoms; any depth of unary cohomological transport is handled
by the mixed-path estimate. These two bounds are not conflated.

## 6. Per-output certificates, without a cover-size circularity

All linear operations above are performed on a finite source diagram.
For a nonzero output monomial, expand its linear expression and select
one contributing input monomial. That input has an inherited
certificate. Sums do not add the complexities of all their summands:
each output term has an origin among those summands. Possible
characteristic-two cancellation removes terms and creates no label.

For a fresh representative operation choose a common primitive ball
containing its small star and the necessary source refinements. The
fine action is always
\[
                        Z=\gamma+c_t-c_s.
 \tag{15}
\]
A matched recut changes \(\gamma,c_t,c_s\) so that (15) stays fixed.
Changing an endpoint inside its central source ball adds the integral
of the exact local primitive along that endpoint path. There is no
new period. A direct path from the inherited local origin to the
output point replaces any sequence of subordinate local recuts.

At one update only a bounded number of these local operations lies
between a chosen linear input and output in (5), (8), and (13).
The bound is on the formula, not on the number of cover members or
cells. In particular \(\widetilde\beta_+\) is certified by its actual
value on the complete positive test face; one need not certify it
by concatenating a route through every panel used to prove (6).
The same observation applies to negative tests and retained relation
faces. The complete cohomological transfer preceding this local
realization is the already specified exterior or branch transfer,
with its own action-width estimate.

Choose the representative-star mesh so small that each of the bounded
local input-to-output paths has length at most \(r_j/C\), where
\(r_j\) is the stage budget. This choice is made per output lineage.
If refining the cover creates more cells, every new term still obeys
the same local formula and the same direct-path bound. There is no
step that first fixes a total incidence count and then shrinks a
cover whose incidence count might increase. Complete forward strips
and their full faces are unchanged; only their output germs and
representative stars are refined.

All whole-block and threshold conditions here are upper bounds on
the star radius. Consequently one can also require
\(r_j\le c\,2^{-2^j}\). The local action error is at most
\(Cr_j\), or at most \(Cr_j^\kappa\) after the supplied uniform
Lojasiewicz conversion. Hence it is summable for every fixed
\(\kappa>0\). Products use the sum of their factor complexities and
the birth-weight bound (14); sums and refinements use the per-term
maximum just described.

## 7. The precise induction conclusion

For the supplied finite current cohomological diagram, use (5)--(8)
for comparison lifts, the prescribed nonlinear factorization for the
frame update, and actual inverses for reverse edges. Retain these
expressions to the chosen working target. Then every next collected
aligned mismatch has a finite expression in the retained inputs with
direct inherited label certificates. Its pure linear continuations
have only the supplied transfer cost plus the summably small local
error. Its products retain additive birth weights; its native primary
changes retain their existing geometric charge. This is the input
required by the mixed-transport recurrence, including linear
residuals above the current band.

The prescription matters. Replacing (8) by
\(\widetilde b+T^\rho A\) with an arbitrary high-gain period \(\rho\)
would give the same current quotient while inserting a new unaccounted
source. Nor could one promote all high-degree terms of \(G_i\) to
fresh birth-\(a\) atoms. Neither operation occurs in the construction
above. If only quotient classes, without the specified full-block
representatives and source maps, had been supplied, this conclusion
would have remained an additional lifting requirement.

## 8. The iteration can avoid integer endpoints entirely

The endpoint verification in Section 3 is available, but is not
required in the ordinary-lattice algorithm. Choose the initial
precision \(a_0>0\) nonintegral, below the already supplied initial
gain bound. To obtain ordinary descent modulo \(t^n\), set the terminal
real precision
\[
                             T=n+\tfrac12
 \tag{16}
\]
and fix the auxiliary actual wall precision \(H>T\). Once the uniform
positive step bound for this target has been established, choose
\[
 0<h<\min(a_0,\delta),\qquad
 h\notin\{(m-a_0)/j:m\in\mathbf Z,\ j\in\mathbf Z_{>0}\}.
 \tag{17}
\]
Use successive steps of width \(h\), and a final shortened step to
\(T\). There are finitely many. Every lower and upper endpoint is
nonintegral, and the strict bounds (10a) hold.

For any same-source period active in one of these bands its integer
real part satisfies \(a<m<b\). After shrinking its whole-block star,
the actual homogeneous \(I_a\) is the full Hom space and \(I_b=0\).
The copy has one strict angular sign. Thus its representative in
(8) is simply the prescribed constant whole-block map. No exact
integer-threshold lift is needed at any stage of this grid.

Finally the periodicity identity \(F_{s+n}=t^nF_s\) gives
\[
                I_T\subset I_n,\qquad I_n F\subset t^nF.
 \tag{18}
\]
Consequently flatness modulo \(I_T\) makes the actual comparisons
strictly satisfy their cocycle identity on \(F/t^n\). This yields the
desired ordinary finite quotient. To continue a compatible tower,
start the next finite grid from the preceding nonintegral terminal
precision; choose its width by the same rule with that starting
point. There is no need to reset the current comparison expressions
or pass through an integer endpoint.
