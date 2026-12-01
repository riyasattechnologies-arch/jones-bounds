"""The two theorems tested in this project, written as functions of the Jones polynomial.

Notation. Write the Jones polynomial as
    V(t) = alpha t^n + beta t^(n-1) + ... + beta' t^(s+1) + alpha' t^s
and let T = |beta| + |beta'|. For a reduced alternating diagram, T equals the twist number
(Dasbach and Lin).
"""
from __future__ import annotations

import numpy as np

V3 = 1.0149416064096536   # volume of the regular ideal hyperbolic tetrahedron
V8 = 3.6638623767088760   # volume of the regular ideal hyperbolic octahedron

# (2, p) torus knots with up to 12 crossings, the exception in Kalfagianni-Lee's theorem
TWO_BRIDGE_TORUS = {"3_1", "5_1", "7_1", "9_1", "11a_367"}


def is_two_bridge_torus(name: str) -> bool:
    """True for the (2, p) torus knots in the table (the only knots with crosscap number 1)."""
    return name in TWO_BRIDGE_TORUS


def kalfagianni_lee_bounds(T, components: int = 1):
    """Kalfagianni and Lee (2016), Theorem 1.1.

    For a non-split, prime alternating link K with k components that is not a (2, p) torus link,
        ceil(T/3) + 2 - k  <=  C(K)  <=  T + 2 - k,
    where C(K) is the crosscap number (non-orientable genus). For knots (k = 1):
        ceil(T/3) + 1  <=  C(K)  <=  T + 1.
    Returns (lower, upper) as arrays.
    """
    T = np.asarray(T)
    return np.ceil(T / 3).astype(int) + 2 - components, T.astype(int) + 2 - components


def dasbach_lin_bounds(beta, beta_prime):
    """Dasbach and Lin (2007), the "Volumish Theorem".

    For an alternating, prime, non-torus knot K,
        v8 (max(|beta|, |beta'|) - 1)  <=  Vol(S^3 - K)  <=  10 v3 (|beta| + |beta'| - 1).
    Returns (lower, upper) as arrays.
    """
    b, bp = np.abs(np.asarray(beta)), np.abs(np.asarray(beta_prime))
    return V8 * (np.maximum(b, bp) - 1), 10 * V3 * (b + bp - 1)
