# Where Do the Jones Polynomial Bounds Break?

[![tests](https://github.com/riyasattechnologies-arch/jones-bounds/actions/workflows/tests.yml/badge.svg)](https://github.com/riyasattechnologies-arch/jones-bounds/actions/workflows/tests.yml) ![Python](https://img.shields.io/badge/Python-3.10%2B-blue) ![Data: KnotInfo](https://img.shields.io/badge/data-KnotInfo-green) ![License: MIT](https://img.shields.io/badge/license-MIT-lightgrey)

**Testing two theorems that read knot topology off the Jones polynomial, on all 2,977 prime knots with up to 12 crossings, and finding exactly where they stop working.**

Two coefficients of the Jones polynomial, the second and the second-to-last, carry a surprising amount of
geometric information. For **alternating** knots, their sizes T = |β| + |β′| bound

- the **crosscap number** (non-orientable genus): Kalfagianni and Lee, *Crosscap numbers and the Jones polynomial*, 2016;
- the **hyperbolic volume**: Dasbach and Lin, *A volumish theorem for the Jones polynomial of alternating knots*, 2007.

Both theorems are proved only for alternating knots. This project checks them on every knot in
[KnotInfo](https://knotinfo.math.indiana.edu), then applies the same formulas to the 1,126 **non-alternating** knots
to see where they survive and where they break.

**Contents:** [Findings](#findings) · [The conjecture](#a-conjecture-and-29-predictions) · [Figures](#figures) · [Quick start](#quick-start) · [Using the package](#using-the-package) · [Structure](#repository-structure) · [Background](docs/background.md) · [References](#references)

---

## Findings

```mermaid
flowchart TB
    A["2,977 prime knots<br/>3–12 crossings"] --> B["1,851 alternating"]
    A --> C["1,126 non-alternating"]
    B --> B1["Both theorems hold on every knot<br/>crosscap 1,846/1,846 · volume 1,846/1,846"]
    C --> D["96 adequate"]
    C --> E["1,030 inadequate"]
    D --> D1["Crosscap bound: 63/63 hold<br/>Volume lower bound: 96/96 hold<br/>Volume upper bound: 93/96"]
    E --> E1["Crosscap bound: 17 failures<br/>Volume lower bound: 209 failures"]
    style B1 fill:#e7f1fb,stroke:#257de0
    style D1 fill:#e5f4e4,stroke:#00b894
    style E1 fill:#f9ece7,stroke:#f47230
```

| | Crosscap bound<br/>⌈T/3⌉ + 1 ≤ C(K) ≤ T + 1 | Volume lower bound<br/>v₈ (max(\|β\|, \|β′\|) − 1) ≤ Vol | Volume upper bound<br/>Vol ≤ 10 v₃ (T − 1) |
|---|---|---|---|
| **Alternating** (proved) | 1,846 / 1,846 | 1,846 / 1,846 | 1,846 / 1,846 |
| **Adequate non-alternating** | **63 / 63** | **96 / 96** | 93 / 96 |
| **Inadequate non-alternating** | 473 / 490 | 819 / 1,028 | 1,006 / 1,028 |

Crosscap counts use knots with known crosscap number, excluding the (2, p) torus knots as the theorem does.
Volume counts use hyperbolic knots.

1. **Both theorems check out on every alternating knot**, and the Kalfagianni–Lee lower bound is **exact for 420 of
   1,846 knots (23%)**. The crosscap number is never more than 3 above the lower bound.
2. **Adequacy is the dividing line.** Among non-alternating knots, *every* failure of the crosscap bound (17) and
   *every* failure of the volume lower bound (209) is an **inadequate** knot.
3. **The failures have opposite causes.** Crosscap failures happen when T is tiny (0–2) but the knot is complicated:
   the edge coefficients cancel, as in the torus knots 8₁₉ = T(3,4) and 10₁₂₄ = T(3,5). Volume failures happen at
   large T: for inadequate knots with T ≥ 12, the lower bound fails every time.
4. **The volume lower bound is nearly sharp.** On alternating knots, the smallest value of
   Vol / (max(|β|, |β′|) − 1) is 3.755 (knot 9₄₀), within 2.5% of the theorem's constant v₈ ≈ 3.664. The upper
   constant 10 v₃ ≈ 10.15 has room: no alternating knot here needs more than 6.31.

## A conjecture, and 29 predictions

> **Conjecture (supported by data, not proved).** For every prime adequate knot K that is not a (2, p) torus knot,
> ⌈T_K / 3⌉ + 1 ≤ C(K) ≤ T_K + 1.

It holds for all 1,846 alternating knots (where it is the Kalfagianni–Lee theorem) and for all 63 adequate
non-alternating knots with known crosscap number. Kalfagianni and Lee prove weaker bounds for adequate knots under
extra hypotheses (their Theorem 5.2); this asks whether the alternating constants survive.

**It makes testable predictions.** KnotInfo still lists 33 adequate knots with an unknown crosscap number. If the
conjecture holds, it raises the lower bound for **29** of them, for example from 2 ≤ C(12n₂₃) ≤ 4 to
**3 ≤ C(12n₂₃) ≤ 4**. The full list is in
[`results/predicted_crosscap_lower_bounds.csv`](results/predicted_crosscap_lower_bounds.csv). A crosscap-2 surface
for any of these knots would disprove the conjecture.

## Figures

![Crosscap number vs. T for each class of knot, with the Kalfagianni–Lee bounds](figures/crosscap_bounds.png)

*Each dot is a knot; the grey band is the range the Kalfagianni–Lee formula allows. Red circles are failures, all inadequate.*

![Hyperbolic volume vs. T for each class of knot](figures/volume_bounds.png)

![Failure rate of the volume lower bound for inadequate knots, by T](figures/volume_failure_rate.png)

## Quick start

Requires Python 3.10 or newer.

```bash
git clone https://github.com/riyasattechnologies-arch/jones-bounds.git
cd jones-bounds
pip install -r requirements.txt

python load_data.py              # build data/knots.csv from KnotInfo (no download needed)
python scripts/reproduce.py      # recompute every number in this README -> results/
pytest                           # 16 tests, including both theorems checked on every alternating knot
jupyter notebook                 # open the two notebooks
```

| Notebook | What it covers |
|---|---|
| [`1_crosscap_bounds.ipynb`](1_crosscap_bounds.ipynb) | Kalfagianni–Lee on every knot, the failures, the conjecture and its predictions |
| [`2_volumish_bounds.ipynb`](2_volumish_bounds.ipynb) | Dasbach–Lin on every knot, how sharp the constants are, where the bounds break |

## Using the package

```python
from jonesbounds import load_knots, crosscap_check, volume_check, predicted_crosscap_lower_bounds

knots = load_knots()                                   # 2,977 knots with T, crosscap range, volume, adequacy
cc = crosscap_check(knots)                             # Kalfagianni–Lee bounds vs. known crosscap numbers
print(cc.groupby("class")["holds"].agg(["sum", "size"]))

print(predicted_crosscap_lower_bounds(knots).head())   # what the conjecture predicts
```

| Module | What it does |
|---|---|
| `jonesbounds.data` | Builds the knot table from KnotInfo; extracts β, β′ and T; parses crosscap ranges |
| `jonesbounds.bounds` | The two theorems as functions: `kalfagianni_lee_bounds`, `dasbach_lin_bounds` |
| `jonesbounds.analysis` | Checks every knot, classifies the failures, computes observed constants and predictions |

## How it works

```mermaid
flowchart LR
    A[("KnotInfo")] --> B["Extract β, β′<br/>T = |β| + |β′|"]
    B --> C["Kalfagianni–Lee<br/>crosscap bounds"]
    B --> D["Dasbach–Lin<br/>volume bounds"]
    C --> E["Compare with known<br/>crosscap numbers"]
    D --> F["Compare with<br/>hyperbolic volumes"]
    E --> G["Split by class:<br/>alternating · adequate · inadequate"]
    F --> G
    G --> H["Conjecture +<br/>29 predictions"]
```

See [docs/background.md](docs/background.md) for the mathematics behind each step.

## Repository structure

```
jones-bounds/
├── jonesbounds/                  Python package: data, bounds, analysis
├── 1_crosscap_bounds.ipynb       Kalfagianni–Lee: verification, failures, conjecture
├── 2_volumish_bounds.ipynb       Dasbach–Lin: verification, sharpness, failures
├── scripts/reproduce.py          Recomputes every reported number
├── results/                      metrics.json + CSV tables of failures and predictions
├── tests/                        16 tests (pytest)
├── figures/                      Plots used in this README
├── docs/background.md            The mathematics, in plain language
├── load_data.py                  Builds data/knots.csv
├── .github/workflows/tests.yml   Runs the tests on every push
└── pyproject.toml · requirements.txt · CITATION.cff · LICENSE
```

## Limitations

- Knots with at most 12 crossings only; the adequate non-alternating sample is small (63 knots with known crosscap number).
- Agreement on examples is evidence for the conjecture, not a proof.
- KnotInfo's adequacy, crosscap and volume data are taken as given.

## References

- E. Kalfagianni and C. R. S. Lee, *Crosscap numbers and the Jones polynomial*, Advances in Mathematics 286 (2016). [arXiv:1408.4493](https://arxiv.org/abs/1408.4493)
- O. T. Dasbach and X.-S. Lin, *A volumish theorem for the Jones polynomial of alternating knots*, Pacific Journal of Mathematics 231 (2007). [arXiv:math/0403448](https://arxiv.org/abs/math/0403448)
- R. McConkey, *Linear bounds of the crosscap number of knots*, Algebraic & Geometric Topology 25 (2025). [arXiv:2308.09159](https://arxiv.org/abs/2308.09159)
- M. Lackenby, *The volume of hyperbolic alternating link complements*, with an appendix by I. Agol and D. Thurston, Proc. London Math. Soc. (2004)
- L. H. Kauffman, *State models and the Jones polynomial*, Topology 26 (1987)
- C. Livingston and A. H. Moore, *KnotInfo: Table of Knot Invariants*, [knotinfo.math.indiana.edu](https://knotinfo.math.indiana.edu)

## Related project

[knot-ml](https://github.com/riyasattechnologies-arch/knot-ml): neural networks that predict hyperbolic volume from the full Jones polynomial.

## Author

**Sher Baz Riasat**, Computer Science and Applied Mathematics, Texas State University

## Acknowledgments

Knot data from KnotInfo: Table of Knot Invariants by C. Livingston and A. H. Moore, accessed through the
`database_knotinfo` Python package.

## License

Code released under the [MIT License](LICENSE).
