# Rectangular Waveguide Mode & Propagation Analyzer

Coursework assignment for **ECT 307 (Microwave Engineering)**, Department of Electronics and Communication Engineering, **IIIT Kota**.

## 🌐 Live Demo

**[https://microwave-project.vercel.app/](https://microwave-project.vercel.app/)**

Interactive web app — enter waveguide dimensions, pick a preset (WR-90, 2:1 Guide, WR-62), and instantly see all TE/TM modes, propagation data, cutoff charts, and dispersion curves.

## 📂 GitHub Repository

**[https://github.com/raghavgupta000001/Wave_Propogation_ECT_307_Assignment](https://github.com/raghavgupta000001/Wave_Propogation_ECT_307_Assignment)**

---

## Project Structure

| File | Description |
|---|---|
| `models.py` | Physical constants and `WaveguideMode` / `PropagationRecord` dataclasses |
| `modes.py` | Valid TE/TM mode generation, cutoff calculation, Merge Sort, degeneracy grouping |
| `propagation.py` | Calculation of β, α, vp, vg, Z_TE, Z_TM, and velocity extremes |
| `search.py` | Binary search filtering (fc < f, range queries) and O(1) mode-name lookup |
| `display.py` | Formatted terminal output and interactive search menu |
| `main.py` | Program entry point (CLI flags and interactive prompts) |

---

## Group Members

| Name | Roll No. | Contribution |
|---|---|---|
| **Raghav Gupta** | `2024KUEC2074` | Complete Python implementation, modular design, verification, GitHub management |
| **Shaym Faujdaar** | `2024KUEC2078` | Waveguide electromagnetic equations, test configuration selection, manual verification |
| **Arun** | `2024KUEC2075` | Algorithm design, pseudocode, complexity analysis, flowchart |
| **Ramchandra Jat** | `2024KUEC2071` | Output capture, observations, conclusions, report compilation |

---

## Usage

**Interactive mode:**
```bash
python3 main.py
```

**Command-line mode:**
```bash
# Configuration 1: WR-90 (X-band)
python3 main.py --a 22.86 --b 10.16 --f 10.0 --m-max 3 --n-max 3 --search-mode TE10 --below-freq 15.0 --range 12.0 20.0 --no-menu

# Configuration 2: 2:1 Multi-mode waveguide
python3 main.py --a 20.0 --b 10.0 --f 18.0 --m-max 3 --n-max 3 --search-mode TM11 --below-freq 18.0 --range 14.0 23.0 --no-menu
```

---

## Key Results

| Configuration | fc (TE10) | Propagating Modes | Z_TE (Ω) |
|---|---|---|---|
| WR-90 at 10 GHz | 6.5571 GHz | 1 | 498.97 |
| 2:1 Guide at 18 GHz | 7.4948 GHz | 5 | — |

---

*Submitted to: Dr. Chetna Sharma, Assistant Professor, ECE Dept., IIIT Kota*
