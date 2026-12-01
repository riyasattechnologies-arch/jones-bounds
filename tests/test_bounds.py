"""Unit tests: parsing, edge coefficients and the two bound formulas."""
import numpy as np
import pytest

from jonesbounds import (V3, V8, dasbach_lin_bounds, edge_coefficients, kalfagianni_lee_bounds, parse_crosscap,
                         parse_jones_vector)


def test_parse_figure_eight():
    assert parse_jones_vector("[-2, 2, 1, -1, 1, -1, 1]") == (-2, 2, [1, -1, 1, -1, 1])


def test_edge_coefficients_figure_eight():
    # V(4_1) = t^-2 - t^-1 + 1 - t + t^2: second-highest and second-lowest coefficients are both -1
    beta, beta_prime = edge_coefficients([1, -1, 1, -1, 1])
    assert (beta, beta_prime) == (-1, -1)


def test_edge_coefficients_order():
    # coefficients listed from lowest power up: beta' is the 2nd entry, beta the 2nd-to-last
    assert edge_coefficients([1, 2, 3, 4, 5]) == (4, 2)


def test_parse_crosscap():
    assert parse_crosscap("3") == (3, 3)
    assert parse_crosscap("[2,5]") == (2, 5)


def test_kalfagianni_lee_figure_eight():
    # 4_1 has T = 2, so 2 <= C <= 3; its crosscap number is 2
    lo, hi = kalfagianni_lee_bounds([2])
    assert (lo[0], hi[0]) == (2, 3)


def test_kalfagianni_lee_links():
    lo, hi = kalfagianni_lee_bounds([6], components=2)
    assert (lo[0], hi[0]) == (2, 6)


def test_dasbach_lin_figure_eight():
    # vol(4_1) = 2.0299 lies between v8 * 0 and 10 v3 * 1
    lo, hi = dasbach_lin_bounds([-1], [-1])
    assert lo[0] == pytest.approx(0) and hi[0] == pytest.approx(10 * V3)
    assert lo[0] <= 2.0299 <= hi[0]


def test_constants():
    assert V3 == pytest.approx(1.01494, abs=1e-5)
    assert V8 == pytest.approx(3.66386, abs=1e-5)
