"""Metric bolted joints: stress area, preload and tightening torque.

Units: mm, N, MPa, N*mm.
"""

from __future__ import annotations

import math

# ISO 898-1 proof strength Sp (MPa) by property class
PROOF_STRENGTH = {"4.6": 225, "5.8": 380, "8.8": 600, "9.8": 650,
                  "10.9": 830, "12.9": 970}

# ISO coarse thread pitches
COARSE_PITCH = {3: 0.5, 4: 0.7, 5: 0.8, 6: 1.0, 8: 1.25, 10: 1.5, 12: 1.75,
                14: 2.0, 16: 2.0, 20: 2.5, 24: 3.0, 30: 3.5, 36: 4.0}


def tensile_stress_area(d: float, pitch: float | None = None) -> float:
    """ISO tensile stress area At = pi/4 (d - 0.9382 p)^2."""
    if pitch is None:
        pitch = COARSE_PITCH[int(d)]
    return math.pi / 4.0 * (d - 0.9382 * pitch) ** 2


def preload(d: float, property_class: str = "8.8", reusable: bool = True,
            pitch: float | None = None) -> float:
    """Recommended preload Fi = 0.75 At Sp (reusable) or 0.90 At Sp (permanent)."""
    k = 0.75 if reusable else 0.90
    return k * tensile_stress_area(d, pitch) * PROOF_STRENGTH[property_class]


def tightening_torque(d: float, force: float, nut_factor: float = 0.2) -> float:
    """Short-form torque T = K Fi d (K ~ 0.2 dry steel, ~0.15-0.18 lubricated)."""
    return nut_factor * force * d


def joint_constant(k_bolt: float, k_members: float) -> float:
    """Fraction of external load taken by the bolt, C = kb / (kb + km)."""
    return k_bolt / (k_bolt + k_members)


def separation_load(preload_n: float, c: float) -> float:
    """External tensile load at which the clamped members separate, P0 = Fi / (1 - C)."""
    return preload_n / (1.0 - c)
