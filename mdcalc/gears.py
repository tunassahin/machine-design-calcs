"""Spur gears: geometry and Lewis bending stress (metric module).

Units: mm, N, MPa, N*mm, rpm.
"""

from __future__ import annotations

import bisect
import math

# Lewis form factor Y, 20 deg full-depth teeth (Shigley, Table 14-2)
_LEWIS_TEETH = [12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 26, 28, 30,
                34, 38, 43, 50, 60, 75, 100, 150, 300, 400]
_LEWIS_Y = [0.245, 0.261, 0.277, 0.290, 0.296, 0.303, 0.309, 0.314, 0.322,
            0.328, 0.331, 0.337, 0.346, 0.353, 0.359, 0.371, 0.384, 0.397,
            0.409, 0.422, 0.435, 0.447, 0.460, 0.472, 0.480]


def pitch_diameter(module: float, teeth: int) -> float:
    return module * teeth


def center_distance(module: float, z1: int, z2: int) -> float:
    return module * (z1 + z2) / 2.0


def lewis_form_factor(teeth: int) -> float:
    """Y for 20 deg full-depth teeth, linear interpolation between table values."""
    if teeth < _LEWIS_TEETH[0]:
        raise ValueError("fewer than 12 teeth: undercut, not covered by the table")
    if teeth >= _LEWIS_TEETH[-1]:
        return _LEWIS_Y[-1]
    i = bisect.bisect_right(_LEWIS_TEETH, teeth) - 1
    z0, z1 = _LEWIS_TEETH[i], _LEWIS_TEETH[i + 1]
    y0, y1 = _LEWIS_Y[i], _LEWIS_Y[i + 1]
    return y0 + (y1 - y0) * (teeth - z0) / (z1 - z0)


def pitch_line_velocity(module: float, teeth: int, rpm: float) -> float:
    """Pitch-line velocity in m/s."""
    return math.pi * pitch_diameter(module, teeth) * rpm / 60_000.0


def velocity_factor(v: float) -> float:
    """Barth velocity factor for cut or milled profiles, Kv = (6.1 + V) / 6.1."""
    return (6.1 + v) / 6.1


def lewis_bending_stress(torque: float, module: float, teeth: int,
                         face_width: float, rpm: float = 0.0) -> float:
    """sigma = Kv Wt / (F m Y), with tangential load Wt = 2 T / d."""
    d = pitch_diameter(module, teeth)
    wt = 2.0 * torque / d
    kv = velocity_factor(pitch_line_velocity(module, teeth, rpm))
    return kv * wt / (face_width * module * lewis_form_factor(teeth))
