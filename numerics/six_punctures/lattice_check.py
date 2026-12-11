#!/usr/bin/env python3
"""A numerical obstruction to a coefficient lattice for the entire family.

This does not rule out arbitrary lattices containing a finite floating-point
sample. The integer depth lattice is exact. On a smooth conic chamber, a C^3
degree-two homogeneous map taking all integer points into a discrete lattice
must be a quadratic polynomial: third finite differences at large integer
multiples tend to zero and are lattice vectors, hence eventually vanish.
The nonzero third differences below are numerical evidence that our map is
not such a polynomial. They are not interval-certified nonzero enclosures.
"""

import json
import math
from pathlib import Path

import tripod


def coefficients(depths, panels):
    parameters, _ = tripod.solve_widths(depths, panels)
    log_s, u, log_v = parameters
    s2 = math.exp(2*log_s)
    return (-s2, 2*s2*u, -s2*(u*u+math.exp(2*log_v)))


def third_difference(n, panels):
    points = [coefficients((2*n+j, n, n), panels) for j in range(4)]
    value = [points[3][k]-3*points[2][k]+3*points[1][k]-points[0][k]
             for k in range(3)]
    return {"vector": value, "euclidean_norm": math.sqrt(sum(x*x for x in value))}


def main():
    rows = []
    for n in (1, 2, 4, 8, 16, 32, 64):
        coarse, refined = third_difference(n, 512), third_difference(n, 1024)
        difference = math.sqrt(sum((a-b)**2 for a, b in zip(coarse["vector"], refined["vector"])))
        rows.append({"N": n, "panels_512": coarse, "panels_1024": refined,
                     "refinement_discrepancy": difference,
                     "N_times_refined_norm": n*refined["euclidean_norm"]})
    result = {
        "stencil": "F(2N+3,N,N)-3F(2N+2,N,N)+3F(2N+1,N,N)-F(2N,N,N)",
        "coordinates": "F(d)=(a,b,c), q=(a z^2+b z+c) dz^2/y^2",
        "scope": "Evidence against a discrete coefficient lattice containing the entire family; not a proof from the finite sample",
        "rows": rows,
    }
    path = Path(__file__).resolve().parent / "results" / "lattice_check.json"
    path.write_text(json.dumps(result, indent=2)+"\n")
    for row in rows:
        print(f"N={row['N']:2d}  norm={row['panels_1024']['euclidean_norm']:.12g}  "
              f"refinement={row['refinement_discrepancy']:.3g}")


if __name__ == "__main__":
    main()
