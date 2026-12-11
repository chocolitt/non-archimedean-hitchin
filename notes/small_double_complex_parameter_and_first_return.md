# Small-double Hom families and the first complex-action return

September 2, 2026.

The global small double does give actual parameterized Hom complexes.
The sheaf-quantization theorem even permits a contractible
two-dimensional parameter space. What it does not provide is the
contact family whose parameter would be the complex Liouville action.
The natural rotated-phase family fails to descend to the fixed circle
unless all complex periods vanish.

There is also a useful positive construction: the entire labelled
diagonal residue has a global complex-value model with singular
values at the genuine periods. This shows concretely why constructing
a complex-valued coefficient object is weaker than constructing the
nullhomotopy required for the first extension.

## 1. The actual global objects supplied by the small double

Put \(N=X_{\mathbf R}\times S^1\). Let \(D_\epsilon\) be the
characteristic-two small-double sheaf obtained from
[Nadler--Shende, Theorem 7.17](https://arxiv.org/pdf/2007.10154#page=34).
Its hypotheses are a closed Legendrian perturbable to finite position.
Here the compact lift is already in finite position, since its
projection has finite fibers. The theorem supplies an ambient
ordinary sheaf complex, not merely a microlocal object.

Retain the spatial coordinate in the real Hom construction. On
\(N\times\mathbf R_a\), let
\[
 q(x,s,a)=(x,s),\quad b(x,s,a)=(x,s-a),\quad
 r(x,s,a)=(x,a).
\]
Then
\[
 \mathcal E_\epsilon^{\mathrm{Re}}
   =Rr_*R\mathcal Hom(q^{-1}D_\epsilon,b^{-1}D_\epsilon)
       \quad\text{on }X_{\mathbf R}\times\mathbf R_a
 \tag{1}
\]
is globally defined before any \(B\)-lattice \(F\) is glued.
The map \(r\) is proper, with circle fibers.
Pushing further over the compact \(X\) gives the complex in
[the earlier action audit](complex_action_obstruction_complex_audit.md),
§2. Its possible nonzero parameter conormals occur at
\[
                  a\in\mathbf Z\cup(\mathbf Z\pm2\epsilon).
 \tag{2}
\]
These are the real returns of the two Reeb translates.

More generally, suppose a **global** contact isotopy family
\(\Phi_u\) has been specified for \(u\) in a contractible manifold
\(P\), with \(\Phi_{u_0}=\mathrm{id}\). Its homogeneous symplectic
lift has a kernel
\[
                       K_\Phi\in D(k_{N\times N\times P}).
 \tag{3}
\]
This is the existence and uniqueness theorem of
[Guillermou--Kashiwara--Schapira, Theorem 3.7 and Remark 3.9](https://webusers.imj-prg.fr/~pierre.schapira/ResPapers/KGSDuke.pdf#page=24).
Remark 3.9 explicitly allows a smooth contractible parameter
manifold, so a small disc in \(\mathbf C\) is allowed.

With projections \(p_{1P}:N\times N\times P\to N\times P\) and
\(p_2:N\times N\times P\to N\), form
\[
 D_\Phi=Rp_{1P!}(K_\Phi\otimes p_2^{-1}D_\epsilon),\qquad
 \mathcal E_\Phi
    =Rr_{P*}R\mathcal Hom(q_P^{-1}D_\epsilon,D_\Phi).
 \tag{4}
\]
Here \(r_P:N\times P\to X_{\mathbf R}\times P\) forgets the circle.
Compactness makes the displayed spatial projections proper.
Kernel restriction and composition give actual maps and their
coherences. Formula (4) is therefore a genuine global construction
whenever its contact-family input has been supplied.

Its characteristic equations describe intersections of the original
double with \(\Phi_u\) of that double, together with the Hamiltonian
parameter covectors. They are not automatically the full complex
difference equations of the local Milnor phases.

## 2. Reeb kernels do not acquire complex action by adding a parameter

For a Reeb-only family \(T_{\tau(a,b)}\) with \(\tau\) a
submersion, formula (4) is the pullback of (1) by \(\tau\).
In particular the
trivial extension to \(\mathbf C\) is
\[
                \mathcal E_\epsilon^{\mathrm{dummy}}
                    =\operatorname{Re}^{-1}
                         \mathcal E_\epsilon^{\mathrm{Re}}.
 \tag{5}
\]
Its return singularities lie on real hypersurfaces
\(\operatorname{Re}z=n,n\pm2\epsilon\), not at isolated complex
period points. A generic ray with positive real component still
crosses those hypersurfaces.

The same issue persists for a smooth reparametrization satisfying
\(\tau(a,0)=a\). Near \((n,0)\), one has
\(\partial_a\tau=1\), so the level \(\tau=n\) is a smooth curve.
Thus a second Reeb parameter cannot turn the real return into the
desired isolated complex-action singularity.

Adding a universal coefficient local system to \(D_\epsilon\)
retains the corresponding coefficient transport in (1)--(4).
It does not change this parameter geometry or supply the missing
contact isotopy.

## 3. The explicit obstruction to the natural rotated-phase family

Write \(P_\gamma=\int_\gamma\lambda_Y=u_\gamma+iv_\gamma\).
Locally, the rotated phases and covectors are
\[
       \phi_\theta=\operatorname{Re}(e^{-i\theta}S),\qquad
       p_\theta=\operatorname{Re}(e^{-i\theta}\lambda).
 \tag{6}
\]
They define local Legendrians. To obtain a Legendrian of the
**same** \(S^1\)-contactification, the periods must satisfy
\[
 \operatorname{Re}(e^{-i\theta}P_\gamma)
          =u_\gamma\cos\theta+v_\gamma\sin\theta
                         \in\mathbf Z
 \quad\text{for every }\gamma.
 \tag{7}
\]
For a continuous family through \(\theta=0\), the integer in (7)
must be constant. Its first and second derivatives at zero give
\[
                              v_\gamma=0,\qquad u_\gamma=0.
 \tag{8}
\]
Therefore a rotated-phase family on an interval of angles in the
fixed circle contactification requires all complex periods to
vanish. The original integrality of their real parts is insufficient.

This is not the square-root obstruction in another guise. For
example \(Y=\operatorname{graph}(dz)\) over
\[
       X=E\times\mathbf P^1,\qquad
       E=\mathbf C/(\mathbf Z+iT\mathbf Z)
 \tag{9}
\]
has an explicit rank-one circle lattice and trivial relative
canonical bundle. Its periods \(1,iT\) nevertheless violate (7)
for a small nonzero angle. The rotated-phase contact-family
route fails even in this unobstructed example.

On a sufficiently large cover the local phases in (6) can be
made single-valued. The deck transformation associated to
\(\gamma\) then translates the real contact coordinate by
\(u_\gamma\cos\theta+v_\gamma\sin\theta\).
It is not the original fixed integer circle action. Descending
its kernel with the required original real-cap comparison would
be an additional construction.

The calculation only excludes this natural isotopy input to
(4). It does not exclude a different global relative-cohomology
kernel carrying complex action.

## 4. An actual global complex model of the diagonal residue

There is no obstruction to constructing the following weaker
complex-value object. Let \(K=\pi_*k_Y\), and let \(\gamma\)
be one genuine period with \(\operatorname{Re}\gamma=1\).
On \(X_{\mathbf R}\times\mathbf C\), set
\[
 \mathcal D_\gamma=K\boxtimes J_\gamma,\qquad
 J_\gamma=j_!k_{\mathbf C\setminus\{\gamma\}}.
 \tag{10}
\]
It comes with the actual normalization triangle
\[
 \mathcal D_\gamma\longrightarrow p^{-1}K
                    \longrightarrow i_{\gamma*}K
                    \xrightarrow{+1}.
 \tag{11}
\]
Finite direct sums give any finite set of genuine first-period
labels, before their arithmetic specialization.

Proper pushforward over \(X\) is exactly
\[
 Rp_{\mathbf C*}\mathcal D_\gamma
                  =R\Gamma(Y,k)\otimes J_\gamma.
 \tag{12}
\]
Its only nonzero value conormals are at the genuine period
\(\gamma\). On \(X\times\mathbf C\) itself the coefficient
\(K\) can also have spatial singularities at the branch locus;
(10) is a model of the diagonal residue, not of the whole
ramified difference complex.

The original real-cap sections are likewise explicit:
\[
 R\Gamma(\{\operatorname{Re}z\le a\},\mathcal D_{\gamma,x})
       =
 \begin{cases}
 K_x,&a<1,\\
 0,&a\ge1 .
 \end{cases}
 \tag{13}
\]
The map at the jump is the one in (11), so its boundary
coefficient is precisely \(K\). Thus (10) globally retains the
first diagonal coefficient and its genuine imaginary period.
It needs neither \(F\) nor a global generating family.

Nevertheless (10)--(13) do not give a primitive of a class in
\(H^2(Y,k)\). On a ray from zero avoiding \(\gamma\), the restriction
of (10) is the constant, generally nonzero, coefficient \(K\).
The proper pushforward restricts to the constant complex
\(R\Gamma(Y,k)\). Noncharacteristic propagation identifies these
nonzero values; it does not make them zero.

Using the last term \(i_{\gamma*}K\) of (11) instead makes its
restriction to the generic ray zero. That change does not repair
the argument. Already for the circle label \(\gamma=1\), rotating
the original real ray away from that point is characteristic at
the initial crossing: the original return residue is \(K\),
whereas the avoided-ray restriction is zero. There is no
continuation isomorphism between them. Equivalently, rotating
the cap functional keeps a jump at
\(\operatorname{Re}(e^{-i\theta}\gamma)\); discarding the alignment
point is a different operation from preserving the real-cap
comparison.

This is a global ordinary-sheaf test, not a rank count or an
abstract stack of value germs.

## 5. The precise first-extension interface

The small double provides (1), and a specified contact family
would provide (4). The diagonal value refinement (10) already
exists. None of these constructions supplies all of the following:

1. A global complex-action refinement of the relevant relative
   piece of (1), with actual real-cap comparison to the first
   descended gain/Ext complex.
2. A lift of its **specified obstruction cocycle** through that
   comparison, retaining the genuine labels.
3. A relative initial nullhomotopy and parameter restriction maps
   which transport that lifted class without crossing a
   characteristic return.

The third condition cannot be replaced by just the support estimate
“the generic ray misses the periods”; equations (10)--(13) show why.
The first is not supplied by the real kernel theorem, and (7)
prevents the most direct rotated-family construction.

For the given arithmetic first quotient, the
[first-integer theorem](arithmetic_first_truncation_and_integer_obstruction.md)
identifies the actual class with
\(\alpha=c_1(\omega_{Y/X})\bmod2\).
If a package with the three stated properties were constructed,
its nullhomotopy would give a Čech primitive of \(\alpha\), hence
the first lift to the prescribed \(B/(t^2)\)-models. Conversely a
primitive of \(\alpha\) supplies that first ordinary correction;
it need not supply a particular complex contact-family model.

Thus complexification of a coefficient object is not itself
equivalent to the original gluing problem. The missing
class-carrying, relatively initialized comparison has exactly
the first-extension consequence at issue. No such comparison
has been obtained from the small double in this attempt.
