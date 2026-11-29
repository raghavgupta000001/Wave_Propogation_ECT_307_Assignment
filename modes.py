"""
Mode generation, cutoff frequency calculation, Merge Sort ranking,
dominant mode identification, and degeneracy detection.
"""

from __future__ import annotations

import math
from typing import List, Set, Tuple

from models import (
    EXACT_DEGENERACY_TOL_GHZ,
    NEAR_DEGENERACY_REL_TOL,
    SPEED_OF_LIGHT,
    WaveguideMode,
)


def calculate_cutoff_frequency_ghz(a_mm: float, b_mm: float, m: int, n: int) -> float:
    """Compute cutoff frequency fc (in GHz) for mode indices (m, n)."""
    a_m = a_mm * 1e-3
    b_m = b_mm * 1e-3
    fc_hz = (SPEED_OF_LIGHT / 2.0) * math.sqrt((m / a_m) ** 2 + (n / b_m) ** 2)
    return fc_hz * 1e-9


def generate_valid_modes(
    a_mm: float, b_mm: float, m_max: int, n_max: int
) -> List[WaveguideMode]:
    """
    Generate all valid TE and TM modes up to (m_max, n_max) without duplicates.
    TE_00 and TM_m0 / TM_0n modes do not exist and are excluded.
    """
    modes: List[WaveguideMode] = []
    seen_keys: Set[Tuple[str, int, int]] = set()

    # Valid TE modes: 0 <= m <= m_max, 0 <= n <= n_max, (m, n) != (0, 0)
    for m in range(0, m_max + 1):
        for n in range(0, n_max + 1):
            if m == 0 and n == 0:
                continue
            key = ("TE", m, n)
            if key not in seen_keys:
                seen_keys.add(key)
                fc = calculate_cutoff_frequency_ghz(a_mm, b_mm, m, n)
                modes.append(WaveguideMode("TE", m, n, f"TE{m}{n}", fc))

    # Valid TM modes: m >= 1 and n >= 1
    for m in range(1, m_max + 1):
        for n in range(1, n_max + 1):
            key = ("TM", m, n)
            if key not in seen_keys:
                seen_keys.add(key)
                fc = calculate_cutoff_frequency_ghz(a_mm, b_mm, m, n)
                modes.append(WaveguideMode("TM", m, n, f"TM{m}{n}", fc))

    return modes


def _mode_sort_key(mode: WaveguideMode) -> Tuple[float, int, int, str]:
    """Sort key: ascending fc, then m, n, and TE before TM on exact ties."""
    return (round(mode.fc_ghz, 12), mode.m, mode.n, mode.mode_type)


def _merge(left: List[WaveguideMode], right: List[WaveguideMode]) -> List[WaveguideMode]:
    """Merge two sorted mode lists in ascending cutoff order."""
    merged: List[WaveguideMode] = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if _mode_sort_key(left[i]) <= _mode_sort_key(right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def merge_sort_modes(modes: List[WaveguideMode]) -> List[WaveguideMode]:
    """Sort modes in ascending order of cutoff frequency using Merge Sort (O(N log N))."""
    if len(modes) <= 1:
        return list(modes)

    mid = len(modes) // 2
    left_sorted = merge_sort_modes(modes[:mid])
    right_sorted = merge_sort_modes(modes[mid:])
    return _merge(left_sorted, right_sorted)


def identify_dominant_modes(sorted_modes: List[WaveguideMode]) -> List[WaveguideMode]:
    """Return the dominant mode(s) having the lowest cutoff frequency."""
    if not sorted_modes:
        return []
    min_fc = sorted_modes[0].fc_ghz
    return [
        m for m in sorted_modes if abs(m.fc_ghz - min_fc) <= EXACT_DEGENERACY_TOL_GHZ
    ]


def find_degenerate_groups(
    sorted_modes: List[WaveguideMode],
    rel_tol: float = NEAR_DEGENERACY_REL_TOL,
) -> List[Tuple[str, List[WaveguideMode]]]:
    """Identify modes with identical or nearly identical cutoff frequencies."""
    groups: List[Tuple[str, List[WaveguideMode]]] = []
    n = len(sorted_modes)
    i = 0

    while i < n:
        cluster = [sorted_modes[i]]
        j = i + 1
        while j < n:
            base_fc = cluster[0].fc_ghz
            curr_fc = sorted_modes[j].fc_ghz
            if base_fc > 0 and (curr_fc - base_fc) / base_fc <= rel_tol:
                cluster.append(sorted_modes[j])
                j += 1
            else:
                break

        if len(cluster) > 1:
            spread = cluster[-1].fc_ghz - cluster[0].fc_ghz
            if spread <= EXACT_DEGENERACY_TOL_GHZ:
                label = "Exact Degenerate"
            else:
                label = f"Near-Degenerate (<= {rel_tol * 100:.2f}%)"
            groups.append((label, cluster))
        i = j

    return groups

