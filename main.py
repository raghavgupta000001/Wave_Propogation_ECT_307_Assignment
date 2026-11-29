"""
Main entry point for the ECT 307 Rectangular Waveguide Mode & Propagation Analyzer.

Group Members (IIIT Kota, ECE Sem-V):
  - Raghav Gupta (2024KUEC2074)
  - Shaym Faujdaar (2024KUEC2078)
  - Arun (2024KUEC2075)
  - Ramchandra Jat (2024KUEC2071)
"""

from __future__ import annotations

import argparse

from display import (
    display_analysis_report,
    interactive_search_menu,
    run_search_queries_demo,
)
from modes import generate_valid_modes, merge_sort_modes
from propagation import compute_propagation_characteristics
from search import build_mode_lookup_table


def _prompt_positive_float(label: str) -> float:
    while True:
        try:
            val = float(input(label).strip())
            if val > 0:
                return val
            print("Value must be greater than 0.")
        except ValueError:
            print("Invalid input. Enter a numeric value.")


def _prompt_non_negative_int(label: str) -> int:
    while True:
        try:
            val = int(input(label).strip())
            if val >= 0:
                return val
            print("Index must be >= 0.")
        except ValueError:
            print("Invalid input. Enter an integer.")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Rectangular Waveguide Mode & Propagation Analyzer (ECT 307)"
    )
    parser.add_argument("--a", type=float, help="Broad dimension a (mm)")
    parser.add_argument("--b", type=float, help="Narrow dimension b (mm)")
    parser.add_argument("--f", type=float, help="Operating frequency f (GHz)")
    parser.add_argument("--m-max", type=int, help="Max mode index m_max")
    parser.add_argument("--n-max", type=int, help="Max mode index n_max")
    parser.add_argument("--search-mode", type=str, help="Query mode name (e.g., TE10)")
    parser.add_argument("--below-freq", type=float, help="Cutoff below frequency (GHz)")
    parser.add_argument(
        "--range", type=float, nargs=2, metavar=("F_LOW", "F_HIGH"),
        help="Cutoff range [F_LOW, F_HIGH] in GHz",
    )
    parser.add_argument("--no-menu", action="store_true", help="Skip interactive menu")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    cli_mode = all(v is not None for v in (args.a, args.b, args.f, args.m_max, args.n_max))

    if cli_mode:
        a_mm, b_mm, freq_ghz = args.a, args.b, args.f
        m_max, n_max = args.m_max, args.n_max
        if a_mm <= 0 or b_mm <= 0 or freq_ghz <= 0 or m_max < 0 or n_max < 0:
            raise SystemExit("Error: Dimensions/frequency must be > 0 and indices >= 0.")
    else:
        print("Enter Rectangular Waveguide Parameters:")
        a_mm = _prompt_positive_float("  Broad dimension a (mm)     : ")
        b_mm = _prompt_positive_float("  Narrow dimension b (mm)    : ")
        freq_ghz = _prompt_positive_float("  Operating frequency f (GHz): ")
        m_max = _prompt_non_negative_int("  Maximum mode index m_max   : ")
        n_max = _prompt_non_negative_int("  Maximum mode index n_max   : ")

    if m_max == 0 and n_max == 0:
        raise SystemExit("Error: At least one of m_max or n_max must be >= 1.")

    raw_modes = generate_valid_modes(a_mm, b_mm, m_max, n_max)
    sorted_modes = merge_sort_modes(raw_modes)
    prop_records = compute_propagation_characteristics(sorted_modes, freq_ghz)
    lookup_table = build_mode_lookup_table(sorted_modes)

    display_analysis_report(
        a_mm, b_mm, freq_ghz, m_max, n_max, raw_modes, sorted_modes, prop_records
    )

    range_bounds = tuple(args.range) if args.range is not None else None
    run_search_queries_demo(
        sorted_modes, lookup_table, args.search_mode, args.below_freq, range_bounds
    )

    if not cli_mode and not args.no_menu:
        interactive_search_menu(sorted_modes, lookup_table)


if __name__ == "__main__":
    main()

