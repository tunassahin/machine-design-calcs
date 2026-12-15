# mdcalc — Machine Design Calculations

![tests](https://github.com/tunassahin/machine-design-calcs/actions/workflows/tests.yml/badge.svg)

Small, **tested** Python functions for the hand calculations that come up in everyday mechanical design: shafts, bolted joints, spur gears and beams. Every formula is documented in its docstring and checked against textbook values (Shigley's *Mechanical Engineering Design*, ISO 898-1).

Units are consistent SI-mm throughout: **N, mm, MPa, N·mm**.

## Modules

| Module | What it covers |
|---|---|
| `mdcalc.shafts` | bending / torsional / von Mises stress, static safety factor, minimum shaft diameter, torque from power & rpm |
| `mdcalc.bolts` | ISO tensile stress area, preload by property class (4.6 … 12.9), tightening torque, joint constant, separation load |
| `mdcalc.gears` | pitch diameter, center distance, Lewis form factor (20° full depth, interpolated), Barth velocity factor, Lewis bending stress |
| `mdcalc.beams` | second moments of area, cantilever and simply-supported deflections, bending stress |

## Install

```bash
pip install git+https://github.com/tunassahin/machine-design-calcs
```

## Example: sizing a gearbox input shaft

```python
from mdcalc import shafts, gears, bolts

# 3 kW motor at 1450 rpm, 150 N·m bending at the gear seat, C45 steel (Sy ≈ 350 MPa)
T = shafts.torque_from_power(3000, 1450)          # ≈ 19 757 N·mm
d = shafts.min_diameter(150_000, T, 350, safety=2.5)
print(f"min shaft diameter: {d:.1f} mm")          # 22.2 mm → use a 25 mm shaft

# Pinion: module 2, 20 teeth, 20 mm face width
s = gears.lewis_bending_stress(T, module=2, teeth=20, face_width=20, rpm=1450)
print(f"Lewis bending stress: {s:.1f} MPa")        # ≈ 114.9 MPa

# M10 class 8.8 bolt, reusable joint
Fi = bolts.preload(10, "8.8")                      # ≈ 26.1 kN
print(f"tightening torque: {bolts.tightening_torque(10, Fi) / 1000:.0f} N·m")  # ≈ 52 N·m
```

## Tests

```bash
pip install -e . pytest
pytest
```

The test suite checks results against known reference values (e.g. M10 stress area = 58.0 mm², Lewis Y for 20 teeth = 0.322) and against self-consistency (a shaft sized with `min_diameter` must give exactly the requested safety factor). Tests run on every push via GitHub Actions.

## Roadmap

- Fatigue: Marin factors, Goodman / ASME-elliptic criteria for shafts
- Bearing life (L10) selection
- AGMA bending and contact stress for gears
- Simple CLI for quick checks from the terminal

## License

MIT
