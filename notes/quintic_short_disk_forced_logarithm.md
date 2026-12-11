# The logarithmic term forced by the shortest quintic boundary problem

Date: 2026-09-05.

This is a necessary asymptotic calculation for the holomorphic disk
problem in [the reflection note](monomial_cone_zero_moment_disk_exclusion.md).
It does not prove that a disk exists or compute its signed count. It
shows that an ansatz analytic at the positive puncture for the quadratic
invariant cannot describe an exact quintic disk.

## 1. Normalizations

Let \(n\geq5\) be odd, \(\kappa=n/(n-2)\), and use the cone,
metric, complex structure \(J\), and coordinates \(Z,W,B,C\) of
the reflection note. Put
\[
\alpha=\frac1{n-1},\qquad \zeta=ZW,
\qquad \mathcal Q=nZW+(n-2)BC.
\]
Suppose the holomorphic map \(f:\mathbb H\to(\mathbf C^4,J)\)
has boundary in \(Y_n\setminus\{0\}\), satisfies the uniform
shortest-chord asymptotic
\[
f(z)=z^\alpha(v+o(1)),\qquad \|v\|=1,
\tag{1}
\]
on the closed upper half-plane at infinity, and has constant
\(\mathcal Q\circ f=\lambda>0\). The branch of \(z^\alpha\)
has arguments in \([0,\pi]\). Positive radial dilation normalizes
\(\lambda\), and an independent positive dilation of the source
normalizes the leading vector's norm, so these conventions are
compatible.

On the real boundary write
\[
U=|u|^2,\qquad V=|v_{\mathrm{par}}|^2,
\qquad U=\rho e^s,quad V=\rho e^{-s},\quad s>0.
\]
Here \(v_{\mathrm{par}}\) is the second normalization parameter of
the cone, distinguished from the leading vector \(v\) in (1).
The exact boundary identities are
\[
\begin{aligned}
\lambda&=2n\rho^n\cosh s\,\sinh((n-1)s),\\
\operatorname{Re}\zeta
&=\rho^n\sinh(ns)
 =\frac{\lambda}{2n}
       \bigl(1+\tanh s\,\coth((n-1)s)\bigr),\\
\|f\|^2&=2\rho^n
       \bigl(\cosh(ns)+\kappa\cosh((n-2)s)\bigr).
\end{aligned}
\tag{2}
\]

## 2. The exact leading boundary tail

As \(x\to\pm\infty\), equation (1) makes \(\|f(x)\|\)
tend to infinity. The fixed value of \(\lambda\) in (2) then
forces \(s\to0\). Indeed, the ratio of the first and third
expressions in (2) is bounded away from zero when \(s\) is bounded
away from zero. For large \(s\) it has a positive limit as well.

Taylor expansion at zero gives
\[
\begin{aligned}
\lambda&=2n(n-1)\rho^n s\,(1+O(s^2)),\\
\operatorname{Re}\zeta-\frac{\lambda}{2(n-1)}
&=\frac{\lambda(n-2)}{6(n-1)}s^2+O(s^4),\\
\|f\|^2&=\frac{4(n-1)}{n-2}\rho^n(1+O(s^2)).
\end{aligned}
\tag{3}
\]
Combining these expressions, then using (1), proves the two-sided
boundary asymptotic
\[
\boxed{\quad
\operatorname{Re}\zeta(f(x))-\frac{\lambda}{2(n-1)}
\sim C_n\,|x|^{-\beta},
\qquad
\beta=\frac4{n-1},\quad
C_n=\frac{2\lambda^3}{3n^2(n-1)(n-2)}.
\quad}
\tag{4}
\]
The coefficient is the same at the two ends, since the Reeb flow
preserves the metric and the leading vector is normalized to length
one. In particular, for \(n=5\) and \(\lambda=1\),
\[
\operatorname{Re}\zeta(f(x))-\frac18
\sim\frac1{450|x|}.
\tag{5}
\]

## 3. Poisson extension forces a logarithmic scale

The strip bound in the reflection note makes
\[
h(z)=\operatorname{Re}\zeta(f(z))-\frac{\lambda}{2(n-1)}
\]
a positive bounded harmonic function on \(\mathbb H\), continuous
at every finite boundary point. It is the Poisson extension of its
boundary values:
\[
h(iy)=\frac1\pi\int_{\mathbf R}
       \frac{y}{x^2+y^2}h(x)\,dx.
\tag{6}
\]
There is no additional harmonic term supported at the point infinity:
boundedness excludes it. Equivalently, map to the disk and use
uniqueness of bounded harmonic functions with prescribed boundary
values almost everywhere.

For the quintic, insert (4) with \(\beta=1\) into (6). The
integral over \(1\ll |x|\ll y\) contributes
\(2C_5\log y/(\pi y)\); the fixed compact part contributes
\(O(1/y)\), and the part with \(|x|\) comparable to or larger
than \(y\) also contributes \(O(1/y)\). Bounding the relative
error in (4) outside an arbitrarily large fixed interval gives
\[
\boxed{\quad
\operatorname{Re}\zeta(f(iy))-\frac{\lambda}{8}
\sim\frac{\lambda^3}{225\pi}\frac{\log y}{y}.
\quad}
\tag{7}
\]
Thus a holomorphic extension of \(\zeta\circ f\) across the
puncture in the coordinate \(w=1/z\) is impossible. A bounded
holomorphic extension there would have a convergent Taylor series;
its real part along \(z=iy\) cannot have the nonzero leading
asymptotic (7). The same observation rules out a convergent expansion
with only ordinary fractional powers and no logarithmic terms.

Equation (7) is the rigorous conclusion. It does not, by itself, prove
a full complex asymptotic expansion. A compatible model term is
\[
\frac{i\lambda^3}{225\pi}\frac{\log(-iz)}{z},
\]
with a branch on the upper half-plane: its real part has the tail
in (5) and the value in (7). Lower-order terms and the imaginary
constant still depend on the disk. No claim that this model term alone
solves the nonlinear boundary equations is made.

For odd \(n\geq7\), one instead has \(0<\beta<1\).
Scaling \(x=yt\) in (6), using (4), and applying dominated
convergence gives
\[
h(iy)\sim
\frac{C_n}{\cos(\pi\beta/2)}\,y^{-\beta}.
\tag{8}
\]
Here
\(\int_0^\infty t^{-\beta}/(1+t^2)\,dt
=\pi/(2\cos(\pi\beta/2))\).
The bounded boundary values control the shrinking interval near zero
in the scaled integral. The quintic is the critical exponent at which
this integral acquires a logarithm.

## 4. Consequence for the unfinished count

The forced logarithmic scale is compatible with the uniform leading
shortest-chord asymptotic; it is a lower-order correction. It therefore
cannot be used to rule out the disk by assuming that every strip-end
expansion contains only powers. Instead, an analytic construction or a
numerical ansatz for the remaining \(\mathcal Q=1\) problem must
allow the correction (7).

The signed count and its nonvanishing remain unknown. In particular,
this asymptotic calculation does not yet exclude the quintic from
building spectra or complete the unrestricted realization theorem.
