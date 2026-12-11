#!/usr/bin/env python3
"""Exact genus-four finite-orbit obstruction certificates.
Dependencies: Python 3, NumPy, and a C++17 compiler. See VALIDATION.txt.
Run: python3 certificates.py
"""
import argparse
import ctypes as ct
import itertools
import os
from pathlib import Path
import platform
import shlex
import subprocess
import tempfile
import numpy as np

# a_i = alpha_i, n_i = nu_i, t_i = tau_i. Each prefix is a marking.
PREFIX_WORD = "t3 n2 n3 n3 n4 t2 a1 n2 a4 a1 t3 t1 t2 t2 n1 n4 a4 a1 n4 t3 a2 t1 n4 n2 n1 a3 a3 n2 n1 t3 n3 t1 t1 n4 t1 n4 a4 t1 n4 n3 a2 a4 n2".split()
CASES = {
    # q, active tensor factors, prime, root, exponent, B weights,
    # factors on which A and B are multiplied by i, expected rank, last prefix
    "extraspecial2_arf0": (2,4,17,16,4,[1,1,1,1],[0,1,2,3],112,43),
    "extraspecial2_arf1": (2,4,17,16,4,[1,1,1,1],[0],112,31),
    "heisenberg4": (4,4,17,4,8,[1,1,1,1],[],1792,16),
    "heisenberg3_mixed": (3,4,19,7,3,[1,1,2,2],[],567,13),
    "heisenberg3_stabilized": (3,3,19,7,3,[1,1,1],[],189,13),
}

def load_rank_library(directory):
    suffix = ".dylib" if platform.system() == "Darwin" else ".so"
    output = Path(directory) / ("rank" + suffix)
    compiler = shlex.split(os.environ.get("CXX", "c++"))
    shared = ["-dynamiclib"] if platform.system() == "Darwin" else ["-shared", "-fPIC"]
    command = compiler + ["-O3", "-std=c++17"] + shared + [
        str(Path(__file__).resolve().with_name("rank.cpp")), "-o", str(output)]
    subprocess.run(command, check=True)
    lib = ct.CDLL(str(output))
    lib.make_rank.argtypes = [ct.c_int, ct.c_int]
    lib.make_rank.restype = ct.c_void_p
    lib.add_rows.argtypes = [ct.c_void_p, ct.POINTER(ct.c_int64), ct.c_int]
    lib.add_rows.restype = ct.c_int
    lib.get_rank.argtypes = [ct.c_void_p]
    lib.get_rank.restype = ct.c_int
    lib.free_rank.argtypes = [ct.c_void_p]
    return lib

def run_case(name, parameters, lib):
    q, active, p, root, exponent, weights, quaternion_factors, expected, limit = parameters
    g = 4
    d = q**active
    n = 2*g*d
    identity_perm = np.arange(d)
    identity_phase = np.ones(d, dtype=np.int64)
    identity = (identity_perm, identity_phase)
    coordinates = list(itertools.product(range(q), repeat=active))
    index = {x:j for j,x in enumerate(coordinates)}
    R = []
    for k in range(g):
        if k >= active:
            R.extend([(identity_perm.copy(), identity_phase.copy()),
                      (identity_perm.copy(), identity_phase.copy())])
            continue
        scalar = 4 if k in quaternion_factors else 1  # i=4 in F_17
        permutation, phase = [], []
        for x in coordinates:
            y = list(x); y[k] = (y[k]+1) % q
            permutation.append(index[tuple(y)])
            phase.append(scalar*pow(root, (-weights[k]*x[k]) % q, p) % p)
        R.extend([(np.array(permutation), scalar*identity_phase % p),
                  (identity_perm.copy(), np.array(phase, dtype=np.int64))])
    original_R = [(a.copy(),b.copy()) for a,b in R]
    Z = []
    for h in range(2*g):
        block = np.zeros((d,n), dtype=np.int64)
        block[:,h*d:(h+1)*d] = np.eye(d, dtype=np.int64)
        Z.append(block)

    def compose(a,b):
        return a[0][b[0]], a[1][b[0]]*b[1] % p
    def inverse_operator(a):
        inverse_perm = np.argsort(a[0])
        return inverse_perm, np.array([pow(int(x),-1,p) for x in a[1][inverse_perm]], dtype=np.int64)
    def act(a,z):
        result = np.empty_like(z)
        result[a[0]] = a[1][:,None]*z % p
        return result
    def inverse_word(word):
        return [-x for x in reversed(word)]
    def evaluate(word, matrices, cochains):
        r = identity
        z = np.zeros((d,n), dtype=np.int64)
        for letter in word:
            rr, zz = matrices[abs(letter)-1], cochains[abs(letter)-1]
            if letter < 0:
                rr = inverse_operator(rr)
                zz = -act(rr,zz) % p
            z = (z + act(r,zz)) % p
            r = compose(r,rr)
        return r,z
    def is_identity(r):
        return np.array_equal(r[0],identity_perm) and np.array_equal(r[1],identity_phase)
    def norm_cochain(r,z):
        total, term, power = z.copy(), z, r
        for _ in range(1,exponent):
            term = act(r,term)
            total = (total+term) % p
            power = compose(power,r)
        assert is_identity(power), "Chosen curve image has incorrect exponent"
        return total

    rank = lib.make_rank(n,p)
    def add(matrix):
        matrix = np.ascontiguousarray(matrix, dtype=np.int64)
        # Check the ENTIRE original coboundary matrix, without dense multiplication.
        product = np.zeros((matrix.shape[0],d), dtype=np.int64)
        for h,(perm,phase) in enumerate(original_R):
            block = matrix[:,h*d:(h+1)*d]
            product = (product + block[:,perm]*phase[None,:] - block) % p
        assert not np.any(product), "Constraint does not vanish on all coboundaries"
        return lib.add_rows(rank, matrix.ctypes.data_as(ct.POINTER(ct.c_int64)), matrix.shape[0])

    relator = sum(([2*k+1,2*k+2,-2*k-1,-2*k-2] for k in range(g)), [])
    relator_image, relation = evaluate(relator,R,Z)
    assert is_identity(relator_image), "Coefficient assignment violates surface relation"
    assert add(relation) == d, "Unexpected surface-relation rank"

    automorphisms = {}
    for k in range(g):
        a,b = 2*k+1,2*k+2
        automorphisms[f"a{k+1}"] = {a:[a,b]}
        automorphisms[f"n{k+1}"] = {b:[b,a]}
    for k in range(g-1):
        a,b,c,e = 2*k+1,2*k+2,2*k+3,2*k+4
        theta = [c,-e,-c,b]
        automorphisms[f"t{k+1}"] = {
            a:[a]+theta, b:inverse_word(theta)+[b]+theta, c:inverse_word(theta)+[c]}
    def step(matrices,cochains,label):
        new_matrices,new_cochains = matrices.copy(),cochains.copy()
        for k,word in automorphisms[label].items():
            new_matrices[k-1],new_cochains[k-1] = evaluate(word,matrices,cochains)
        return new_matrices,new_cochains
    def constrain(matrices,cochains):
        for r,z in zip(matrices,cochains):
            add(norm_cochain(r,z))
        for k in range(g-1):
            b,c,e = 2*k+2,2*k+3,2*k+4
            r,z = evaluate([c,-e,-c,b],matrices,cochains)
            add(norm_cochain(r,z))
        result = lib.get_rank(rank)
        assert result <= n-d
        return result

    try:
        print(f"{name}: dim(V)={d}, variables={n}, relation rank={d}", flush=True)
        for count in range(limit+1):
            if count:
                R,Z = step(R,Z,PREFIX_WORD[count-1])
            result = constrain(R,Z)
            print(f"  prefix {count:2d}: rank={result}, remaining cohomology bound={n-result-d}", flush=True)
        assert result == expected == n-d
        print(f"PASS {name}: all remaining solutions are coboundaries.\n", flush=True)
    finally:
        lib.free_rank(rank)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", nargs="+", choices=list(CASES), default=list(CASES))
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="pw-genus4-certificates-") as directory:
        lib = load_rank_library(directory)
        for name in args.cases:
            run_case(name,CASES[name],lib)
    print("All requested exact certificates verified.")

if __name__ == "__main__":
    main()
