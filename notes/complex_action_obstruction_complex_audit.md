# A complex-action obstruction complex: available objects and the missing comparison

The proposed mechanism is to realize the descent obstruction at a finite
energy order in a constructible complex with a complex action coordinate,
push it to the action plane, and use a ray containing no nonzero periods.
The stationary-point calculation for a full difference generating
function supports this strategy. This note distinguishes that calculation
from the construction of the global complex to which it would apply.
The issue below persists with a single path class, independently of any
density of period groups.

## 1. A global coefficient sheaf already exists

The sheaves
\[
 \mathcal A_n=\mathscr J_i^n/\mathscr J_i^{n+1}
\]
from the global descent note are defined on all of \(X_{\mathbf R}\)
without a global quantization \(F\). Conjugation by a triple defect
\(c_{ijk}\in1+\mathscr J_i\) is the identity on these quotients, so the
local coefficient sheaves descend.

Thus the obstruction \(a_n\in H^2(X,\mathcal A_n)\) is a genuine global
class. There is no circularity in forming this coefficient sheaf.
What has not been supplied is a realization of this particular sheaf,
and of \(a_n\), by a relative complex carrying the proposed complex
action coordinate.

In particular, descent after forgetting an action coordinate does not
imply descent preserving that coordinate. Even the two sheaves
\(k_{\{c\}}\) and \(k_{\{c'\}}\) on \(\mathbf C\), for \(c\ne c'\), have
the same pushforward \(k\) to a point and are not isomorphic on the
action plane.

## 2. A second noncircular object: the small-double Hom complex

There is also a genuine global starting object on
\(N=X_{\mathbf R}\times S^1\).
[Nadler–Shende, Theorem 7.17, v4](https://arxiv.org/pdf/2007.10154)
gives a right inverse to microlocalization for a sufficiently small
double of a closed Legendrian in finite position. It applies to the
compact lift here and the given characteristic-two microlocal object.
The theorem uses constructible sheaf theory. The coefficient conventions
allow complexes of \(\mathbf F_2\)-vector spaces.

Denote the resulting sheaf by \(D_\varepsilon\), with nonzero
microsupport on the two translates \(\Lambda+\varepsilon\) and
\(\Lambda-\varepsilon\). On \(N\times\mathbf R_a\) put
\[
 q(m,a)=m,\qquad b(m,a)=T_{-a}(m),\qquad p(m,a)=a,
\]
where \(T_a\) translates the original circle coordinate. Then
\[
 \mathcal R_\varepsilon
   =Rp_*R\mathcal Hom(q^{-1}D_\varepsilon,b^{-1}D_\varepsilon)
 \tag{1}
\]
is an actual global sheaf complex. Since \(N\) is compact, \(p\) is
proper. Away from chord parameters, its invariance under translation
is the usual noncharacteristic deformation statement.

For this real family, stationarity requires equality of the endpoint
cotangent vectors and of their cotangent scaling. Embeddedness of
\(Y\subset T^*X\) makes the endpoints equal. The possible nonzero
parameter conormals therefore occur only at
\[
 a\in\mathbf Z\ \cup\ (\mathbf Z+2\varepsilon)\
                   \cup\ (\mathbf Z-2\varepsilon).
 \tag{2}
\]
These are the real Reeb-return parameters of the two copies.

This construction is useful, but it has a real translation parameter.
It does not supply a refinement in which a chord is assigned the
integral of the complex Liouville form along a path in \(Y\).
Nor has its relevant relative piece been identified with
\(\mathcal A_n\). A generic ray in the complex action plane cannot
be applied directly to (1).

## 3. The full difference-function stationary calculation

For local generating families \(S_i(x,z)\), \(S_j(x,w)\), set
\[
 H(x,z,w)=S_i(x,z)-S_j(x,w)+c.
\]
On their full smooth auxiliary space,
\[
 dH=0
 \quad\Longleftrightarrow\quad
 \partial_zS_i=0,\quad
 \partial_wS_j=0,\quad
 \partial_xS_i=\partial_xS_j.
 \tag{3}
\]
Thus an interior critical point has equal endpoint spectral
covectors, hence equal endpoints in the embedded \(Y\).
If \(c\) records an actual path class, its resulting action on the
diagonal is a complex period.

The desired diagonal-only statement is therefore correct for these
interior critical points. It must be established for a global
relative-cohomology complex with controlled auxiliary boundaries,
not merely for the critical-value function on the finite endpoint
correspondence.

## 4. A proper finite endpoint map can have a false critical value

Consider the local Airy generating function
\[
 S(x,z)=xz-z^3/3
\]
and a separate local graph with generating function \(ax-c\), where
\(a\ne0\). Their full difference is
\[
 H(x,z)=xz-z^3/3-ax+c.
\]
It has derivatives
\[
 \partial_xH=z-a,\qquad \partial_zH=x-z^2.
\]
On a sufficiently small neighborhood of \((x,z)=(0,0)\),
\(\partial_xH\ne0\), so there is no critical point.
The two endpoint covectors are \(z\) and \(a\), and are distinct there.

On the finite endpoint correspondence, however, one imposes \(x=z^2\)
before differentiating. The critical-value difference becomes
\[
 h(z)=c+\frac23z^3-az^2,\qquad h'(z)=2z(z-a).
 \tag{4}
\]
It has a nondegenerate critical point at \(z=0\), with value \(c\).
As a holomorphic map germ it is a finite double cover of a small disc
about \(c\), hence proper after choosing sufficiently small source
and target neighborhoods. Its constant-sheaf pushforward has rank two
off \(c\) and rank one at \(c\), also with \(\mathbf F_2\)-coefficients.
It is singular at \(c\).

This is a false critical value for the intended Hom problem: the
covectors at its endpoints are \(0\) and \(a\ne0\).
The value \(c\) can lie on the chosen positive ray. The example uses
one local action label and a finite proper map, so bounded homotopy
finiteness does not remove it.

Consequently, replacing the full difference generating function by
the finite endpoint space with constant coefficients is invalid.
The correct relative/Milnor coefficient data must cancel this
ramification contribution. Constructing that coefficient complex
globally is part of the task.

## 5. What bounded-energy finiteness accomplishes

The bounded-energy tree lemma gives finitely many relative homotopy
classes over each root chart, and finitely many analytic action
functions \(q_\gamma\) whose level loci contain the possible walls.
This removes an infinite-label problem at a fixed energy cutoff.

It does not identify the required Hom complex with the constant sheaf
on those carriers, as (4) demonstrates. Nor does it give properness of
a space of actual trees within each homotopy class, or the cancellation
of boundary terms introduced when replacing trees by local Milnor
domains.

Properness of projection to the action plane would be automatic once
the desired complex were defined on \(X\times\mathbf C\), since \(X\)
is compact. But its claimed microsupport bound must still be proved.
For a simple illustration of the boundary issue, the map \(z\mapsto z\)
has no critical points, whereas the pushforward of the constant sheaf
on a closed disc is singular along the boundary circle. Properness
does not remove singularities contributed by the boundary conditions.

## 6. The exact additional theorem that would make the argument work

At each cutoff one needs a global relative complex
\(\mathcal C_n\) on \(X\times\mathbf C\), with the following specified
properties:

1. Its relative sections on the chosen action window compute the
   obstruction coefficient complex, carrying the actual class \(a_n\)
   to the class one intends to contract.
2. The local presentations use full difference generating functions
   and descend with their complex action labels and relative
   auxiliary-boundary conditions.
3. After proper pushforward to \(\mathbf C\), the relevant relative
   piece has no singularities on the positive ray except the allowed
   complex periods.
4. The relative piece has a specified zero initial value.

Under these conditions, noncharacteristic propagation along a
period-avoiding segment does make that relative piece zero, so its
obstruction class vanishes. This part is a valid sheaf-theoretic
mechanism.

The fourth condition is essential: a locally constant sheaf on a ray
need not vanish. For example, proper projection
\(Z\times\mathbf C\to\mathbf C\), with \(Z\) compact, sends the constant
sheaf to the constant complex \(R\Gamma(Z,k)\), although the projection
has no critical values.

Presently \(\mathcal A_n\) and the real small-double complex (1) are
available without \(F\). The comparison and complex-action refinement
in items 1--3 have not been constructed. Finite-order properness alone
does not imply them, and the Airy calculation rules out the most
direct replacement by an endpoint/action carrier sheaf.
