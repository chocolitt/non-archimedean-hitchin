# Acyclicity of a descended finite packet band

September 2, 2026.

The sliding packet band has more structure than its local singular
support estimate: its continuation through one band width is zero.
For a properly descended finite packet system on a compact base,
these two facts prove that every positive band has zero derived
global sections. No vanishing condition at infinite gain is needed,
and no hard coefficient cutoff is crossed.

This statement concerns the packet coefficient sheaf. It does not
identify an arbitrary gluing obstruction with a packet class, or
construct a finite packet system closed under all necessary
continuation.

## 1. The finite descended system

Let X be the compact real base of the spectral problem. Work with a
finite supplied system of genuine connector labels, actual Milnor
packets, and all their restriction and refinement maps. Assume this
system admits the strict descent of
[the gain-band comparison](gain_band_packet_comparison.md), with one
uniform step epsilon>0. In particular, the family includes the
whole relevant packet near each of its points; it is not obtained
by deleting a spatial boundary of a larger packet.
Work with the resulting bounded constructible sheaves of
finite-dimensional k-vector spaces. In particular, their proper
pushforwards and cones lie in the same bounded derived category.

On a chart let A be its full alignment coefficient sheaf, and let

    B = im(I^univ -> pr_X^{-1} A)

be the actual image of the universal gain sheaf. Write T_h for
inverse image by (x,d) -> (x,d+h). For h>=0, gain monotonicity gives
T_h B -> B as an inclusion. Define the local band

    Q_epsilon = B / T_epsilon B.

Only these bands, their packet diagrams, and the maps constructed
below are required to descend. The unquotiented B's and the
auxiliary complex-value sheaves need not descend.

## 2. A family of maps from identity to zero

There is a single morphism on X x R_d x [0,epsilon]_h,

    Phi: b^{-1} Q_epsilon -> q^{-1} Q_epsilon,
    b(x,d,h)=(x,d+h),   q(x,d,h)=(x,d).

Locally it is induced by the inclusion B(d+h) -> B(d). The
denominator B(d+h+epsilon) maps into B(d+epsilon), so the map is
well-defined on the quotient. These are sheaf inclusions on the
entire parameter domain h>=0, not a choice of unrelated maps for
individual values of h. More explicitly, both b^{-1}B and q^{-1}B
are subsheaves of the same pullback of A from X. At (x,d,h), the
universal gain germ at d+h maps into the germ at d, so their image
stalks are nested. This proves the inclusion as a sheaf morphism,
also at h=0 in the relative topology of the closed interval.
The same argument applies to the denominator inclusions.
Exactness of ordinary inverse image
identifies their restrictions at h=0 and h=epsilon. They give

    Phi|_{h=0} = id,
    Phi|_{h=epsilon} = 0.                    (1)

The second equality holds because the whole numerator B(d+epsilon)
then lands in the target's denominator.

These maps descend with Q_epsilon. Actual matrix comparisons
preserve every real gain and commute with gain inclusion. A
comparison ambiguity of gain epsilon acts trivially on the target
band: for M of gain d+h, its commutator has gain at least
d+h+epsilon >= d+epsilon. Thus the same estimate that descends
the bands descends the WHOLE family Phi. No label for an arbitrary
comparison-error matrix is required.

This gives a concrete form of the assertion that Q_epsilon is
epsilon-torsion. The family in (1), rather than just the zero map
at h=epsilon, is essential to the argument below.

## 3. The absence of vertical covectors

The local image theorem gives, at a nonzero covector of B,

    xi = -tau Re(delta lambda) + sigma eta(delta lambda),
    tau >= 0,

where eta(z)=Im(exp(-i theta) z). If tau>0, the corresponding
critical action Z satisfies eta(Z)=0 and d=Re(Z). For Q_epsilon,
the same alternatives occur at d=Re(Z) or d+epsilon=Re(Z), by
the short exact sequence defining the band.

On d>0, these are positive aligned critical actions. Equal
spectral endpoints would make Z a genuinely calibrated period.
The generic-angle condition excludes a nonzero period on the
chosen ray. With the finite supplied label family, one can
therefore shrink at every point so that the relevant blocks have
separated spectral endpoints. The local image theorem applies
there, including ramification inside each block.

Since Re and eta are independent real functionals on C,
delta lambda != 0 implies

    xi=0  =>  tau=0.

Consequently the descended band has no nonzero covector purely in
the d direction anywhere on X x (0,infinity). This inference uses
the local singular support of the ACTUAL descended band. It would
not be valid for an uncontrolled infinite sum of labels: the Airy
example in [the accumulation note](airy_infinite_label_microsupport_accumulation.md)
has an extra vertical limit covector.

## 4. Proper pushforward and vanishing

Let p:X x (0,infinity) -> (0,infinity), and put

    G = Rp_* Q_epsilon.

The compactness of X makes p proper. The proper direct-image
singular-support estimate and Section 3 show that G is a local
system of complexes on the positive real line. Proper base change
identifies G_d with R Gamma(X, (Q_epsilon)_d).

Apply proper pushforward in the X variable to the family Phi.
Again by proper base change, this gives a morphism

    b_R^{-1} G -> q_R^{-1} G

on (0,infinity) x [0,epsilon], where b_R(d,h)=d+h and q_R(d,h)=d.
Both source and target are local systems of complexes on this
connected, contractible parameter space. The cone of the morphism
is likewise locally constant. Its restriction at h=0 vanishes,
because the restricted morphism is the identity; consequently its
stalks vanish on the whole connected strip. Thus the restriction
at h=epsilon is an isomorphism. Equation (1) says that the latter
restriction is zero. Hence G is zero. This argument uses ordinary
pullback at both closed interval endpoints, not an extension by
zero in the h variable. In particular,

    R Gamma(X, (Q_epsilon)_a) = 0
    for every a>0.                           (2)

For a=n epsilon the fixed-slice comparison identifies the sheaf in
(2) with the actual packet quotient C_n/K_n. Thus all of its
cohomology, including its degree-two cohomology, vanishes under
the finite global descent hypotheses above.

The same proof works on an open finite gain interval containing
[a,a+epsilon], provided the local band is defined there. For a
finite model with cutoff N, choose delta>0 such that

    a-delta>0,   a+2 epsilon+delta<N.

Define G on J=(a-delta,a+epsilon+delta), and apply the family
argument on (a-delta,a+delta) x [0,epsilon]. Both d and d+h lie
in J, and the largest denominator gain is d+h+epsilon<N.
Thus the strict condition a+2 epsilon<N keeps the entire argument
away from the artificial cutoff, including its endpoint stalks.
One may instead use the untruncated acting ideals throughout.

## 5. What remains for the general spectral atlas

This proves the global continuation conclusion for a finite
packet system that already descends without an artificial label
or spatial boundary. The preceding descent and local image
theorems supply its algebra and local singular support. They do
not prove that the labels reached from a given finite defect
cycle form such a system. That requires compatible continuation
with controlled label propagation.

There is a second independent interface. The original obstruction
lies in H^2(X,C_n), and the projection C_n -> C_n/K_n need not
detect it. Equation (2) kills its projected class. To obtain the
actual matrix correction, one still needs a specified aligned
carrier representative of the original class, or control of the
residual kernel cohomology. The comparison note gives an explicit
holomorphic graph example showing why projection alone is
insufficient.

The gain-width argument does remove one unnecessary demand from
the continuation problem: one need not propagate a source to
infinite action or assume a zero fiber there. A compatible
continuation over one band width, together with the family (1),
is enough for the packet vanishing.
