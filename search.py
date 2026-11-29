"""
Searching and filtering routines for sorted waveguide modes:
  - O(1) hash-table lookup by mode name (e.g., TE10, TM11)
  - O(log N + K) binary-search filtering below a frequency or inside a cutoff range
"""

from __future__ import annotations

from typing import Dict, List, Optional

from models import WaveguideMode


def _lower_bound_fc(sorted_modes: List[WaveguideMode], target_fc: float) -> int:
    """Return first index where mode.fc_ghz >= target_fc using binary search."""
    low, high = 0, len(sorted_modes)
    while low < high:
        mid = (low + high) // 2
        if sorted_modes[mid].fc_ghz < target_fc:
            low = mid + 1
        else:
            high = mid
    return low


def _upper_bound_fc(sorted_modes: List[WaveguideMode], target_fc: float) -> int:
    """Return first index where mode.fc_ghz > target_fc using binary search."""
    low, high = 0, len(sorted_modes)
    while low < high:
        mid = (low + high) // 2
        if sorted_modes[mid].fc_ghz <= target_fc:
            low = mid + 1
        else:
            high = mid
    return low


def find_modes_below_frequency(
    sorted_modes: List[WaveguideMode], freq_ghz: float
) -> List[WaveguideMode]:
    """Find all modes with cutoff frequency strictly below freq_ghz."""
    idx = _lower_bound_fc(sorted_modes, freq_ghz)
    return sorted_modes[:idx]


def find_modes_in_cutoff_range(
    sorted_modes: List[WaveguideMode], f_low_ghz: float, f_high_ghz: float
) -> List[WaveguideMode]:
    """Find all modes whose cutoff frequencies lie within [f_low_ghz, f_high_ghz]."""
    if f_low_ghz > f_high_ghz:
        return []
    start = _lower_bound_fc(sorted_modes, f_low_ghz)
    end = _upper_bound_fc(sorted_modes, f_high_ghz)
    return sorted_modes[start:end]


def build_mode_lookup_table(modes: List[WaveguideMode]) -> Dict[str, WaveguideMode]:
    """Build a dictionary mapping normalized mode names to WaveguideMode records."""
    return {mode.name.upper(): mode for mode in modes}


def search_mode_by_name(
    lookup_table: Dict[str, WaveguideMode], query: str
) -> Optional[WaveguideMode]:
    """Search for a specific mode such as 'TE10' or 'tm11'."""
    normalized = query.strip().upper().replace(" ", "").replace("_", "")
    return lookup_table.get(normalized)

