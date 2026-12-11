# A direct constructible construction of the spectral lattice

September 2, 2026.

Let \(X\) be a smooth projective complex surface and let
\(Y\hookrightarrow T^*X\) be a smooth compact holomorphic Lagrangian,
finite of degree \(r\) over \(X\). Write \(\lambda_Y\) for the
restriction of the Liouville one-form, and fix
\[
 f:Y\longrightarrow\mathbf R/\mathbf Z,
 \qquad df=\operatorname{Re}\lambda_Y.
\]
Put \(k=\mathbf F_2\), \(B=k[[t]]\), \(K=k((t))\), and
\(N=X_{\mathbf R}\times S^1\). Here \(X_{\mathbf R}\) denotes the
underlying real manifold. The branch divisor of \(Y\to X\) may
be singular, and the ramification indices are unrestricted.

**Theorem.** There is an ordinary constructible \(B\)-sheaf \(F\)
on \(N\), with free rank-\(r\) stalks, whose local models are the
Milnor lattices of \(Y\). Its localization \(F[1/t]\) is an
ordinary rank-\(r\) \(K\)-local system. Its nonzero singular
support is the positive conic lift
\[
 \Lambda_f=
 \{(\pi(y),f(y);-\tau\operatorname{Re}\xi_y,\tau):
                           y\in Y,\ \tau>0\},
\]
where \(y=(\pi(y),\xi_y)\in T^*X\). The normalized microstalk,
the local cohomology measuring the transverse jump along this
lift, is the constant sheaf \(k_Y\).

The geometric period is \(F_{s+1}=tF_s\) in local flat
coordinates on the real cover of the circle. With this convention,
the increasing-circle holonomy of \(F[1/t]\) is
\(t^{-1}\operatorname{id}\).

The proof below assembles the detailed local and global arguments
linked at each step. It constructs \(F\) using relative cohomology
and finite-order descent.

## 1. The local models and their descent obstruction

On a small spatial chart, a generating family is a holomorphic
function whose fiberwise critical points parametrize the given
piece of \(Y\), and whose derivatives in the base directions
give its cotangent coordinates. Relative cohomology of its
sublevel sets gives the local Milnor lattice \(F_i\).
For one unramified branch with real primitive \(h\), this is
the staircase lattice
\[
                         t^{\lfloor s-h\rfloor+1}B\subset K.
\]
At ramification one uses the entire relative cohomology space
of the colliding critical points. The construction retains
the actual maps between sublevel sets; it does not replace
them by their dimensions. The resulting local sheaf still
has free rank-\(r\) stalks. Its elementary transverse map
is \(t:B\to B\), whose cokernel is \(k\).

The local models and their comparisons are constructed in
[the Milnor note](general_local_milnor_lattice_models.tex) and
[central value excision](central_cluster_value_excision_and_uniform_comparisons.md).
Actual local isomorphisms \(g_{ij}:F_j\to F_i\) need not initially
satisfy the triple-overlap equation. Filter their errors by
the amount they increase the real height:
\[
 I_a=\{M:M(F_s)\subset F_{s+a}\text{ for every }s\},
 \qquad I_aI_b\subset I_{a+b},\qquad
 I_n=t^n\operatorname{End}(F_i)\quad(n\in\mathbf Z_{\ge0}).
\tag{1}
\]
These are conditions on actual maps over a neighborhood.
The initial comparisons have error in \(I_{a_0}\) for some
\(a_0>0\).

## 2. What the angle supplies

Retain the genuine complex primitive differences, including their
periods. Thus a local coefficient has action
\(Z=H_t-H_s+\gamma\), where \(dH_s,dH_t\) are the two spectral
forms and \(\gamma\) records the prescribed period transport.
The group of labels is
\(\Gamma=\operatorname{Per}(\lambda_Y)+\mathbf Z\).
Its real parts are integers; its imaginary parts need not be discrete.
Work with \(k[\ker\operatorname{Re}] [[t]]\) until the actual
comparison maps have been constructed, then specialize the
imaginary-period symbols to \(1\).

Choose \(\theta\) with \(\cos\theta>0\), avoiding the nonzero
period directions and the countable collection of relevant
critical and singular-branch values. The equation
\[
                 \operatorname{Im}(e^{-i\theta}Z)=0
\tag{2}
\]
marks where the two critical values have the chosen direction.
Its two sides determine the positive and negative cohomological
comparisons. The angle is therefore used to organize actual
relative cohomology maps. No almost-complex structure or disk
count is used in this construction.

In a sufficiently narrow band \((a,b]\), those maps give an
exact sequence of coefficient sheaves
\[
 0\longrightarrow C\xrightarrow{\iota}E_+\oplus E_-
                      \xrightarrow{\partial}A\longrightarrow0.
\tag{3}
\]
Here \(C\) is the labelled form of the acting error space
\(I_a/I_b\), \(E_\pm\) record its two closed angular sides,
and \(A\) records the remaining aligned coefficients on (2).
Whole central relative cohomology spaces supply this sequence
at ramification as well.

There is one global reference on the unramified locus: the sum
of the staircase lattices on the spectral sheets, with their
actual period transports. Comparing every \(F_i\) to that
same reference gives a strict reference cocycle \(h_{ij}\).
The current triple error \(c\) has supplied side cochains
\(\beta\) satisfying
\[
             d\beta=\iota c,
             \qquad v=\partial\beta,
             \qquad dv=0.
\tag{4}
\]
Thus the aligned cocycle \(v\) is attached to the actual descent
error. See [angular descent](global_angular_band_descent_from_current_walls.md)
and [the common graph reference](initial_global_side_cochains_from_graph_reference.md).

## 3. Killing one band by relative cohomology

The particular cocycle \(v\) in (4) has a primitive \(\alpha\).
Away from ramification, proper continuation in the direction
\(e^{i\theta}\) contracts its finite supplied coefficient
complex. Near a smooth branch stratum, complete inverse-action
strips and the whole Milnor difference object give the relative
contraction. The selected angle keeps the active compact
continuation trace away from singular branch fibers.

These contractions are combined on one actual cochain diagram.
If \(P\) is an exterior cutoff and \(H_E,H_B\) are the
exterior and branch operators, retain the cutoff boundary:
\[
 \alpha_E=H_EPv,\qquad
 v_B=v-d\alpha_E=(1-P)v+H_EdPv,\qquad
 \alpha=\alpha_E+H_Bv_B.
\tag{5}
\]
Then \(d\alpha=v\). The branch primitive vanishes literally
on a thick outer collar, so extension by zero preserves the
cochain equation. This is proved in
[the complete packet contraction](compact_current_packet_contraction.md).

Lift \(\alpha\) locally through (3), say to \(\lambda\).
There is a unique \(b\) with
\(\iota b=\beta-d\lambda\), and \(db=c\).
The supplied cohomological representatives give an actual
lift \(\widetilde b\in I_a\). A coefficient constructed in an
auxiliary branch chart returns through its central cohomology
maps into the original model. Its strict central order above
\(a\) guarantees the required whole-neighborhood gain after
shrinking.

Correct \(g_{ij}\) by \(1-\widetilde b_{ij}\). Simultaneously
update the reference comparisons by multiplicatively factoring
their positive, zero, and negative angular parts. This preserves
the actual aligned wall identities needed for the next step.
The new triple error lies in \(I_b\): its linear part cancels
by \(db=c\), and its nonlinear terms lie in \(I_{2a}\subset I_b\).
The actual lift and full update are in
[the prescribed-lift note](full_update_lifts_and_label_provenance.md);
the multiplicative step is in
[nonlinear angular factorization](nonlinear_current_angular_factorization.md).

## 4. Why finitely many steps reach each required precision

The band widths can be bounded below for each fixed target.
This requires control of all later labels, not just finiteness
at each separate stage.

Keep every correction as its prescribed expression in earlier
positive coefficients and actual cohomological maps. A factor
born at precision \(e\) retains weight \(e\); products add
weights. Higher tails retain these expressions. The native
positive changes of critical points retain their actual action
costs. A word contributing to \((a,b]\) has total weight and
native cost at most \(b\).

A branch transfer within this band adds at most
\((b-a)/\cos\theta\) of absolute action length. Its normal
parts have constant action and lie in a fixed local retraction.
Exterior transfers add positive action. Direct local refinement
costs can be made summable, say \(\epsilon_j\). If the complexity
of earlier coefficients is bounded by \(K_j\) times their
birth weight, the complete update satisfies
\[
 K_{j+1}\le K_j\frac ba+C\frac{b-a}{a}+\frac{\epsilon_j}{a}.
\tag{6}
\]
The ratios telescope over consecutive bands. The resulting bound
is independent of the number of steps. The mixed transport
estimate converts it into a bound on the number of transitions
among a fixed finite collection of primitive charts. Hence
only finitely many genuine period labels occur below the target.

On the resulting compact set, small changes internal to a
ramified block are handled by that entire block. Every remaining
comparison has one positive lower gain. This gives a single
positive band width for the finite-order construction. Label
finiteness precedes the choice of this lower bound. See
[mixed transport](mixed_branch_transport_label_compactness.md)
and [uniform finite precision](uniform_finite_precision_step_size.md).

To descend modulo \(t^n\), correct to \(T=n+1/2\), maintaining
the physical comparison identities to a fixed larger precision.
Choose \(a_0\) and the finite precision grid to avoid integer
endpoints. Same-source period coefficients then lie strictly
inside their active bands and have actual whole-block lifts.
By (1), curvature in \(I_T\) gives a strict ordinary cocycle
on the original \(F_i/t^nF_i\). It glues to an ordinary sheaf
\(F_n\) for every \(n\).

## 5. Completion

All \(F_n\) are constructible for a finite triangulation of
the fixed analytic front. Their free stalks and generization
maps are finite lists of matrices over the finite ring
\(B/(t^n)\). Include local-model witnesses and a whole-circle
witness on one fiber of each connected base component.
There are finitely many such lists at every order.

Reduction gives a finitely branching tree with vertices at
arbitrarily large depths. An infinite path provides compatible
matrices. Their entrywise inverse limits define the required
ordinary \(B\)-sheaf \(F\), retaining the local models and
period. Shrinking neighborhoods during the corrections causes
no problem: constructible germ isomorphisms extend to the
fixed simplicial stars. See
[finite-diagram completion](finite_diagram_compactness_from_germs.md).

The elementary local map becomes invertible over \(K\), so
\(F[1/t]\) is locally constant. Its transverse cohomology over
\(B\) is \(B/tB=k\) in the normalized degree. The normalized
coefficient line is constant since \(\mathbf F_2^\times=\{1\}\).
This proves the theorem.

## Relation to KPS

This is an alternative existence construction in the finite
holomorphic surface setting. In
[Kuwagaki--Petr--Shende, Sections 7--9](https://arxiv.org/html/2406.08852v3),
the passage from Lagrangians to quantizations uses Floer theory
and its comparison with sheaves. Their target categories are
defined sheaf-theoretically, and their Remark 1.8 already uses
hyperkähler rotation to make holomorphic Hitchin fibers
unobstructed.

Here the angle instead arranges the relative cohomology
comparisons and their corrections. The construction supplies
the required object without invoking the Floer-to-sheaf functor.
It does not reprove KPS's categorical correspondence. An
identification with a particular object produced by that
correspondence is a further comparison statement.
