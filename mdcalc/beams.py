"""Elastic beam deflection for common load cases (Euler-Bernoulli).

Units: N, mm, MPa (E in MPa = N/mm^2), N/mm for distributed loads.
"""

from __future__ import annotations

import math


def i_rectangle(b: float, h: float) -> float:
    """Second moment of area of a b x h rectangle about its centroidal axis."""
    return b * h**3 / 12.0


def i_circle(d: float) -> float:
    return math.pi * d**4 / 64.0


def i_tube(d_out: float, d_in: float) -> float:
    return math.pi * (d_out**4 - d_in**4) / 64.0


def cantilever_end_load(f: float, length: float, e: float, i: float) -> float:
    """Tip deflection of a cantilever with an end load, FL^3 / 3EI."""
    return f * length**3 / (3.0 * e * i)


def cantilever_udl(w: float, length: float, e: float, i: float) -> float:
    """Tip deflection of a cantilever with a uniform load w, wL^4 / 8EI."""
    return w * length**4 / (8.0 * e * i)


def simply_supported_center_load(f: float, length: float, e: float, i: float) -> float:
    """Mid-span deflection, FL^3 / 48EI."""
    return f * length**3 / (48.0 * e * i)


def simply_supported_udl(w: float, length: float, e: float, i: float) -> float:
    """Mid-span deflection, 5wL^4 / 384EI."""
    return 5.0 * w * length**4 / (384.0 * e * i)


def max_bending_stress(moment: float, c: float, i: float) -> float:
    """sigma = M c / I."""
    return moment * c / i
