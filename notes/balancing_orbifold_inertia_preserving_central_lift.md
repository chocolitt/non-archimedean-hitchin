# Balancing orbifold inertia while preserving the central lifting obstruction

Date: 2026-09-05.

Exact orbifold inertia is stronger than what the spectral realization construction needs. One can change it to balanced inertia provided one retains the obstruction to the finite central lift after pullback. The calculation below gives a useful sufficient condition entirely on the orbicurve. It avoids any assertion that the original inertia satisfies the stronger local parabolic inequalities.

**Subsequent completion in positive coarse genus.** The [near-balanced theorem](near_balanced_orbicurve_spectral_realization.md) handles every local mismatch left by balanced inertia: moving one character changes only the determinant's required order, and the actual harmonic norm theorem forces this extra vanishing. Together with the [genus-one extension](genus_one_orbicurve_spectral_realization.md), this proves the factorization result in all ranks when the coarse genus is positive. The matching lemma below remains the topological input; its balanced-only restrictions do not remain restrictions on existence in these cases.

## 1. The class that must be retained

Let \(\mathcal C\) be an effective compact complex orbicurve, with coarse curve \(C\) and cone orders \(m_i\geq2\). Let \(P_0\) be a complex projective orbifold bundle of rank \(r\), and choose a genuine orbifold \(\mathrm U(r)\)-lift \(V_0\). Such lifts exist in this situation, as explained in [the arbitrary-rank criterion](arbitrary_rank_orbicurve_local_inertia_criterion.md).

Normalize the obstruction class for \(\mathrm{SL}_r\to\mathrm{PGL}_r\) by
\[
 w(P_0)=c_1(\det V_0)\pmod r
 \quad\text{in }H^2(\mathcal C,\mathbb Z/r).
 \tag{1}
\]
It is independent of the lift: tensoring by an orbifold line adds an \(r\)-fold first Chern class. Formula (1) follows directly by choosing local \(r\)-th roots of the determinant in projective transition functions.

Let \(T_i=\mathcal O_{\mathcal C}(x_i/m_i)\). Its fiber character is the standard character under the quotient convention \((z,v)\mapsto(\zeta z,\zeta v)\), and \(T_i^{m_i}\) is the pullback of \(\mathcal O_C(x_i)\). Write \(D_i=c_1(T_i)\) and let \(F\) be the pullback of the positive generator of \(H^2(C,\mathbb Z)\). Then topological orbifold line bundles have the presentation
\[
 H^2(\mathcal C,\mathbb Z)
 =\langle F,D_1,\ldots,D_n\mid m_iD_i=F\rangle.
 \tag{2}
\]
One can obtain (2) by cancelling the local characters with powers of the \(T_i\); the remaining line descends to \(C\), where its topological class is its degree. This is also the line-bundle description in [Nasatyr–Steer, Proposition 1.1(1) and Section 1B](https://arxiv.org/pdf/alg-geom/9504015).

At \(x_i\), write the fiber character multiplicities of \(V_0\) as \(n_{i,a}\), for \(0\leq a<m_i\), and set
\[
 A_i=\sum_{a=0}^{m_i-1}a\,n_{i,a}.
\]
For an appropriate coarse determinant degree \(d\),
\[
 c_1(\det V_0)=dF+\sum_i A_iD_i.
 \tag{3}
\]
Here one may use unreduced integer exponents \(A_i\); reducing an exponent modulo \(m_i\) simply changes \(d\).

**Matching lemma.** Suppose new inertia representations of rank \(r\) have determinant exponents \(A'_i\). There is a choice of their coarse determinant degree for which their projectivization has the same class (1) if and only if
\[
 A'_i\equiv A_i\pmod{\gcd(m_i,r)}
 \quad\text{for every }i.
 \tag{4}
\]

For sufficiency, write \(A'_i-A_i=r b_i+m_i c_i\) by Bézout. Choosing \(d'=d-\sum_i c_i\) makes the difference of (3) equal to \(r\sum_i b_iD_i\). For necessity, restrict the class to \(B\mu_{m_i}\). The reduction of its integral degree-two generator generates \(H^2(B\mu_{m_i},\mathbb Z/r)\simeq\mathbb Z/\gcd(m_i,r)\); the coarse degree restricts to zero. This proves (4).

The statement concerns the central obstruction, not equality of orbifold bundles: changing the actual inertia normally changes the latter.

## 2. Which obstruction classes admit balanced inertia?

Fix one cone order \(m\), and write \(r=qm+s\), with \(0\leq s<m\). A balanced inertia representation has multiplicity \(q+1\) on a subset \(S\subset\{0,\ldots,m-1\}\) of size \(s\), and multiplicity \(q\) elsewhere. Its determinant exponent is
\[
 A_{\mathrm{bal}}=q\frac{m(m-1)}2+\sum_{a\in S}a.
 \tag{5}
\]

If \(0<s<m\), the subset sums in (5) attain every integer in the interval
\[
 \left[\frac{s(s-1)}2,\frac{s(2m-s-1)}2\right].
 \tag{6}
\]
To see this, write the chosen increasing entries as \(a_j=(j-1)+b_j\), where \(0\leq b_1\leq\cdots\leq b_s\leq m-s\). Every integer \(N\in[0,s(m-s)]\) is the sum of such \(b_j\): writing \(N=sq_0+t\), with \(0\leq t<s\), take \(s-t\) entries equal to \(q_0\) and \(t\) equal to \(q_0+1\). The endpoint case \(q_0=m-s\) necessarily has \(t=0\). This proves (6).

There are \(s(m-s)+1\geq m\) consecutive integers in (6). Thus the balanced determinant exponents attain every residue modulo \(m\), and in particular every residue modulo \(\gcd(m,r)\).

If \(s=0\), equivalently \(m\mid r\), the balanced representation is unique as a multiset of characters. Its determinant exponent is forced modulo \(m\):
\[
 A_{\mathrm{bal}}\equiv\frac rm\frac{m(m-1)}2\pmod m.
 \tag{7}
\]
Consequently balanced inertia with the same local central obstruction exists exactly when the original exponent satisfies (7). Scalar twists do not change this condition, because they add \(r\) times a character exponent.

For example, \(r=4,m=2\) has balanced multiplicities \((2,2)\), with exponent zero modulo two. Multiplicities \((3,1)\) have exponent one. Adjusting the coarse determinant cannot make these two orbifold \(\mu_4\)-obstruction classes equal. This is an obstruction to this particular replacement on the orbicurve, not a counterexample to spectral realization.

No faithfulness condition on the chosen inertia representation is required: a flat bundle on the same effective orbicurve may have a kernel in its local inertia action.

## 3. Consequence for the orbicurve realization argument

Assume the setting of [the arbitrary-rank orbicurve criterion, Section 3](arbitrary_rank_orbicurve_local_inertia_criterion.md): coarse genus at least two, and a semisimple \(\mathrm{SL}_r(K)\)-representation on smooth projective \(X\) whose projectivization factors through \(f:X\to\mathcal C\). Let \(P_0\) be the complex reference projective orbifold bundle supplied by a coefficient embedding.

**Sufficient condition.** At each cone whose order \(m_i\) divides \(r\), suppose the determinant exponent of an orbifold \(\mathrm U(r)\)-lift of \(P_0\) satisfies (7). Then the prescribed spectral datum on \(X\) is realized by a semisimple complex \(\mathrm{SL}_r\)-local system. In particular, this holds if no cone order divides \(r\).

Indeed, Section 2 chooses balanced inertia matching every local residue (4), and Section 1 chooses a coarse determinant giving a projective bundle with \(w=w(P_0)\). For this new inertia the parabolic coefficient bounds are precisely the ordinary orbifold-invariance bounds \(\operatorname{ord}b_k\geq\lceil k/m_i\rceil\). The actual building differential satisfies these bounds without any comparison to the original, possibly unbalanced inertia.

Use generic parabolic BNR with these new weights and determinant, followed by parabolic nonabelian Hodge theory, exactly as in the linked criterion. It gives projectively flat orbifold bundles with the required generic spectra and with \(w=w(P_0)\). Since \(f^*w(P_0)=0\), each pulled-back flat projective connection has an \(\mathrm{SL}_r\)-lift. Properness of the zero-Chern Hitchin map on \(X\) then gives the prescribed, possibly singular or multiple, spectral limit. The local matrix, generic spectral, and nonabelian Hodge inputs remain those proved or cited in the linked criterion; this note supplies the additional topological and combinatorial reduction.

For an original \(\mathrm{GL}_r\)-representation, retain its reference flat determinant on \(X\). Equality of the pulled-back \(w\)-classes is exactly the required obstruction equality for the finite central map
\[
 \mathrm{GL}_r\longrightarrow\mathrm{PGL}_r\times\mathbb G_m,
 \qquad g\longmapsto([g],\det g).
\]
The pair of flat connections therefore lifts, and its scalar Higgs form can be adjusted as in Section 4 of the linked criterion. Full classification of the pulled-back topological projective bundle is unnecessary for either construction.

## 4. A broader existence statement when the reference class may be discarded

For existence of some complex linear realization, one may instead choose balanced inertia with central obstruction zero directly on \(\mathcal C\). In the matching lemma take the target local exponents to be zero and choose the coarse determinant accordingly.

If \(m\nmid r\), Section 2 always permits this. If \(m\mid r\), the forced exponent (7) is zero modulo \(m\) precisely when either \(m\) is odd or \(r/m\) is even. Thus the only obstruction to this particular zero-class balanced construction is a cone order satisfying
\[
 m\mid r,\qquad m\text{ even},\qquad r/m\text{ odd}.
 \tag{9}
\]
For even \(r\), the last two conditions are equivalently \(v_2(m)=v_2(r)\).

**Existence corollary.** Suppose the coarse genus is at least two and no cone order satisfies (9). Then every trace-free holomorphic orbifold spectral datum, after pullback to smooth projective \(X\), is realized by a semisimple complex \(\mathrm{SL}_r\)-local system. In particular, this holds in every odd rank, for every collection of cone orders.

The proof is the same generic balanced BNR construction and closed-image argument from Section 3, using \(w=0\). For a prescribed \(\mathrm{GL}_r\) spectral datum, split off its trace, realize the trace-free part, and tensor with the Higgs line \((\mathcal O_X,\operatorname{tr}(\theta)/r)\). This gives the full spectral datum; no original determinant or reference projective topological class is asserted to be retained. The odd-rank conclusion is consistent with the ordinary orbifold \(\mathrm{SL}_r\) Hitchin construction using integral powers of the orbifold canonical line.

Condition (9) is not asserted to obstruct spectral realization itself. It obstructs choosing a balanced inertia representation with zero orbifold \(\mu_r\)-class by this construction. Pullback can weaken it, and an unbalanced inertia may support a particular prescribed spectrum.

## 5. What pullback might weaken

Equality of the entire orbifold class is a sufficient condition. The exact condition needed on \(X\) is only
\[
 f^*\left((d'-d)F+\sum_i(A'_i-A_i)D_i\right)=0
 \quad\text{in }H^2(X,\mathbb Z/r).
 \tag{8}
\]
If the coarse fiber over \(x_i\) is the Cartier divisor \(m_i E_i\), the root line pulls back to \(\mathcal O_X(E_i)\), so (8) is a concrete congruence among fiber-divisor classes. It must be checked; the equation \(m_i[E_i]=[F_X]\) does not by itself make \([E_i]\) vanish modulo \(r\).

This note neither asserts that (8) always has a balanced solution nor constructs an arithmetic example where it has none. The cone orders dividing \(r\), and any further kernel of \(f^*\), remain the precise residual topological issue for this replacement strategy.
