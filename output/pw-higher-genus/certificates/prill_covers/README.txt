Standard Heisenberg two-handle period certificates
==============================================

These files use exact arithmetic. Requirements: Python 3, NumPy, C++17 compiler.

  python3 two_handle.py          # primitive central characters, every level 4 through 13
  python3 normalized_sectors.py  # every normalized imprimitive K-invariant sector
  python3 scalar_sectors.py      # stronger all-scalar scans for levels 4 and 6

All three drivers compile rank.cpp into a temporary directory. No absolute
installation paths or precompiled binaries are required. Output expectations
are asserted. The accompanying logs and JSON files record verified results.

The variables are arbitrary cochains on F(a1,b1,a2,b2). NO SURFACE RELATION IS
IMPOSED. For a central character of order d, the coefficient space on these
two handles has dimension d^2 and there are 4d^2 scalar variables. Let X be
the shift and Z the clock with primitive dth root. The generator matrices
are scalar multiples of X_1,Z_1,X_2,Z_2. All constraints are z(c^e)=0, where
c is a mapping-class image of a1,b1,a2,b2 or
Theta=a2 b2^(-1) a2^(-1) b1. Here e is the original level m when m is odd,
and 2m when m is even. The specified coefficient images have exponent dividing
e; this is checked for each tested curve. The identity marking and a fixed
explicit sequence of marking prefixes are used.

A finite-orbit class on a closed surface must obey these constraints: a
positive power of a twist lifts to a positive multitwist on the finite regular
cover. A fixed class has zero periods on each twisting curve. For complex
classes this follows by pairing the variation with the conjugate dual class,
which gives, up to a common sign, a positive weighted sum of squared absolute
periods. Each coordinate of the vector-valued class obeys the same result.
Thus its restriction has z(c^e)=0.

The driver explicitly verifies EVERY constraint against the ENTIRE d^2-
dimensional coboundary space. A final rank of 3d^2 proves that the only
solutions are coboundaries. Finite-field rank gives a lower bound for the
characteristic-zero rank; the known coboundaries give the matching upper
bound. All matrix entries come from the appropriate cyclotomic integer ring.

PRIMITIVE CENTRAL CHARACTERS

 level m     residue field   primitive mth root    rank / target
    4              17                 4               48 / 48
    5              11                 3               75 / 75
    6              13                 4              108 / 108
    7              29                16              147 / 147
    8              17                 2              192 / 192
    9              19                 4              243 / 243
   10              11                 2              300 / 300
   11              23                 2              363 / 363
   12              13                 2              432 / 432
   13              53                10              507 / 507

NORMALIZED IMPRIMITIVE SECTORS

Let t be the primitive mth root chosen above, d a proper divisor of m, d>=2,
and r=m/d. The central root is t^r. The tested generator matrices are
(t^k X_1,Z_1,X_2,Z_2), for EVERY k=0,...,r-1.

 m      d        ranks, in increasing k                     full rank
 4      2        12,12                                         12
 6      2        12,12,12                                      12
 6      3        26,27                                         27
 8      2        12,12,12,12                                   12
 8      4        48,48                                         48
 9      3        26,27,27                                      27
10      2        12,12,12,12,12                                12
10      5        75,75                                         75
12      2        12,12,12,12,12,12                             12
12      3        26,27,27,27                                   27
12      4        48,48,48                                      48
12      6        108,108                                      108

The sole residual case is d=3,k=0: the untwisted cubic coefficient system.
Its one-dimensional remaining quotient is a control, not an assertion of a
finite orbit in higher genus. It must be treated by the separate global cubic
argument in genus divisible by 3 and at least 6.

All primitive complex roots are covered by Galois conjugacy. Indeed, the units
modulo m map onto the units modulo d. A Galois automorphism sending t to t^u
sends the central primitive dth root to an arbitrary primitive dth root and
permutes the scalar labels k modulo r. Multiplying a scalar by a dth root
changes the Schrödinger model by an inner basis change.

ADDITIONAL ALL-SCALAR SCANS

For m=4,d=2, all 16 quadruples of scalar labels in {0,1}^4 were checked:
10 have rank 12 and 6 have rank 10 (the latter have Arf invariant 1).
For m=6,d=2, all 81 quadruples in {0,1,2}^4 have rank 12.
For m=6,d=3, all 16 quadruples in {0,1}^4 were checked: the zero quadruple
has rank 26, and the other 15 have rank 27.

SCOPE OF THE FULL-COVER DEDUCTION

To pass from these local certificates to the full standard level-m
Heisenberg cover corresponding to K=<B_1,...,B_g>, one also needs:
(1) the classification of its K-invariant irreducible constituents;
(2) normalization of their A_i^d scalar labels to a single handle using
    an integral change of the A-basis with the dual change of the B-basis;
(3) gluing of the resulting local coboundaries on overlapping pairs of handles;
(4) treatment of the untwisted cubic and one-dimensional constituents.
The code certifies the stated local ranks; it does not by itself prove these
four representation-theoretic and topological reductions. In particular,
vanishing for primitive central characters alone never establishes vanishing
for an entire composite-level cover.
