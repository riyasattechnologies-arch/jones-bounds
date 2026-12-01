"""Dataset-wide checks. The theorems must hold on every alternating knot; the observed patterns are
pinned so any change in the data or code is noticed."""
import pytest

from jonesbounds import crosscap_check, load_knots, predicted_crosscap_lower_bounds, volume_check


@pytest.fixture(scope="module")
def knots():
    return load_knots()


def test_dataset(knots):
    assert len(knots) == 2977
    assert knots["alternating"].sum() == 1851
    assert (~knots["crosscap_known"]).sum() == 573


def test_crosscap_one_means_two_bridge_torus(knots):
    names = set(knots.loc[knots["crosscap_lo"] == 1, "name"])
    assert names == {"3_1", "5_1", "7_1", "9_1", "11a_367"}


def test_kalfagianni_lee_theorem_on_alternating_knots(knots):
    alt = crosscap_check(knots).query("`class` == 'alternating'")
    assert len(alt) == 1846 and alt["holds"].all()


def test_dasbach_lin_theorem_on_alternating_knots(knots):
    alt = volume_check(knots).query("`class` == 'alternating'")
    assert len(alt) == 1846 and alt["lower_holds"].all() and alt["upper_holds"].all()


def test_crosscap_bound_holds_on_adequate_knots(knots):
    adq = crosscap_check(knots).query("`class` == 'adequate non-alternating'")
    assert len(adq) == 63 and adq["holds"].all()


def test_crosscap_failures_are_all_inadequate(knots):
    fails = crosscap_check(knots).query("not holds")
    assert len(fails) == 17 and (fails["class"] == "inadequate non-alternating").all()


def test_volume_lower_bound_on_adequate_knots(knots):
    adq = volume_check(knots).query("`class` == 'adequate non-alternating'")
    assert adq["lower_holds"].all() and (~adq["upper_holds"]).sum() == 3


def test_predictions(knots):
    pred = predicted_crosscap_lower_bounds(knots)
    assert len(pred) == 33 and pred["narrows_range"].sum() == 29
