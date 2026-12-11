# The explicit quintic exponential module: Fourier rank and point quotients

Date: 2026-09-06.

This note computes two invariants of one **specified algebraic \(D\)-module**.
It does not classify clean regular holonomic microdifferential modules on the
quintic cone. In particular, it does not prove that the quintic cone is
excluded from the harmonic-building construction.

Let
\[
 D=\mathbb C[a,b]\langle\partial_a,\partial_b\rangle,\qquad
 U=\{a\ne0\}\subset\mathbb A^2,
 \qquad \phi=-\frac{b^5}{3a^3}.
\]
For \(\alpha\in\mathbb C\), write \(L_\alpha=\mathcal O_Uv\) for the
rank-one connection specified by
\[
 \partial_av=\left(\frac{\alpha}{a}+\frac{b^5}{a^4}\right)v,
 \qquad
 \partial_bv=-\frac{5b^4}{3a^3}v.                         \tag{1}
\]
The notation \(v=a^\alpha e^\phi\) denotes these algebraic differential
equations; it does not require an algebraic function \(a^\alpha\).
For the open immersion \(j:U\hookrightarrow\mathbb A^2\), put
\[
 N_\alpha=j_*L_\alpha
          =\mathbb C[a,b,a^{-1}]v,\qquad
 M_\alpha=j_{!*}L_\alpha\subset N_\alpha.                \tag{2}
\]
All direct images and Fourier transforms in this note are algebraic.

## 1. The precise result

Let \(\delta_0=D/(Da+Db)\) be the simple module supported at the origin.
Let \(\mathcal F\) be either consistent sign convention for algebraic
Fourier transform; its generic rank is independent of that choice.

**Proposition.** The following statements hold.

1. The quotient \(N_\alpha/M_\alpha\) is supported at the origin and is
   isomorphic to \(\delta_0^{\,m_\alpha}\).
2. For every \(\alpha\), \(m_\alpha\le1\). More precisely,
   \[
   m_\alpha=0
   \quad\text{if}\quad
   \alpha\notin\tfrac15\mathbb Z
   \quad\text{or}\quad \alpha\in\mathbb Z.               \tag{3}
   \]
   We do not assert equality \(m_\alpha=1\) in the remaining cases.
3. One has
   \[
   \operatorname{rk}\mathcal F(N_\alpha)=4,\qquad
   \operatorname{rk}\mathcal F(M_\alpha)=4-m_\alpha\ge3. \tag{4}
   \]
   Thus the second rank is exactly \(4\) in the cases covered by (3).

The proof uses holonomic direct image and minimal extension, Fourier
transform, Kashiwara's equivalence for a closed embedding, and the
one-dimensional algebraic de Rham index formula. The necessary versions
are identified in Section 6. The recurrence giving the point-quotient
bound is explicit.

## 2. There is no divisorial quotient away from the origin

Holonomic direct image gives a coherent holonomic \(N_\alpha\).
The connection \(L_\alpha\) is simple, and \(M_\alpha\) is its unique
simple submodule in \(N_\alpha\). The quotient is supported on \(a=0\).

For a sufficiently large integer \(K\), the element
\[
 v_K=a^{-K}v
\]
generates \(N_\alpha\) as a \(D\)-module. Indeed, choose finitely many
\(D\)-generators of \(N_\alpha\), express them as Laurent-polynomial
multiples of \(v\), and bound their denominators by \(a^K\).
Each chosen generator is then an \(\mathbb C[a,b]\)-multiple of \(v_K\).
Increasing \(K\) preserves the generating property.

The relation
\[
 \left(a^4\partial_a-(\alpha-K)a^3-b^5\right)v_K=0       \tag{5}
\]
rules out a nonzero quotient supported on \(a=0\), after inverting \(b\).
Here is the nilpotence argument, including its dependence on the support
condition. By Kashiwara's equivalence, a module supported on \(a=0\)
has, locally in \(b\), the form
\[
 \mathbb C[\partial_a]\otimes Q
\]
with \(a\) acting as \(-\partial/\partial(\partial_a)\).
The operator
\[
 T=a^4\partial_a-(\alpha-K)a^3
\]
strictly lowers the \(\partial_a\)-degree by \(3\), so it is locally
nilpotent. It commutes with multiplication by \(b\).
Consequently \(T-b^5\) is invertible on each vector after \(b\) is
inverted: the inverse is the finite geometric series in \(b^{-5}T\).
Thus (5) forces the image of \(v_K\) to vanish in every such quotient.
Since \(v_K\) generates, that quotient is zero.

Applying this to \(N_\alpha/M_\alpha\) proves
\[
 \operatorname{Supp}(N_\alpha/M_\alpha)\subset\{0\}.     \tag{6}
\]
Kashiwara's equivalence at a point identifies coherent point-supported
\(D\)-modules with finite-dimensional complex vector spaces. Therefore
\[
 N_\alpha/M_\alpha\simeq\delta_0^{\,m_\alpha}.           \tag{7}
\]
In particular,
\[
 m_\alpha\le\dim_\mathbb C
             \operatorname{Hom}_D(N_\alpha,\delta_0).  \tag{8}
\]
This argument concerns quotients of the meromorphic extension. It does
not assert that an arbitrary module on the divisor is semisimple.

## 3. The elementary point-quotient bound

In addition to (5), the generator \(v_K\) satisfies
\[
 Qv_K=0,\qquad Ev_K=5(\alpha-K)v_K,
\]
where
\[
 Q=b^4+\frac35a^3\partial_b,\qquad
 E=5a\partial_a+3b\partial_b.                            \tag{9}
\]
Use the polynomial model
\[
 \delta_0=\mathbb C[\xi,\eta]\delta,\qquad
 \partial_a=\xi,\quad \partial_b=\eta,\quad
 a=-\partial_\xi,\quad b=-\partial_\eta.
\]
The operators in (9) become
\[
 E=-5\xi\partial_\xi-3\eta\partial_\eta-8,\qquad
 Q=\partial_\eta^4-\frac35\eta\partial_\xi^3.             \tag{10}
\]
Any map \(N_\alpha\to\delta_0\) is determined by the image \(f\) of
\(v_K\). Equations (9)--(10) require
\[
 f=\sum_{5i+3j=w}c_{ij}\xi^i\eta^j,\qquad
 w=5K-5\alpha-8,\qquad Qf=0.                            \tag{11}
\]
If \(5\alpha\notin\mathbb Z\), no such monomials exist.

Suppose now that \(5\alpha\in\mathbb Z\), and increase \(K\) sufficiently.
The nonnegative solutions of \(5i+3j=w\), when nonempty, form one chain
\[
 (i_t,j_t)=(i_0+3t,j_0-5t),\qquad 0\le t\le L,
 \qquad 0\le i_0\le2,\quad 0\le j_L\le4.                \tag{12}
\]
If \(c_t\) denotes the coefficient at \((i_t,j_t)\), the equation \(Qf=0\)
gives, for \(0\le t<L\),
\[
 (j_t)_4c_t-\frac35(i_{t+1})_3c_{t+1}=0.               \tag{13}
\]
The notation \((x)_d=x(x-1)\cdots(x-d+1)\) denotes a falling factorial.
Both coefficients in (13) are nonzero: \(j_t\ge5\) and \(i_{t+1}\ge3\).
Therefore all \(c_t\) are determined by one coefficient, and the solution
space of (11) has dimension at most one.

At the final endpoint there is the additional equation
\[
 (j_L)_4c_L=0.                                         \tag{14}
\]
If \(\alpha\in\mathbb Z\), then \(w\equiv2\pmod5\), so
\(3j_L\equiv2\pmod5\), whence \(j_L=4\). Equation (14)
then forces every coefficient to vanish.

This proves (3) and the bound \(m_\alpha\le1\). We used only two
annihilators, so the argument is an upper bound; it deliberately makes
no claim that a solution of (11) satisfies the entire annihilator of
\(v_K\).

## 4. Fourier rank of the meromorphic extension

Fix generic nonzero \(\xi_0,\eta_0\in\mathbb C\).
The fiber computation for algebraic Fourier transform uses the de Rham
complex on \(U\) of
\[
 a^\alpha
 \exp\left(-\frac{b^5}{3a^3}+\xi_0a+\eta_0b\right).      \tag{15}
\]
Changing both signs of the linear terms only changes the Fourier
convention.

First take relative de Rham cohomology in the \(b\)-direction.
The operator on \(\mathbb C[a,a^{-1}][b]\) is
\[
 \partial_b-\frac{5b^4}{3a^3}+\eta_0.                   \tag{16}
\]
Its kernel is zero by comparison of the largest \(b\)-degree.
Its cokernel is free of rank \(4\) over \(\mathbb C[a,a^{-1}]\), with
representatives \(1,b,b^2,b^3\): division by the leading term in (16)
reduces every polynomial to degree at most \(3\), and no nonzero
polynomial of that degree lies in the image. Thus the relative
cohomology is concentrated in ordinary de Rham degree \(1\).
Write \(\mathcal A\) for the resulting rank-four connection on
\(\mathbb G_{m,a}\), including the factors \(a^\alpha e^{\xi_0a}\).

To determine its slopes, pull back by \(a=t^5\) and set \(b=t^3y\).
The \(b\)-dependent phase becomes
\[
 -\frac{y^5}{3}+\eta_0t^3y.                            \tag{17}
\]
The relative form changes by \(db=t^3dy\); this and the Kummer factor
contribute only regular-singular factors in the \(t\)-direction.
Before the twist \(e^{\xi_0t^5}\), the rank-four connection is therefore,
up to a regular-singular rank-one tensor factor, the pullback under
\(x=\eta_0t^3\) of the ordinary Airy connection
\[
 \partial_x^4-\frac35x.                               \tag{18}
\]
For example, (18) follows directly by integrating the \(y\)-derivative
of the exponential in (17). The Airy connection is nonsingular at
finite \(x\) and has four slopes \(5/4\) at infinity.

Consequently the untwisted connection in the \(a\)-variable is regular
singular at \(0\) and has slopes \(3/4\) at infinity: the pullback to
\(t\) multiplies these slopes by \(5\), while the Airy pullback
multiplies \(5/4\) by \(3\). Tensoring by \(e^{\xi_0a}\), with
\(\xi_0\ne0\), changes all four slopes at infinity to \(1\).
Indeed, its degree-one exponential term dominates the former
degree-\(3/4\) exponential terms after ramification. Thus
\[
 \operatorname{irr}_0(\mathcal A)=0,\qquad
 \operatorname{irr}_\infty(\mathcal A)=4.               \tag{19}
\]
This holds for every \(\alpha\).

The algebraic curve index formula gives
\[
 \chi_{\mathrm{dR}}(\mathbb G_m,\mathcal A)
 =4\chi_{\mathrm{dR}}(\mathbb G_m)
  -\operatorname{irr}_0(\mathcal A)
  -\operatorname{irr}_\infty(\mathcal A)
 =-4.                                                  \tag{20}
\]
There is no \(H^0\), since the formal connection at infinity has only
positive slopes, and no \(H^2\), since the curve is affine. Hence its
\(H^1\) has dimension \(4\). Taking account of the relative
\(b\)-cohomology in degree \(1\), the two-variable de Rham complex
in (15) has cohomology only in degree \(2\), of dimension \(4\).

The Fourier transform is an exact equivalence of Weyl-algebra modules.
At a generic dual point its derived fiber is computed by this
exponential de Rham complex, shifted by \(2\). One can also see this
fiber formula directly from the Koszul complex for the commuting
operators \(\partial_a+\xi_0,\partial_b+\eta_0\).
It follows that
\[
 \operatorname{rk}\mathcal F(N_\alpha)=4.              \tag{21}
\]
This proof imposes no nonresonance condition on \(\alpha\).

Fourier transform sends \(\delta_0\) to the rank-one trivial connection.
Applying its exactness to (7) and taking generic ranks yields (4).

## 5. What this does and does not exclude

The calculation proves that the specified minimal exponential extension
never has Fourier rank \(1\), for any of the five characters
\(\alpha\in\frac15\mathbb Z/\mathbb Z\).

There are two independent missing comparisons before this can be used
as a quintic-cone exclusion.

First, a general clean regular holonomic microdifferential object has
not been proved to algebraize to one of the particular modules
\(M_\alpha\). Even an algebraization and a homogeneous characteristic
support statement do not alone identify its restriction to \(a\ne0\)
with the ordinary rank-one connection (1). A separate control of the
filtration, rank, and possible additional irregular exponential terms
would be needed.

Second, ordinary Fourier rank is not automatically the generic
projection degree of a Bernstein characteristic cycle. For example,
\[
 D_{\mathbb A^1}/D_{\mathbb A^1}(\partial_x-3x^2)
\]
has ordinary \(D\)-rank \(1\), whereas its Bernstein associated graded
support is the vertical line \(x=0\), with multiplicity \(2\).
Its projection to the \(x\)-line has generic degree zero.
Thus a comparison of generic ranks with a nonfinite projection of
Bernstein support is not a formal rule.

This issue is relevant here: the projection
\[
 Y_5=\{(u^5,u^4v,uv^4,v^5)\}\longrightarrow
       \mathbb A^2_{c,d}
\]
is generically birational, but it is not finite, since its fiber over
\((0,0)\) contains the \(a\)-axis. Therefore (4), by itself, does not
prove that a Bernstein characteristic cycle contains a fiber plane of
multiplicity at least \(2\), or any particular extra component.

The exact remaining assertion would be a theorem relating a clean,
suitably equivariant quantization to this exponential model **and**
relating its permitted Bernstein support to its Fourier rank. Neither
assertion is assumed here. No arithmetic-building exclusion follows
from this note alone.

## 6. Primary mathematical references used

- Hotta--Takeuchi--Tanisaki, *D-modules, Perverse Sheaves, and
  Representation Theory*: Theorem 1.6.1 and Example 1.6.4 (Kashiwara
  equivalence and modules supported at a point); Theorem 3.2.3
  (algebraic holonomic direct images); Section 3.2.2 and Proposition
  3.2.7 (Fourier transform and holonomicity); Definition 3.4.1 and
  Theorem 3.4.2 (minimal extension of a simple holonomic module).
  [Author-text PDF](https://www.math.utah.edu/~ptrapa/math-library/hotta-kashiwara/hotta-kashiwara-book.pdf).

- Hohl--Jakob, *Stokes matrices for Airy equations*, introduction and
  Section 3: the equation \(\partial^n-x^m\) has a single slope
  \((n+m)/n\) at infinity and no finite singularity. We use only
  \(n=4,m=1\), up to constant rescaling.
  [Primary preprint](https://arxiv.org/abs/2103.16497).

- André--Baldassarri--Cailotto, *De Rham Cohomology of Differential
  Modules on Algebraic Varieties*, second edition, Chapter VII,
  Theorem 24.1.3, equation (24.1.4): the algebraic de Rham Euler
  characteristic on a smooth curve is rank times the curve Euler
  characteristic minus the sum of boundary irregularities.
  [Chapter VII](https://www.research.unipd.it/retrieve/b2943195-0394-4378-8d42-489a1c901077/AnBaCa-DRCofDMonAV-2020-c7.pdf).

