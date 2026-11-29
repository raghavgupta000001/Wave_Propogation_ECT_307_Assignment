"""
Formatted console output and interactive search menu for the waveguide analyzer.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

from models import PropagationRecord, WaveguideMode
from modes import find_degenerate_groups, identify_dominant_modes
from propagation import find_extreme_velocity_modes
from search import (
    find_modes_below_frequency,
    find_modes_in_cutoff_range,
    search_mode_by_name,
)


def _fmt_vel(vel_ms: Optional[float]) -> str:
    return f"{vel_ms:.4e}" if vel_ms is not None else "--"


def display_analysis_report(
    a_mm: float,
    b_mm: float,
    freq_ghz: float,
    m_max: int,
    n_max: int,
    raw_modes: List[WaveguideMode],
    sorted_modes: List[WaveguideMode],
    prop_records: List[PropagationRecord],
) -> None:
    """Print complete mode list, sorted cutoffs, degeneracies, and propagation table."""
    print("=" * 84)
    print("         RECTANGULAR WAVEGUIDE MODE & PROPAGATION ANALYSIS REPORT")
    print("=" * 84)
    print(f"Waveguide Geometry : a = {a_mm:.3f} mm (broad), b = {b_mm:.3f} mm (narrow)")
    print(f"Operating Frequency: f = {freq_ghz:.4f} GHz  |  Medium: Air (eps_r = 1, mu_r = 1)")
    print(f"Mode Index Limits  : 0 <= m <= {m_max}, 0 <= n <= {n_max}")
    if a_mm < b_mm:
        print("Note: Broad dimension a < b; TE01 becomes dominant instead of TE10.")
    print("-" * 84)

    te_names = [m.name for m in raw_modes if m.mode_type == "TE"]
    tm_names = [m.name for m in raw_modes if m.mode_type == "TM"]
    print(f"\n[A] Valid Modes Generated (Total = {len(raw_modes)}: {len(te_names)} TE, {len(tm_names)} TM)")
    print("  TE Modes:", ", ".join(te_names) if te_names else "None")
    print("  TM Modes:", ", ".join(tm_names) if tm_names else "None")

    print("\n[B] Cutoff Frequencies (Sorted Ascending via Merge Sort)")
    print(f"  {'Rank':<6}{'Mode':<10}{'Type':<8}{'(m, n)':<10}{'fc (GHz)':>14}")
    print("  " + "-" * 50)
    for idx, mode in enumerate(sorted_modes, start=1):
        print(
            f"  {idx:<6}{mode.name:<10}{mode.mode_type:<8}"
            f"{f'({mode.m},{mode.n})':<10}{mode.fc_ghz:>14.6f}"
        )

    dominant = identify_dominant_modes(sorted_modes)
    dom_str = ", ".join(f"{d.name} (fc = {d.fc_ghz:.4f} GHz)" for d in dominant)
    print(f"\n  Dominant Mode(s) : {dom_str}")

    five_str = ", ".join(f"{m.name} ({m.fc_ghz:.4f} GHz)" for m in sorted_modes[:5])
    print(f"  First Five Modes : {five_str}")

    deg_groups = find_degenerate_groups(sorted_modes)
    print("\n  Degenerate / Nearly Identical Cutoff Modes:")
    if not deg_groups:
        print("    None found within the selected mode range.")
    else:
        for label, cluster in deg_groups:
            names = ", ".join(f"{m.name} ({m.fc_ghz:.5f} GHz)" for m in cluster)
            print(f"    - {label}: {names}")

    prop_modes = find_modes_below_frequency(sorted_modes, freq_ghz)
    print(f"\n[C] Propagation Characteristics at f = {freq_ghz:.4f} GHz")
    print(f"  Propagating Modes Count (Binary Search fc < f): {len(prop_modes)} / {len(sorted_modes)}")
    print(
        f"\n  {'Mode':<8}{'fc (GHz)':>10}  {'Status':<13}{'beta (rad/m)':>13}"
        f"{'vp (m/s)':>13}{'vg (m/s)':>13}{'Z_TE (ohm)':>12}{'Z_TM (ohm)':>12}"
    )
    print("  " + "-" * 94)

    for rec in prop_records:
        if rec.status == "Propagating":
            z_te_s = f"{rec.z_te:.2f}" if rec.z_te is not None else "N/A"
            z_tm_s = f"{rec.z_tm:.2f}" if rec.z_tm is not None else "N/A"
            print(
                f"  {rec.mode.name:<8}{rec.mode.fc_ghz:>10.4f}  {rec.status:<13}"
                f"{rec.beta:>13.4f}{_fmt_vel(rec.vp):>13}"
                f"{_fmt_vel(rec.vg):>13}{z_te_s:>12}{z_tm_s:>12}"
            )
        else:
            print(
                f"  {rec.mode.name:<8}{rec.mode.fc_ghz:>10.4f}  {rec.status:<13}"
                f"{'--':>13}{'--':>13}{'--':>13}{'--':>12}{'--':>12}"
                f"  (alpha={rec.alpha:.2f} Np/m)"
            )

    highest_vp, lowest_vg = find_extreme_velocity_modes(prop_records)
    if highest_vp:
        vp_str = ", ".join(f"{r.mode.name} ({r.vp:.4e} m/s)" for r in highest_vp)
        vg_str = ", ".join(f"{r.mode.name} ({r.vg:.4e} m/s)" for r in lowest_vg)
        print(f"\n  Highest Phase Velocity (vp) : {vp_str}")
        print(f"  Lowest Group Velocity  (vg) : {vg_str}")
    else:
        print("\n  No modes propagate at this operating frequency (all modes are Evanescent).")
    print("=" * 84)


def run_search_queries_demo(
    sorted_modes: List[WaveguideMode],
    lookup_table: Dict[str, WaveguideMode],
    mode_query: Optional[str],
    below_freq: Optional[float],
    range_bounds: Optional[Tuple[float, float]],
) -> None:
    """Display results for CLI search and filter flags."""
    if not any([mode_query, below_freq is not None, range_bounds is not None]):
        return

    print("\n[D] Search and Filtering Results")
    print("-" * 84)
    if mode_query:
        found = search_mode_by_name(lookup_table, mode_query)
        if found:
            print(
                f"  1. Mode Search '{mode_query}' -> Found {found.name}: "
                f"type={found.mode_type}, m={found.m}, n={found.n}, fc={found.fc_ghz:.6f} GHz"
            )
        else:
            print(f"  1. Mode Search '{mode_query}' -> Not found in generated range.")

    if below_freq is not None:
        matches = find_modes_below_frequency(sorted_modes, below_freq)
        names = ", ".join(f"{m.name} ({m.fc_ghz:.4f} GHz)" for m in matches)
        print(f"  2. Modes with fc < {below_freq:.4f} GHz ({len(matches)} found):")
        print(f"     {names if names else 'None'}")

    if range_bounds is not None:
        f_low, f_high = range_bounds
        matches = find_modes_in_cutoff_range(sorted_modes, f_low, f_high)
        names = ", ".join(f"{m.name} ({m.fc_ghz:.4f} GHz)" for m in matches)
        print(f"  3. Modes with {f_low:.4f} <= fc <= {f_high:.4f} GHz ({len(matches)} found):")
        print(f"     {names if names else 'None'}")
    print("=" * 84)


def interactive_search_menu(
    sorted_modes: List[WaveguideMode],
    lookup_table: Dict[str, WaveguideMode],
) -> None:
    """Interactive menu for searching and filtering modes."""
    while True:
        print("\n--- Mode Search & Filter Menu ---")
        print("  1. Search for a particular mode (e.g., TE10, TM11)")
        print("  2. Find all modes with cutoff frequency below an operating frequency")
        print("  3. Find modes within a cutoff frequency range [f_low, f_high]")
        print("  4. Exit")
        choice = input("Enter option (1-4): ").strip()

        if choice == "1":
            found = search_mode_by_name(lookup_table, input("Enter mode name: "))
            if found:
                print(
                    f"  Found: {found.name} | Type={found.mode_type} | "
                    f"(m,n)=({found.m},{found.n}) | fc={found.fc_ghz:.6f} GHz"
                )
            else:
                print("  Mode not found in current index limits.")
        elif choice == "2":
            try:
                f_val = float(input("Enter frequency threshold (GHz): "))
                matches = find_modes_below_frequency(sorted_modes, f_val)
                print(f"  {len(matches)} mode(s) with fc < {f_val:.4f} GHz:")
                for m in matches:
                    print(f"    - {m.name:<8} fc = {m.fc_ghz:.6f} GHz")
            except ValueError:
                print("  Invalid numeric input.")
        elif choice == "3":
            try:
                f_low = float(input("Enter lower cutoff f_low (GHz): "))
                f_high = float(input("Enter upper cutoff f_high (GHz): "))
                matches = find_modes_in_cutoff_range(sorted_modes, f_low, f_high)
                print(f"  {len(matches)} mode(s) in [{f_low:.4f}, {f_high:.4f}] GHz:")
                for m in matches:
                    print(f"    - {m.name:<8} fc = {m.fc_ghz:.6f} GHz")
            except ValueError:
                print("  Invalid numeric input.")
        elif choice == "4":
            break
        else:
            print("  Please choose a valid option (1-4).")

