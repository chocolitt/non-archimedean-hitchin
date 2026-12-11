# Recovering a representation's spectrum from separately realized factors

5 September 2026.

The unrestricted objective asks for a complex local system with the same
Hitchin point. It does not require its algebraic monodromy group, or the
topological classes of individual projective factors, to remain fixed.
This distinction gives an alternative assembly argument when the
standard spectra of the simple factors already have genuine linear
realizations.

It does not prove that an arbitrary projective factor has such a linear
realization. Section 4 explains this limitation.

**Generalization.** Section 5 removes the type-A restriction from the
arithmetic consequence. It applies whenever the connected derived group
is an actual direct product of almost-simple groups, with arbitrary
root systems and isogeny types, and each unbounded simple factor has
complex differential rank at most one. In particular it includes
simply connected and adjoint derived groups.

## 1. A representation-theoretic assembly lemma

Let \(X\) be a smooth connected projective complex variety. Let \(G\)
be a connected reductive group in characteristic zero, split over a
coefficient field, and suppose its simply connected derived cover is
\[
                    G_{\mathrm{sc}}=\prod_{i=1}^s\mathrm{SL}_{m_i}.
                    \tag{1}
\]
Let \(\iota:G\to\mathrm{GL}_N\) be an algebraic representation.
The spectral data below can be given by a building harmonic map for a
semisimple representation into \(G\). On a splitting cover, write \(a_i\)
for its trace-free Cartan-valued holomorphic differential in the \(i\)-th
factor. Its *standard spectral datum* is the multiset of \(m_i\)
eigenforms of \(a_i\), including repetitions. The symmetric tensors of
this multiset are globally defined even though the standard representation
does not descend to \(\mathrm{PGL}_{m_i}\).

Assume, for every \(i\), that there exists a semisimple complex
\(\mathrm{GL}_{m_i}\)-local system on \(X\) whose Higgs bundle has this
standard spectral datum. No determinant or projective lifting class is
prescribed.

**Lemma.** Under these assumptions, the full spectral datum obtained by
applying \(\iota\) is realized by a semisimple complex local system of rank
\(N\). The statement preserves every generic multiplicity and allows
arbitrary spectral singularities.

**Proof.** Put \(Z=Z(G)^0\). Pull back \(\iota\) along the finite central
surjection \(G_{\mathrm{sc}}\times Z\to G\), and decompose it as
\[
 \bigoplus_{\alpha}
 \left(\bigotimes_{i=1}^s R_{\alpha i}\right)\otimes\eta_\alpha ,
 \tag{2}
\]
listing a summand repeatedly when necessary. Here \(R_{\alpha i}\) is an
irreducible representation of \(\mathrm{SL}_{m_i}\), possibly trivial,
and \(\eta_\alpha\) is a character of \(Z\).

Every \(R_{\alpha i}\) extends to a polynomial representation
\(\widetilde R_{\alpha i}\) of \(\mathrm{GL}_{m_i}\): represent its
dominant weight by an integer tuple
\(\ell_1\geq\cdots\geq\ell_{m_i}=0\) and use the corresponding Schur
representation. This is the elementary highest-weight description of
the representations of \(\mathrm{GL}_m\) and \(\mathrm{SL}_m\); see
[Milne, Reductive Groups, Section 20](https://www.jmilne.org/math/CourseNotes/RG.pdf).

Let \((E_i,\theta_i)\) be the harmonic Higgs bundles supplied by the
hypothesis. They already have trace zero. More generally, if a realization
was only specified up to its scalar part, tensor it by
\((\mathcal O_X,-\operatorname{tr}\theta_i/m_i)\). A holomorphic one-form
on projective \(X\) is closed, so this Higgs line has a harmonic metric.
This operation normalizes the trace without requiring an \(m_i\)-th root
of the determinant local system. The determinant of the normalized
harmonic bundle is unitary and need not be trivial.

Let \(\beta_\alpha\) be the value of \(\eta_\alpha\) on the central
holomorphic differential. It is a global holomorphic one-form on \(X\).
Equivalently, it is the trace of the original spectral datum of the
summand (2), divided by the dimension of that summand; the derived Lie
algebra acts with trace zero. Give the trivial line bundle Higgs field
\(\beta_\alpha\). Form
\[
 (E,\theta)=
 \bigoplus_\alpha
 \left(\bigotimes_i
     \widetilde R_{\alpha i}(E_i,\theta_i)\right)
       \otimes(\mathcal O_X,\beta_\alpha).
 \tag{3}
\]
Tensor products, algebraic representations, and direct sums preserve
harmonic bundles. Thus (3) is a polystable Higgs vector bundle with zero
rational Chern classes, associated to a semisimple complex local system.
This is the tensor compatibility of
[Simpson's correspondence, Sections 1 and 6](https://numdam.org/item/PMIHES_1992__75__5_0/).

At a generic point, simultaneously triangularize the commuting Higgs
operators after extending the function field. The eigenforms of the
\(\alpha\)-th summand of (3) are
\[
              \beta_\alpha+\sum_i\mu_{\alpha i}(a_i),
              \tag{4}
\]
where each \(\mu_{\alpha i}\) runs through the weights of
\(R_{\alpha i}\), with its weight-space multiplicity. Restriction to the
trace-zero Cartan identifies the weights of
\(\widetilde R_{\alpha i}\) with exactly these weights.
Different polynomial extensions can differ by determinant powers;
their differentials agree on this Cartan.

Formula (4) is precisely the weight formula for (2). Its multiset is
unchanged by independent Weyl permutations in each factor, so no
identification of the individual splitting covers is required.
It retains multiplicities when distinct weights have equal values.
Nilpotent parts change neither multiset. Equality at the generic point
is equality of the global holomorphic characteristic tensors. The rank
of (3) is \(N\) by (2). \(\square\)

No principal \(G\)-bundle is constructed in this argument. In particular,
the finite central kernel in \(G_{\mathrm{sc}}\times Z\to G\) need not
act trivially on a newly assembled principal object: (3) is already an
honest vector bundle obtained by honest linear functors.

## 2. When the arithmetic projective factors lift linearly

Let \(K\) be a finite extension of \(\mathbb Q_p\), and let
\(\rho:\pi_1(X)\to G(K)\) have connected reductive Zariski closure \(G\).
After a finite coefficient extension, assume \(G\) is split and its
derived root systems are all of type A. Normalize the extended valuation
to restrict to the original one. The toral building embedding and
weight comparison used in
[the type-A1 argument, Section 4](a1_monodromy_arbitrary_spectral_realization.md#4-recovering-the-entire-representations-spectral-cycle)
apply to any faithful representation of this split group. They identify
the original \(\mathrm{GL}_N\) spectrum with the weight formula (4).

Suppose every projective factor representation
\[
             \overline\rho_i:\pi_1(X)\to\mathrm{PGL}_{m_i}(K)
             \tag{5}
\]
admits a semisimple linear lift after a finite coefficient extension.
For example, an algebraic representation \(G\to\mathrm{GL}_{m_i}\)
lifting the factor projection provides such a lift.

Assume, separately for each unbounded factor, that its building
differential has complex rank at most one. In terms of the standard
forms on a smooth splitting cover, this means
\[
                   \lambda_{ij}\wedge\lambda_{ik}=0
                   \quad\text{for every }j,k.
                   \tag{6}
\]
There is no wedge-zero condition between different factors.

**Theorem.** Under these assumptions, the full spectral datum of
\(\iota\circ\rho\) is realized by a semisimple complex local system of
rank \(N\), in every residue characteristic.

**Proof.** A factor in (5) is Zariski dense in the indicated adjoint
simple group. If unbounded, (6) gives an actual holomorphic
orbicurve factorization after a smooth projective modification, by
[the rank-one differential factorization theorem](rank_one_building_differential_orbicurve_factorization.md).
Apply [the all-rank orbicurve theorem](orbicurve_factorization_spectral_realization.md)
to its assumed linear lift. Normalize the resulting Higgs field's trace.
This supplies a genuine \(\mathrm{GL}_{m_i}\)-realization of the standard
trace-free factor datum on \(X\); the cited theorem removes the
modification.

For a bounded factor the standard target datum is zero, so use the
trivial rank-\(m_i\) complex local system. There is no topological
constraint on this choice in the present argument.
The lemma in Section 1 now applies. \(\square\)

The differential of the original representation can have complex rank
two: two different factors can have independent cotangent directions.
The theorem therefore does not require the original spectral surface to
come from a single curve.

## 3. A sufficient group-theoretic condition for the linear lifts

**Lemma.** If the derived group \(G_{\mathrm{der}}\) is simply connected,
every standard representation of one type-A derived factor extends to
an algebraic representation \(G\to\mathrm{GL}_{m_i}\).

**Proof.** Write \(D=G_{\mathrm{der}}=\prod_i\mathrm{SL}_{m_i}\) and
\(Z=Z(G)^0\). The multiplication map \(D\times Z\to G\) is a finite
central surjection, with kernel
\[
                   \{(c,c^{-1}):c\in C\},\qquad C=D\cap Z.
\]
Let \(R_i:D\to\mathrm{SL}_{m_i}\) be the standard representation of the
\(i\)-th factor. On \(C\) it acts by a scalar character \(\chi_i\).
The restriction map \(X^*(Z)\to X^*(C)\) is surjective: it is the
character-group exact sequence for the closed diagonalizable subgroup
\(C\subset Z\). Choose \(\eta_i\in X^*(Z)\) restricting to \(\chi_i\).
Then
\[
                     (d,z)\longmapsto R_i(d)\eta_i(z)
\]
is trivial on the displayed kernel and descends to \(G\).
Its projectivization is the required factor projection. \(\square\)

Consequently the theorem of Section 2 applies whenever the connected
algebraic monodromy has simply connected derived group of type A and
each unbounded simple factor has complex differential rank at most one.
It allows arbitrary algebraic representations of this group, not only
direct sums of standard representations.

## 4. The factor-existence hypothesis cannot be dropped silently

The projected representation (5) need not admit a linear lift for a
general central quotient \(G\). Our existing orbicurve theorem starts
with an actual rank-\(m_i\) linear local system on \(X\).
The fact that \(\iota\circ\rho\) is a rank-\(N\) linear local system
does not supply those lower-rank lifts.

There is also a concrete obstruction on orbicurves. Let the coarse
curve be \(\mathbf P^1\), with three cone points of order two and one of
order three. A nonzero holomorphic quadratic differential is nonzero
in uniformizing coordinates at the three order-two points. Any
rank-two orbifold Higgs bundle with that spectrum has regular
order-two inertia at each of them: the two nonzero opposite eigenvalues
are interchanged by the stabilizer. Its determinant character there
is therefore \(-1\). If the Higgs bundle came from a complex linear
local system, the determinant holonomy at the order-three point would
have order dividing three, whereas the product relation would require
it to equal \(-1\). This is impossible.

Thus an unmarked projective spectral realization on the orbicurve is
not automatically an unmarked linear one. This example does not
refute the arithmetic objective on \(X\); it explains exactly why the
linear factor hypothesis in Section 1 is substantive.

The construction here complements
[assembly preserving the full principal topology](type_a_surface_topological_assembly.md).
It does not remove the fixed-class issue for arbitrary central
quotients, the descent issue for disconnected algebraic monodromy, or
the case of a simple-factor building differential of complex rank two.

## 5. Direct products of almost-simple groups, with arbitrary root systems

The Schur description is convenient in type A, but the arithmetic
argument has a more general form that does not use Schur functors.

**Theorem.** Let \(X\) be a smooth connected projective complex surface,
let \(K\) be a finite extension of \(\mathbb Q_p\), and let
\(\rho:\pi_1(X)\to\mathrm{GL}(V_K)\) be semisimple with geometrically
connected reductive algebraic monodromy \(G\). Suppose its geometric
derived group is an actual direct product
\[
                         G_{\mathrm{der}}=\prod_{i=1}^s D_i
                         \tag{10}
\]
of almost-simple groups. The groups \(D_i\) may have arbitrary root
systems and isogeny types. For each factor with unbounded projective
image, assume its intrinsic building differential has complex rank at
most one. Then the full building spectral datum of \(\rho\), with all
multiplicities, arises from a semisimple complex local system of rank
\(\dim V_K\).

The intrinsic rank condition means that all root forms on a smooth
splitting cover lie generically in one cotangent line. Since the roots
span the dual of the semisimple Cartan, this also implies the wedge-zero
condition for all weights of every representation of that factor.
Different factors may have independent cotangent lines.

The word *actual* in (10) is material. It says that the multiplication
map from the indicated almost-simple normal subgroups is an
isomorphism, not merely a central isogeny. A quotient of a product by a
diagonal central subgroup need not satisfy it.

**Proof.** Pass to a finite coefficient extension splitting \(G\), its
representations, and (10). Use the extended valuation restricting to
the original one. The scalar-extension building comparison recalled in
Section 2 preserves the original spectral forms.

Put \(D=G_{\mathrm{der}}\) and \(Z=Z(G)^0\). The faithful representation
on \(V\), pulled back to \(D\times Z\), decomposes into summands
\[
                      \left(\bigotimes_i R_{\alpha i}\right)
                           \otimes\eta_\alpha,
                      \tag{11}
\]
where now \(R_{\alpha i}\) is an irreducible representation of the
actual group \(D_i\). This uses the direct-product assertion in (10).
Extend it trivially on the other \(D_j\), obtaining a representation
of \(D\). It acts on \(C=D\cap Z\) by a scalar character. As in
Section 3, that character extends to a character of \(Z\). Twisting
by the extension gives an algebraic representation
\[
                 \widetilde R_{\alpha i}:G\to
                       \mathrm{GL}_{n_{\alpha i}},
                 \qquad n_{\alpha i}=\dim R_{\alpha i},
                 \tag{12}
\]
whose restriction to \(D\) is the chosen \(R_{\alpha i}\).
Its composition with \(\rho\) is a genuine semisimple linear
arithmetic local system: the Zariski closure of its image is the
reductive algebraic image of \(G\).

If \(R_{\alpha i}\) is nontrivial, the projective algebraic image of
(12) is adjoint simple and acts projectively irreducibly. Indeed, the
kernel of a nontrivial representation of an almost-simple group is
finite central; quotienting its scalar image kills its entire center,
and irreducibility excludes containment in a proper general-linear
parabolic.

For an unbounded factor, the trace-free eigenforms of (12) are the
weights of \(R_{\alpha i}\) evaluated on that factor's Cartan
differential. They satisfy the wedge-zero hypothesis by assumption.
The adjoint-simple version of
[the rank-one differential factorization and realization theorem](rank_one_building_differential_orbicurve_factorization.md)
therefore applies to this actual linear local system. It gives a
semisimple complex realization with its full spectral datum.
Subtract its mean Higgs form, leaving exactly the trace-free
\(R_{\alpha i}\)-weight spectrum. A scalar arithmetic character need
not factor through the curve; the cited theorem handles its trace
separately.

For a bounded factor, all its trace-free weight forms vanish. Use
the trivial complex local system of rank \(n_{\alpha i}\).
For a trivial representation the same choice has rank one.

Take, for each \(\alpha\), the tensor product of these complex
realizations and the Higgs line \((\mathcal O_X,\beta_\alpha)\), where
\(\beta_\alpha\) is the central form in (11). Then take their direct
sum. The tensor compatibility of nonabelian Hodge theory makes this
a harmonic bundle, and hence a semisimple complex local system.
Its joint eigenforms are the original sums of factor weights plus
\(\beta_\alpha\), exactly as in (4). Their dimensions and all repeated
weights agree by (11). Equality extends from the generic point to
every characteristic tensor on \(X\). \(\square\)

If \(G_{\mathrm{der}}\) is simply connected or adjoint, (10) holds.
The theorem also allows a product of intermediate isogeny types.
No spectral singularity restriction and no restriction on the residue
prime is used.

For a diagonal central quotient of several almost-simple groups,
the irreducible factors on their simply connected covers need not
extend separately to \(G\); the obstruction appears exactly in (12).
Thus this theorem does not turn the still-unproved unrestricted
objective into a claim about arbitrary connected monodromy.
