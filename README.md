# Rectangular Waveguide Mode & Propagation Analyzer

Coursework assignment for **ECT 307 (Microwave Engineering)**, Department of Electronics and Communication Engineering, **IIIT Kota**.

## Project Structure

- `models.py` — Physical constants and `WaveguideMode` / `PropagationRecord` dataclasses.
- `modes.py` — Valid TE/TM mode generation, cutoff calculation, Merge Sort, and degeneracy grouping.
- `propagation.py` — Calculation of $\beta$, $\alpha$, $v_p$, $v_g$, $Z_{TE}$, $Z_{TM}$, and velocity extremes.
- `search.py` — Binary search filtering ($f_c < f$, range queries) and $O(1)$ mode-name lookup.
- `display.py` — Formatted terminal output and interactive search menu.
- `main.py` — Program entry point (CLI flags and interactive prompts).

## Group Members

- **Raghav Gupta** (`2024KUEC2074`) — Complete Python implementation, modular design, verification, and GitHub management.
- **Shaym Faujdaar** (`2024KUEC2078`) — Waveguide electromagnetic equations, test configuration selection, and manual verification.
- **Arun** (`2024KUEC2075`) — Algorithm design, pseudocode, complexity analysis, and flowchart.
- **Ramchandra Jat** (`2024KUEC2071`) — Output capture, observations, conclusions, and report compilation.

## Usage

Interactive mode:
```bash
python3 main.py
```

Command-line mode:
```bash
# Configuration 1: WR-90 (X-band)
python3 main.py --a 22.86 --b 10.16 --f 10.0 --m-max 3 --n-max 3 --search-mode TE10 --below-freq 15.0 --range 12.0 20.0 --no-menu

# Configuration 2: 2:1 Multi-mode waveguide
python3 main.py --a 20.0 --b 10.0 --f 18.0 --m-max 3 --n-max 3 --search-mode TM11 --below-freq 18.0 --range 14.0 23.0 --no-menu
```
