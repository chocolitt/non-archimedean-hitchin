# Nonzero spectral clusters force regular inertia summands

Date: 2026-09-05.

This strengthens the nonzero-fiber test in
[the arbitrary-rank orbicurve criterion](arbitrary_rank_orbicurve_local_inertia_criterion.md).
Zero cotangent values are allowed: the nonzero cluster alone forces an
integral regular-representation summand. It does not determine the
successive orders of the zero cluster.

## 1. Statement

Let A be the valuation ring of a characteristic-zero non-Archimedean
local field K, let pi be a uniformizer, and let k be its finite residue
field. Extend K finitely if necessary to contain the m-th roots of unity.
Let H=C_m act on the complex disk by z -> zeta_m z and on V=K^r by
an operator U with U^m=1. Suppose

    u: Delta -> B(GL_r,K),   u(zeta_m z)=U u(z)

is a harmonic norm map. Let d be the number of nonzero cotangent values
in its spectral fiber over zero, counted with their spectral
multiplicities. The remaining r-d values may be zero.

**Theorem.** The integer d is divisible by m. If n_a is the multiplicity
of the character U -> zeta_m^a on V, then

    V contains K[H]^(d/m) as an H-representation summand.
    Consequently d <= m min_a n_a.                         (1)

More precisely, every H-stable lattice supplied by a full period of the
central norm filtration contains A[H]^(d/m) as a direct summand.
There is no restriction on the residue prime, and no assumption of
smoothness, normality, or generic reducedness of the spectral cycle.

For projective inertia, choose a local finite-order linear lift after
a coefficient extension. Different lifts of order m differ by an
m-th-root scalar and cyclically permute the n_a, leaving (1) unchanged.
The theorem concerns a fixed actual harmonic map, not an arbitrary
invariant polynomial.

The microlocal input is the
[clean-support theorem for the actual harmonic norm sheaf](clean_harmonic_norm_microsupport_arbitrary_spectra.md):
at each phase its central cosphere fiber consists
of the finitely many active spectral covectors. Its proof uses the
Gromov--Schoen local splitting and the Lipschitz cone estimate, and
does not impose spectral smoothness. The ordinary zero-stalk and Sato
arguments below are those of
[the actual harmonic/Milnor comparison](actual_harmonic_milnor_local_comparison.tex),
Section 1. No comparison with a complex-coefficient quantization is used.

## 2. An integral representation lemma

**Lemma.** Let H be any finite group and L a finite free A-module with
an H-action. Suppose L/pi L has a finite H-stable filtration whose
graded pieces have specified free k[H] direct summands of total rank q.
Then L has a direct summand isomorphic to A[H]^q.

**Proof.** The group algebra k[H] is a Frobenius algebra: the coefficient
of the identity in a product defines a nondegenerate associative
pairing. Its finite free modules are therefore both projective and
injective. A free summand in a quotient lifts and splits by projectivity;
a free summand in a submodule splits from the ambient module by
injectivity. Applying these two observations at each stage of the
filtration gives

    L/pi L = k[H]^q direct-sum W.

Lift q regular generators to L and translate them by H. This defines
an A[H]-map i:A[H]^q -> L whose reduction is the indicated inclusion.
As an A-linear matrix it has a maximal minor which is a unit. Hence
i is injective and its cokernel Q is finite free over A.

There is an isomorphism of H-modules

    A[H] = Coind_1^H A = Hom_A(A[H],A).

The coefficient-of-identity pairing gives this isomorphism explicitly.
Coinduction is exact here, and restriction sends projective A[H]-modules
to projective A-modules. Thus derived adjunction gives

    Ext^1_(A[H])(Q,A[H]) = Ext^1_A(Q,A) = 0.

The sequence with kernel A[H]^q therefore splits H-equivariantly.
This proves the lemma. Completeness of A is not needed for this
finite-rank algebraic argument. In particular one must not invoke
semisimplicity of k[H], which can fail when the residue prime divides
the order of H.

## 3. Splitting the actual phase residues

At the center the invariant norm has finitely many jump phases modulo
the valuation period. Choose a small window I about one phase and
shrink the spatial disk so that its upper and lower collars are
constant lattices L_+ and L_-. The strict lattice sheaf P has

    pi L_- subset L_+ subset P subset L_-.

Its quotient F=P/L_+ is an ordinary constructible k-sheaf. Its stalk
at the central phase point is zero, its upper collar is zero, and its
lower collar is the H-module W=L_-/L_+. Choose invariant neighborhoods
and collars; this is possible because H is finite and fixes the center
and the height coordinate.

The Sato triangle, followed by proper base change on the cosphere
bundle, identifies the endomorphism ring of the sheaf germ with

    End_germ(F) = direct-sum_p H^0 muhom(F,F)_p,             (2)

where p runs over its finite central cosphere fiber. Taking the identity
in one component and zero in all others gives canonical orthogonal
idempotents. They are ordinary sheaf idempotents because F is an
ordinary sheaf. After shrinking, they split F into summands F_p; the
group H permutes these summands.

On cotangent values the cyclic action is

    lambda -> zeta_m^(-1) lambda.

It acts freely on the nonzero values. Consequently the lower-collar
module of the sum of the nonzero F_p is a free k[H]-module: for an orbit
and a chosen summand W_p, its translates identify the orbit sum with
k[H] tensor_k W_p. The zero-covector summand is allowed to be arbitrary.
Thus each central phase quotient W has a specified free summand.

## 4. Counting the summands with spectral multiplicity

The dimensions used here are actual ordinary dimensions, so there is
no Euler-characteristic cancellation. The quotient F is a subsheaf of
the constant lower-collar space W. An idempotent of F restricts to a
fixed projector e of W. The natural restriction from any stalk down
to the lower collar identifies its action there with the restriction
of e. Consequently

    F_p = F intersection W_p.

At a nearby general base point this is a monotone filtration in height
from W_p in the lower collar to zero in the upper collar. Its total
jump dimension is exactly dim_k W_p.

Shrink disjoint cosphere neighborhoods of the distinct central
covectors. Every nearby regular spectral front approaching one such
covector belongs to its corresponding Sato summand: the other summands
have zero microlocalization in that neighborhood. In an apartment, the
dimension of a vertical jump is precisely the multiplicity of that
spectral weight at that phase. It follows that the sum of dim_k W_p
over the nonzero central covectors, and over one full period of phases,
is exactly d.

In particular the total rank of the free k[H] summands is d/m, which
also proves divisibility by m. The phase quotients are the graded
pieces of an H-stable filtration of L/pi L for a central invariant
lattice L. Apply the integral lemma to obtain the claimed A[H] summand.
After inverting pi, every character of C_m occurs d/m times in that
summand. This proves (1).

## 5. Consequences and scope

If the spectral fiber has no zero value, then d=r and (1), together
with sum_a n_a=r, forces all n_a=r/m. This recovers the full regular
inertia theorem, now including singular and multiple spectral germs.

For r=4 and m=2 with inertia multiplicities (3,1), (1) gives d<=2.
In particular the uniformizing quartic coefficient vanishes at zero.
It is an even holomorphic function, so its order is at least two.
Writing that coefficient as a_4(z), the identity

    2^4 b_4(z^2) = z^4 a_4(z)

gives ord_w b_4>=3. This is exactly the extra parabolic inequality
for this inertia type: the full bound is (gamma_1,...,gamma_4)=(1,1,2,3),
and the other three entries follow already from orbifold invariance.
Thus the formerly problematic rank-four involution example satisfies
the entire required local criterion for an actual harmonic map.

For general partitions the remaining inequalities need higher orders
of the zero cluster. For example, with r=6, m=3 and multiplicities
(4,1,1), (1) gives d<=3 and hence forces the uniformizing determinant
to vanish. Invariance upgrades this to ord_w b_6>=3, whereas the
parabolic bound requires gamma_6=4. The theorem does not supply that
remaining order. It proves neither all inertia inequalities nor a
complex realization for arbitrary arithmetic monodromy.
