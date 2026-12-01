"""Recompute every number in the README and write the results files.

Run from the repository root:  python scripts/reproduce.py
Writes results/metrics.json, results/crosscap_failures.csv, results/volume_failures_adequate.csv and
results/predicted_crosscap_lower_bounds.csv.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from jonesbounds import (crosscap_check, load_knots, observed_volume_constants,  # noqa: E402
                         predicted_crosscap_lower_bounds, summarize, volume_check)

OUT = ROOT / "results"


def main():
    df = load_knots()
    OUT.mkdir(exist_ok=True)
    metrics = summarize(df)
    consts = observed_volume_constants(df)
    metrics["observed_volume_constants"] = consts.round(4).to_dict(orient="records")
    (OUT / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")

    cc = crosscap_check(df)
    cc[~cc["holds"]][["name", "crossing_number", "T", "C", "kl_lower", "kl_upper", "class", "turaev_genus", "genus"]] \
        .to_csv(OUT / "crosscap_failures.csv", index=False)
    vol = volume_check(df)
    vol[(vol["class"] == "adequate non-alternating") & ~vol["upper_holds"]][
        ["name", "T", "volume", "dl_upper"]].round(4).to_csv(OUT / "volume_failures_adequate.csv", index=False)
    predicted_crosscap_lower_bounds(df).to_csv(OUT / "predicted_crosscap_lower_bounds.csv", index=False)

    print(json.dumps(metrics, indent=2))
    print("\nWrote results/ (metrics.json and three CSV tables)")


if __name__ == "__main__":
    main()
