"""Exploratory collocation only. No existence, uniqueness, or disk-count proof.

Holomorphic coordinates enforce Q=1. The logarithmic term in zeta is retained.
The residual tests the original-I monomial cone equations on a finite boundary
grid. No conclusion should be drawn from a failed finite-dimensional solve.
"""

import json
import sys
import numpy as np


def make_problem(order, count):
    angles = 2 * np.pi * (np.arange(count) + .5) / count
    w = np.exp(1j * angles)
    # The phase makes both boundary limits belong to the chosen cone link:
    # active Z phases are 0 and pi/4, rather than the inadmissible +/-pi/8.
    factor = np.exp(1j*np.pi/8) * (1 - w) ** (-.25)
    powers = w[:, None] ** np.arange(order)[None, :]
    kappa = 5 / 3

    def unpack(v):
        complex_coeff = v[:-2].reshape(3, order, 2)
        return complex_coeff[:, :, 0] + 1j * complex_coeff[:, :, 1], v[-2], v[-1]

    def evaluate(v, include_regularization=True):
        coeff, imaginary_limit, log_coeff = unpack(v)
        poly = powers @ coeff.T
        with np.errstate(over='ignore', invalid='ignore', divide='ignore'):
            # The slow normal mode may be of relative order |z|^{-1/2};
            # permit a square-root correction, not only an analytic one.
            Z = factor * np.exp((1-w)**.5 * poly[:, 0])
            C = -1j * np.sqrt(kappa) * factor * np.exp((1-w)**.5 * poly[:, 1])
            zeta = .125 + 1j * imaginary_limit + (1-w) * poly[:, 2]
            zeta += log_coeff * (1-w) * np.log(1-w)
            W = zeta / Z
            B = (1-5*zeta) / (3*C)
            a = (Z + np.conjugate(W)) / np.sqrt(2)
            d = (W - np.conjugate(Z)) / (1j * np.sqrt(2))
            b = (B + np.conjugate(C)) / np.sqrt(2*kappa)
            c = (np.conjugate(B) - C) / (1j * np.sqrt(2*kappa))
            ratio = b / a
            errors = np.concatenate([c/a - ratio**4, d/a - ratio**5])
            residual = np.column_stack([errors.real, errors.imag]).ravel()
        if not np.all(np.isfinite(residual)):
            return np.full(4*count + (len(v) if include_regularization else 0), 1e30)
        if include_regularization:
            residual = np.concatenate([residual, 1e-6 * v])
        return residual

    return evaluate


def solve(order, steps, initial=None):
    count = 4*order + 8
    residual = make_problem(order, count)
    v = np.zeros(6*order+2) if initial is None else initial.copy()
    if initial is None:
        v[-1] = -.02
    damping = 1e-3
    for iteration in range(steps):
        r = residual(v)
        score = float(r @ r)
        J = np.empty((len(r), len(v)))
        for j in range(len(v)):
            epsilon = 1e-6 * (1+abs(v[j]))
            shifted = v.copy()
            shifted[j] += epsilon
            J[:, j] = (residual(shifted) - r) / epsilon
        delta = np.linalg.solve(J.T@J + damping*np.eye(len(v)), -J.T@r)
        accepted = False
        for power in range(10):
            trial = v + delta * .5**power
            tr = residual(trial)
            if tr @ tr < score:
                v = trial
                damping = max(1e-10, damping/2)
                accepted = True
                break
        if not accepted:
            damping *= 10
        if iteration % 10 == 0 or iteration == steps-1:
            print(json.dumps({'order': order, 'iteration': iteration,
                'score': score, 'max_residual': float(np.max(np.abs(r[:4*count]))),
                'log_coefficient': float(v[-1]), 'imaginary_limit': float(v[-2])}), flush=True)
    check = make_problem(order, 16*order+31)(v, False)
    print(json.dumps({'order': order, 'independent_grid_max_residual':
        float(np.max(np.abs(check))), 'parameters': v.tolist()}), flush=True)
    return v


if __name__ == '__main__':
    solve(int(sys.argv[1]) if len(sys.argv)>1 else 4,
          int(sys.argv[2]) if len(sys.argv)>2 else 60)
