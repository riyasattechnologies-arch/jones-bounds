"""Check the bounds on every knot and summarize where they hold and where they fail."""
from __future__ import annotations

import numpy as np
import pandas as pd

from .bounds import dasbach_lin_bounds, is_two_bridge_torus, kalfagianni_lee_bounds


def knot_class(df: pd.DataFrame) -> pd.Series:
    """Label each knot alternating / adequate non-alternating / inadequate non-alternating."""
    return np.select([df["alternating"], df["adequate"]],
                     ["alternating", "adequate non-alternating"], "inadequate non-alternating")


def crosscap_check(df: pd.DataFrame) -> pd.DataFrame:
    """Compare known crosscap numbers with the Kalfagianni-Lee bounds.

    The theorem is proved only for alternating knots; for other knots the same formula is applied as a
    test of whether it might extend. (2, p) torus knots are excluded, as in the theorem.
    """
    k = df[df["crosscap_known"] & ~df["name"].map(is_two_bridge_torus)].copy()
    k["kl_lower"], k["kl_upper"] = kalfagianni_lee_bounds(k["T"])
    k["C"] = k["crosscap_lo"]
    k["class"] = knot_class(k)
    k["below_lower"] = k["C"] < k["kl_lower"]
    k["above_upper"] = k["C"] > k["kl_upper"]
    k["holds"] = ~(k["below_lower"] | k["above_upper"])
    k["lower_is_exact"] = k["C"] == k["kl_lower"]
    k["gap_above_lower"] = k["C"] - k["kl_lower"]
    return k


def volume_check(df: pd.DataFrame) -> pd.DataFrame:
    """Compare hyperbolic volumes with the Dasbach-Lin bounds on every hyperbolic knot."""
    h = df[df["hyperbolic"]].copy()
    h["dl_lower"], h["dl_upper"] = dasbach_lin_bounds(h["beta"], h["beta_prime"])
    h["class"] = knot_class(h)
    h["lower_holds"] = h["volume"] >= h["dl_lower"]
    h["upper_holds"] = h["volume"] <= h["dl_upper"]
    return h


def predicted_crosscap_lower_bounds(df: pd.DataFrame) -> pd.DataFrame:
    """Adequate knots whose crosscap number is unknown, with the lower bound the conjecture would give.

    Conjecture (supported, not proved): the Kalfagianni-Lee bounds hold for adequate knots.
    If so, these knots have crosscap number at least ``conjectured_lower``.
    """
    u = df[~df["crosscap_known"] & df["adequate"]].copy()
    u["conjectured_lower"], u["conjectured_upper"] = kalfagianni_lee_bounds(u["T"])
    u["new_lower"] = np.maximum(u["crosscap_lo"], u["conjectured_lower"])
    u["new_upper"] = np.minimum(u["crosscap_hi"], u["conjectured_upper"])
    u["narrows_range"] = (u["new_lower"] > u["crosscap_lo"]) | (u["new_upper"] < u["crosscap_hi"])
    cols = ["name", "crossing_number", "T", "crosscap_lo", "crosscap_hi", "conjectured_lower", "new_lower",
            "new_upper", "narrows_range"]
    return u[cols].sort_values(["narrows_range", "name"], ascending=[False, True]).reset_index(drop=True)


def observed_volume_constants(df: pd.DataFrame) -> pd.DataFrame:
    """The best constants the data allows, per knot class, compared with the theorem's v8 and 10 v3.

    upper constant = max vol / (T - 1);  lower constant = min vol / (max(|beta|, |beta'|) - 1).
    """
    h = volume_check(df)
    m = np.maximum(h["beta"].abs(), h["beta_prime"].abs())
    rows = []
    for cls, g in h.groupby("class"):
        mg = m[g.index]
        up = g[g["T"] > 1]
        lo = g[mg > 1]
        rows.append({
            "class": cls,
            "knots": len(g),
            "max vol/(T-1)": (up["volume"] / (up["T"] - 1)).max(),
            "min vol/(max-1)": (lo["volume"] / (mg[lo.index] - 1)).min(),
            "knot achieving min": lo.loc[(lo["volume"] / (mg[lo.index] - 1)).idxmin(), "name"],
        })
    return pd.DataFrame(rows)


def summarize(df: pd.DataFrame) -> dict:
    """Every headline number in the README, computed from the data."""
    cc = crosscap_check(df)
    vol = volume_check(df)
    pred = predicted_crosscap_lower_bounds(df)
    out = {"n_knots": int(len(df)), "n_crosscap_unknown": int((~df["crosscap_known"]).sum())}
    for cls, g in cc.groupby("class"):
        out[f"crosscap[{cls}]"] = {
            "knots": int(len(g)), "bound_holds": int(g["holds"].sum()),
            "below_lower": int(g["below_lower"].sum()), "above_upper": int(g["above_upper"].sum()),
            "lower_bound_exact": int(g["lower_is_exact"].sum()),
        }
    for cls, g in vol.groupby("class"):
        out[f"volume[{cls}]"] = {
            "knots": int(len(g)), "lower_holds": int(g["lower_holds"].sum()), "upper_holds": int(g["upper_holds"].sum()),
        }
    out["adequate_unknown_crosscap"] = int(len(pred))
    out["adequate_unknown_narrowed_by_conjecture"] = int(pred["narrows_range"].sum())
    return out
