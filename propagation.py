"""
Propagation parameter calculations (beta, alpha, vp, vg, Z_TE, Z_TM)
and extreme velocity identification for rectangular waveguide modes.
"""

from __future__ import annotations

import math
from typing import List, Tuple

from models import ETA_0, SPEED_OF_LIGHT, PropagationRecord, WaveguideMode


def compute_propagation_characteristics(
    sorted_modes: List[WaveguideMode], freq_ghz: float
) -> List[PropagationRecord]:
    """
    Calculate propagation parameters for all valid modes at operating frequency f.
    Modes with f <= fc are marked as 'Evanescent' along with attenuation alpha.
    """
    f_hz = freq_ghz * 1e9
    k0 = (2.0 * math.pi * f_hz) / SPEED_OF_LIGHT
    records: List[PropagationRecord] = []

    for mode in sorted_modes:
        fc_hz = mode.fc_ghz * 1e9
        if f_hz > fc_hz:
            root = math.sqrt(1.0 - (fc_hz / f_hz) ** 2)
            beta = k0 * root
            vp = SPEED_OF_LIGHT / root
            vg = SPEED_OF_LIGHT * root
            z_te = ETA_0 / root if mode.mode_type == "TE" else None
            z_tm = ETA_0 * root if mode.mode_type == "TM" else None

            records.append(
                PropagationRecord(
                    mode=mode,
                    status="Propagating",
                    beta=beta,
                    vp=vp,
                    vg=vg,
                    z_te=z_te,
                    z_tm=z_tm,
                )
            )
        else:
            kc = (2.0 * math.pi * fc_hz) / SPEED_OF_LIGHT
            alpha = kc * math.sqrt(max(0.0, 1.0 - (f_hz / fc_hz) ** 2))
            records.append(
                PropagationRecord(mode=mode, status="Evanescent", alpha=alpha)
            )

    return records


def find_extreme_velocity_modes(
    prop_records: List[PropagationRecord],
) -> Tuple[List[PropagationRecord], List[PropagationRecord]]:
    """
    Find propagating mode(s) with the highest phase velocity (vp)
    and the lowest group velocity (vg).
    """
    propagating = [r for r in prop_records if r.status == "Propagating"]
    if not propagating:
        return [], []

    max_vp = max(r.vp for r in propagating if r.vp is not None)
    min_vg = min(r.vg for r in propagating if r.vg is not None)

    highest_vp = [
        r for r in propagating if r.vp is not None and abs(r.vp - max_vp) / max_vp < 1e-9
    ]
    lowest_vg = [
        r for r in propagating if r.vg is not None and abs(r.vg - min_vg) / min_vg < 1e-9
    ]
    return highest_vp, lowest_vg

