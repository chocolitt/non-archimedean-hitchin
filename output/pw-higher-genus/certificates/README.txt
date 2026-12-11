Exact certificates for the higher-genus investigation

See ../research-note.pdf for statements, proofs, and the limits of the results.
No higher-genus counterexample was obtained.

Run these commands from this directory:

  python3 cubic_local.py
    Exact Q(zeta_3) calculation for the handle-potential lemma.
    Expected local constraint ranks: 5, then 6.

  python3 genus6_witness.py
    Exact Q(zeta_3) verification of the separating-twist witness.
    Expected beta(gamma)=-3 and orbit periods -1,2,5,8.

  python3 quintic_local.py
    Exact Q(zeta_5) calculation of the local torus line.
    Generator scalars are zeta_5 and zeta_5^4.

  python3 genus2_periods.py 5
    Full-cochain certificate on a two-handle subsurface, with NO relation.
    Expected rank 75 on 100 variables, leaving 25 coboundaries.

  python3 genus2_periods.py 3
    Cubic control: rank 26 on 36 variables, retaining one cohomology direction.

  python3 genus2_periods.py 7
  python3 genus2_periods.py 11
    Further individual certificates: ranks 147/196 and 363/484.
    The p=11 calculation can take roughly a minute.

  python3 genus4/certificates.py
    Five genus-four coefficient systems, all reduced to coboundaries.
    Requires NumPy and a C++17 compiler (c++, or set CXX).
    Compiles genus4/rank.cpp in an automatically cleaned temporary directory.
    See genus4/VALIDATION.txt for representations and expected ranks.

All arithmetic is exact. Finite-field computations certify ranks in
characteristic zero via nonzero minors; they do not approximate orbit sizes.
Every norm-constraint row in the full-cochain certificates is checked against
the complete coboundary space. The scripts need no input PDF or network access.
