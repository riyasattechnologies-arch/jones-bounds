"""Build and load a table of knot invariants from KnotInfo.

Every prime knot with 3 to 12 crossings that has Jones polynomial data is included (2,977 knots).
KnotInfo (https://knotinfo.math.indiana.edu) is maintained by C. Livingston and A. H. Moore;
the ``database_knotinfo`` package ships a copy.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = REPO_ROOT / "data" / "knots.csv"


def parse_jones_vector(text: str):
    """Parse KnotInfo's ``[min_degree, max_degree, c0, c1, ...]`` into (min_degree, max_degree, coefficients).

    Example: the figure-eight knot 4_1 is ``[-2, 2, 1, -1, 1, -1, 1]``, i.e. V(t) = t^-2 - t^-1 + 1 - t + t^2.
    """
    if not text:
        return None
    nums = [int(x) for x in text.strip("[]").split(",")]
    return nums[0], nums[1], nums[2:]


def edge_coefficients(coefficients):
    """Return (beta, beta_prime): the second-highest and second-lowest coefficients of V(t).

    With V(t) = alpha t^n + beta t^(n-1) + ... + beta' t^(s+1) + alpha' t^s, KnotInfo lists coefficients
    from the lowest power up, so beta' is ``coefficients[1]`` and beta is ``coefficients[-2]``.
    """
    if len(coefficients) < 2:
        return 0, 0
    return coefficients[-2], coefficients[1]


def parse_crosscap(text: str):
    """Parse a KnotInfo crosscap number: ``'3'`` -> (3, 3); an unresolved range ``'[2,5]'`` -> (2, 5)."""
    text = text.strip()
    if text.startswith("["):
        lo, hi = (int(x) for x in text.strip("[]").split(","))
        return lo, hi
    return int(text), int(text)


def _parse_range_low(text: str):
    text = (text or "").strip()
    if not text:
        return None
    return int(text.strip("[]").split(",")[0])


def build_dataset(path: Path = DATA_PATH) -> pd.DataFrame:
    """Extract the knot table and save it as CSV."""
    from database_knotinfo import link_list

    rows = []
    for k in link_list()[1:]:            # row 0 of the package is a header row
        if not k["crossing_number"] or int(k["crossing_number"]) < 3:
            continue
        jones = parse_jones_vector(k["jones_polynomial_vector"])
        if jones is None:
            continue
        lo_deg, hi_deg, coeffs = jones
        beta, beta_prime = edge_coefficients(coeffs)
        cc_lo, cc_hi = parse_crosscap(k["crosscap_number"])
        vol = k["volume"]
        rows.append({
            "name": k["name"],
            "crossing_number": int(k["crossing_number"]),
            "alternating": k["alternating"] == "Y",
            "adequate": k["adequate"] == "Y",
            "quasi_alternating": {"Y": True, "N": False}.get(k["quasi_alternating"]),
            "turaev_genus_min": _parse_range_low(k["turaev_genus"]),
            "turaev_genus": k["turaev_genus"],
            "genus": int(k["three_genus"]),
            "crosscap_lo": cc_lo,
            "crosscap_hi": cc_hi,
            "volume": float(vol) if vol not in ("", "Not Hyperbolic") else 0.0,
            "jones_min_degree": lo_deg,
            "jones_max_degree": hi_deg,
            "jones_coefficients": " ".join(map(str, coeffs)),
            "beta": beta,
            "beta_prime": beta_prime,
        })
    df = pd.DataFrame(rows)
    df["T"] = df["beta"].abs() + df["beta_prime"].abs()
    df["crosscap_known"] = df["crosscap_lo"] == df["crosscap_hi"]
    df["hyperbolic"] = df["volume"] > 0
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    return df


def load_knots(path: Path = DATA_PATH) -> pd.DataFrame:
    """Load the knot table, building it from KnotInfo on first use."""
    if not Path(path).exists():
        build_dataset(path)
    return pd.read_csv(path)
