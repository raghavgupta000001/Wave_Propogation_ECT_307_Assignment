"""
Physical constants and data record definitions for the rectangular waveguide analyzer.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Optional

# Physical constants in SI units
SPEED_OF_LIGHT: float = 2.99792458e8  # m/s in vacuum / air
MU_0: float = 4.0e-7 * math.pi        # permeability of free space (H/m)
ETA_0: float = MU_0 * SPEED_OF_LIGHT  # free-space intrinsic impedance (~376.73 ohm)

EXACT_DEGENERACY_TOL_GHZ: float = 1e-6
NEAR_DEGENERACY_REL_TOL: float = 0.005  # 0.5% tolerance for near-degenerate modes


@dataclass(frozen=True)
class WaveguideMode:
    """Stores a single valid TE or TM waveguide mode and its cutoff frequency."""

    mode_type: str  # "TE" or "TM"
    m: int
    n: int
    name: str
    fc_ghz: float


@dataclass
class PropagationRecord:
    """Stores propagation parameters of a mode at a given operating frequency."""

    mode: WaveguideMode
    status: str  # "Propagating" or "Evanescent"
    beta: Optional[float] = None
    alpha: Optional[float] = None
    vp: Optional[float] = None
    vg: Optional[float] = None
    z_te: Optional[float] = None
    z_tm: Optional[float] = None

