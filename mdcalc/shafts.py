"""Solid circular shafts under combined bending and torsion (static, von Mises).

Units: moments in N*mm, diameters in mm, stresses in MPa.
"""

from __future__ import annotations

import math


def bending_stress(moment: float, d: float) -> float:
    """Max bending stress sigma = 32 M / (pi d^3)."""
    return 32.0 * moment / (math.pi * d**3)


def torsional_stress(torque: float, d: float) -> float:
    """Max shear stress tau = 16 T / (pi d^3)."""
    return 16.0 * torque / (math.pi * d**3)


def von_mises(moment: float, torque: float, d: float) -> float:
    """Equivalent stress sigma' = sqrt(sigma^2 + 3 tau^2)."""
    s = bending_stress(moment, d)
    t = torsional_stress(torque, d)
    return math.hypot(s, math.sqrt(3.0) * t)


def safety_factor(moment: float, torque: float, d: float, yield_strength: float) -> float:
    """Static safety factor against yielding (distortion-energy theory)."""
    return yield_strength / von_mises(moment, torque, d)


def min_diameter(moment: float, torque: float, yield_strength: float,
                 safety: float = 2.0) -> float:
    """Smallest solid-shaft diameter for the required static safety factor.

    d = [ 16 n / (pi Sy) * sqrt(4 M^2 + 3 T^2) ]^(1/3)
    """
    if yield_strength <= 0 or safety <= 0:
        raise ValueError("yield_strength and safety must be positive")
    return (16.0 * safety / (math.pi * yield_strength)
            * math.sqrt(4.0 * moment**2 + 3.0 * torque**2)) ** (1.0 / 3.0)


def torque_from_power(power_w: float, rpm: float) -> float:
    """Shaft torque in N*mm from power in W and speed in rpm."""
    return power_w / (2.0 * math.pi * rpm / 60.0) * 1000.0
