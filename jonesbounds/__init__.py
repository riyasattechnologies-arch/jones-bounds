"""jonesbounds: testing Jones-polynomial bounds on crosscap number and hyperbolic volume against KnotInfo."""

from .data import DATA_PATH, build_dataset, load_knots, parse_crosscap, parse_jones_vector, edge_coefficients
from .bounds import (V3, V8, dasbach_lin_bounds, kalfagianni_lee_bounds, is_two_bridge_torus)
from .analysis import (crosscap_check, volume_check, predicted_crosscap_lower_bounds, observed_volume_constants,
                       summarize)

__version__ = "1.0.0"

__all__ = [
    "DATA_PATH", "build_dataset", "load_knots", "parse_crosscap", "parse_jones_vector", "edge_coefficients",
    "V3", "V8", "dasbach_lin_bounds", "kalfagianni_lee_bounds", "is_two_bridge_torus",
    "crosscap_check", "volume_check", "predicted_crosscap_lower_bounds", "observed_volume_constants", "summarize",
]
