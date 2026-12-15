import math

import pytest

from mdcalc import beams, bolts, gears, shafts


# ---------- shafts ----------
def test_min_diameter_gives_requested_safety_factor():
    m, t, sy = 150_000.0, 200_000.0, 350.0
    d = shafts.min_diameter(m, t, sy, safety=2.5)
    assert shafts.safety_factor(m, t, d, sy) == pytest.approx(2.5)


def test_pure_torsion_von_mises():
    t, d = 100_000.0, 20.0
    tau = 16 * t / (math.pi * d**3)
    assert shafts.von_mises(0.0, t, d) == pytest.approx(math.sqrt(3) * tau)


def test_torque_from_power():
    # 1 kW at 955 rpm ~ 10 N*m
    assert shafts.torque_from_power(1000, 955) == pytest.approx(10_000, rel=1e-3)


# ---------- bolts ----------
def test_m10_stress_area_matches_iso():
    assert bolts.tensile_stress_area(10) == pytest.approx(58.0, abs=0.1)


def test_m10_88_preload_and_torque():
    fi = bolts.preload(10, "8.8")
    assert fi == pytest.approx(0.75 * 58.0 * 600, rel=2e-3)   # ~26.1 kN
    t = bolts.tightening_torque(10, fi)
    assert t / 1000 == pytest.approx(52.2, abs=0.3)          # ~52 N*m


def test_separation_load_exceeds_preload():
    c = bolts.joint_constant(1.0, 4.0)
    assert c == pytest.approx(0.2)
    assert bolts.separation_load(10_000, c) == pytest.approx(12_500)


# ---------- gears ----------
def test_lewis_factor_table_and_interpolation():
    assert gears.lewis_form_factor(20) == pytest.approx(0.322)
    assert gears.lewis_form_factor(23) == pytest.approx((0.331 + 0.337) / 2)
    with pytest.raises(ValueError):
        gears.lewis_form_factor(10)


def test_lewis_stress_static():
    # T = 50 N*m, m = 2, z = 20 -> d = 40, Wt = 2500 N, F = 20
    s = gears.lewis_bending_stress(50_000, 2, 20, 20)
    assert s == pytest.approx(2500 / (20 * 2 * 0.322))


def test_center_distance():
    assert gears.center_distance(2.5, 18, 54) == pytest.approx(90.0)


# ---------- beams ----------
def test_cantilever_steel_bar():
    i = beams.i_rectangle(20, 40)
    assert i == pytest.approx(106_666.67, rel=1e-6)
    d = beams.cantilever_end_load(1000, 500, 210_000, i)
    assert d == pytest.approx(1000 * 500**3 / (3 * 210_000 * i))


def test_tube_reduces_to_circle():
    assert beams.i_tube(30, 0) == pytest.approx(beams.i_circle(30))


def test_simply_supported_ratios():
    e, i, l = 70_000, 1e5, 1000
    # equal total load: UDL deflects 5/8 as much as a central point load
    f = 1000
    ratio = beams.simply_supported_udl(f / l, l, e, i) / beams.simply_supported_center_load(f, l, e, i)
    assert ratio == pytest.approx(5 / 8)
