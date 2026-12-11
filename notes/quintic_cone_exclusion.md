# Excluding the isolated quintic cone

6 September 2026.

The missing Cohen--Macaulay implication can be avoided for this cone.
The following complex microlocal exclusion follows from the independently
checked equivariance and weight calculations linked below. The arithmetic
consequence uses a separate finite-type argument and has a large-prime,
fixed-front qualification.

## 1. The complex statement

Let
\[
 Y=\{(a,b,c,d)=(u^5,u^4v,uv^4,v^5)\}\subset\mathbf C^4,
 \qquad \Omega=da\wedge dd-\frac53db\wedge dc.
\]
Write \(V=\mathbf C^4\), and put
\(\lambda_{\rm rad}=\frac12\iota_E\Omega\), where
\(E=a\partial_a+b\partial_b+c\partial_c+d\partial_d\).
The real contactification is \(V\times\mathbf R_t\) with contact
form \(dt+\operatorname{Re}\lambda_{\rm rad}\), and the Legendrian
lift is \(Y\times\{0\}\).
By a clean rank-one microlocal extension we mean a finite constructible
complex-coefficient microsheaf germ in the real contactification whose
nonzero support is exactly the Legendrian lift of this whole germ, and
whose generic microstalk is one-dimensional in a single degree. We use
the canonical complex Maslov data. The condition refers to the full
germ, with multiplicity one; it is not a condition on one component of
a larger intersecting support.

**Theorem.** No such clean rank-one extension exists.

In particular the conclusion is stronger than the earlier exclusion
of the five Cohen--Macaulay spectral modules. It also excludes a
putative extension whose canonical symbol has a finite-colength defect
at the vertex. No reflexive replacement of a quantization lattice is
made in the proof.

## 2. Obtaining the equivariant lattice

Here are the microlocal inputs, with their proofs and primary sources
in [the comparison note](quintic_weight_one_microlocal_comparison.md)
and [the equivariant-lattice note](quintic_torus_equivariance_and_weight_lattices.md).

First, the action of weights \((3,2,-1,-2)\) preserves \(Y\) and
multiplies \(\Omega\) by its parameter. Its Liouville primitive differs
from the radial primitive by
\[
                        d\bigl(\tfrac52(ad-bc)\bigr),
\]
and the function in parentheses vanishes on \(Y\). Positive radial
transport globalizes a supported germ; the weight-one contactification
comparison then supplies an actual complex-contact enhancement with
constant extra angular local system. Microlocal Riemann--Hilbert gives
a regular holonomic microdifferential object if the proposed real
complex-coefficient extension exists.

Second, the symplectic torus
\[
 (a,b,c,d)\longmapsto(t^5a,t^3b,t^{-3}c,t^{-5}d)
\]
has Hamiltonian proportional to \(ad-bc\), which vanishes on \(Y\).
Its contact-isotopy transport therefore has zero time covector on the
support. The orbit circle lifts to the closed, nullhomotopic loop
\((u,v)\mapsto(tu,t^{-1}v)\) in \(\mathbf C^2\setminus\{0\}\).
The complex Maslov return is also trivial. Thus the transport supplies
genuine torus equivariance, not just an action of its universal cover.
It commutes with the weight-one comparison. The canonical regular
lattice is invariant under the resulting action.

Write \(Q\) for the associated formal quantization lattice and \(h\)
for its central parameter. It is coherent and \(h\)-torsion-free;
its symbol \(G=Q/hQ\) is torsion-free of rank one on \(Y\).
The normalization is \(\mathbf C^2/\mu _5\). Consequently, after
completion and choice of linearization,
\[
 G\hookrightarrow M_j,
 \qquad
 M_j=\{f\in\mathbf C[[u,v]]:f(\zeta u,\zeta v)=\zeta^j f(u,v)\},
\]
for some \(j\in\mathbf Z/5\), with finite-length quotient. Here
\(\mu _5\) is the group of fifth roots of unity and \(\zeta\) is
any primitive fifth root. The injection uses the reflexive hull
on the formal normalization; it does not assert that \(G\)
itself is reflexive.

In the following weight calculation, retain \(Q,G\) for their
completions at the cone vertex. Put \(Z=ad\). Each torus weight
space of \(M_j\) is free of rank one over \(\mathbf C[[Z]]\), because
the nonnegative exponents satisfying
\[
                  A-B=k,\qquad A+B\equiv j\pmod5
\]
differ successively by \((5,5)\). The same holds for \(G_k\), a
finite-colength submodule. Exact torus weight projections and complete
Nakayama then give
\[
                       Q_k\simeq R:=\mathbf C[[Z,h]]
                       \quad(k\in\mathbf Z).
\]

Use Weyl conventions
\[
 [d,a]=h,\qquad [c,b]=-\tfrac35h.
\]
The operator \(H=5(ad-bc)/h\) preserves \(Q\), since \(ad-bc\)
annihilates its symbol. Its difference from the infinitesimal torus
action is linear over the quantization algebra. On the connected
smooth rank-one locus it is a formal scalar. The equality extends
over the vertex: a nonzero coherent image supported only there would
violate the characteristic-dimension bound. Preservation of the
lattice puts the scalar in \(\mathbf C[[h]]\). Absorbing its sign
and the linearization shift into \(\lambda(h)\), we have
\[
                         H|_{Q_k}=\lambda(h)+k.
\]
This is established before vertex completion; scalarity of every
endomorphism of a completed singular module is not being asserted.

## 3. The incompatible recurrence

Choose an \(R\)-generator \(e_k\) of each weight space, and write
\[
 ae_k=A_k(Z,h)e_{k+5},\qquad
 be_k=B_k(Z,h)e_{k+3},\qquad
 \beta_k(h)=\frac{\lambda(h)+k}{5}.
\]
The relations \(ad=Z\) and \(bc=Z-\beta_kh\) imply, in the
unique factorization domain \(R\),
\[
 A_k=\text{unit}\cdot Z^{\epsilon_k},\qquad
 B_k=\text{unit}\cdot(Z-\beta_{k+3}h)^{\delta_k},
 \qquad \epsilon_k,\delta_k\in\{0,1\}.
\]
The index in the second formula comes from applying \(cb\) on
weight \(k\). Also \([Z,a]=ha\), so \(a f(Z)=f(Z-h)a\).
Thus \(ab=ba\) gives, up to units,
\[
 (Z-\beta_{k+8}h)^{\delta_k}Z^{\epsilon_{k+3}}
   =Z^{\epsilon_k}(Z-\beta_{k+8}h)^{\delta_{k+5}}.
\]
Unless \(\lambda(h)+k+8=0\) identically, the two prime factors
are distinct. It follows that
\[
                            \epsilon_{k+3}=\epsilon_k.
\]
There is at most one exceptional integer \(k\).

On the other hand, the classical symbol forces
\[
             \epsilon_k=0\quad(k\gg0),\qquad
             \epsilon_k=1\quad(k\ll0).
\]
For positive \(k\), a generator of \((M_j)_k\) is
\(u^{k+B_0}v^{B_0}\), with \(0\le B_0<5\); multiplication by
\(a=u^5\) carries it to the generator of weight \(k+5\).
For negative \(k\), use \(u^{A_0}v^{A_0-k}\), with
\(0\le A_0<5\). Multiplication by \(a\) is now \(Z\) times
the next generator. A finite-length quotient \(M_j/G\) changes
only finitely many weights, so these two tails persist.

The recurrence makes \(\epsilon_k\) constant on every residue
class modulo three except possibly the one containing the exceptional
edge. At least two classes therefore have equal values at their two
ends, contradicting the displayed tails. This proves the theorem.
The [full algebraic proof](quintic_torus_weight_obstruction.md)
retains the units and all completion hypotheses explicitly.

## 4. The arithmetic consequence and its scope

Fix the finite cotangent polarization
\[
 x=a+d,\quad y=b+2c,\quad p=(d-a)/2,\quad q=5(b-2c)/12.
\]
For this exact spectral model, a primitive of the tautological
one-form along \(Y\) is \(\Phi=(xp+yq)/2\).
The real front has height \(\operatorname{Re}\Phi\); its positive
conormal lift is a fixed semialgebraic germ.
An actual rank-five building norm map with this whole
multiplicity-one germ, or an already isolated rank-five norm block,
supplies an ordinary residue sheaf with stalk dimensions at most five,
clean support on that front, and generic microstalk of rank one.
Concretely this is an ordinary sheaf embedded in a constant
five-dimensional residue vector space, obtained from one adjacent
lattice interval. The rank bound refers to ordinary stalks, not
only to microstalks.

Choose a fixed finite Whitney triangulation adapted to the front and
its conormals. The bounded sheaf diagrams and the finitely many integral
Morse tests for their microsupport form a finite-type existence problem
over \(\mathbf Z\). Its complex fiber is empty by the theorem.
Its fibers can therefore be nonempty in only finitely many residue
characteristics. This is the
[fixed-triangulation transfer argument](finite_microsupport_tests_for_fixed_triangulation.md),
applied to a rank bound of five. The
[fixed-front arithmetic note](quintic_fixed_front_large_prime_exclusion.md)
supplies the common window, boundary conditions, and integral
Morse tests. The front itself is fixed real geometry; it is not
being reduced modulo a prime.

Consequently, for all sufficiently large residue primes, this fixed
whole multiplicity-one quintic model cannot arise from a building norm
map. The exceptional set is independent of the finite extension of
the residue field. This is an existence argument for a prime bound;
it does not compute that bound or settle the exceptional primes.

The complex microlocal exclusion is invariant under holomorphic
symplectic identification of germs. The fixed-front arithmetic proof
does not on its own make its prime bound uniform under arbitrarily
varying nonlinear contact transformations, or even under an unrestricted
family of different polarizations. Additional intersecting components
or larger generic multiplicities are also outside the statement.
