---
name: 1-120-c-of-temperature-did-nothing-flow-alone-split-sihcl3-precursor-efficiency
description: 'Data comparison report: 1,120°C of Temperature Did Nothing — Flow Alone Split SiHCl3 Precursor Efficiency by 3.2×. 2 dependency-free calculators with step-by-step formulas, units, thresholds and sample cases. Run python/node scripts under src/ locally; no network access required.'
triggers:
  - '1,120°C of Temperature Did Nothing — Flow Alone Split SiHCl3 Precursor Efficiency by 3.2×'
  - 'precursor efficiency'
  - 'SiHCl3'
  - 'epitaxial growth'
  - 'thickness control'
  - 'material grade comparison'
  - 'e7-wafer_fab_equipment-08-033--ch-2119'
  - 'e7-wafer_fab_equipment-08-019--ch-2021'
---

# 1,120°C of Temperature Did Nothing — Flow Alone Split SiHCl3 Precursor Efficiency by 3.2×

[![Domain](https://img.shields.io/badge/domain-Chemistry-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CH-06-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

One epitaxial growth calculator, one precursor recipe, four material-grade cases: 0.206091% down to 0.064483%, monotonically.

Domain: **Chemistry / 化学** (`CH`), sub-category `CH-06` (Thermochemistry & Kinetics). Article `TRD-00703`, key `ch-06-precursor-efficiency-material-grade-4-cases`.

## What this skill provides

- 2 real calculators, each implemented as a pure function in `src/<slug>.js` (CommonJS `calculate(inputs, units)`) and `src/<slug>.py` (Python `calculate(inputs, units)`).
- Every call returns `{ outputs, steps, status, triggered_threshold_index }`; `steps` is a numbered, fully substituted formula chain suitable for audit trails.
- `data/sample_cases.json` holds 5 typical operating cases per calculator; `data/chart_data.json` (trend reports) holds the raw comparison series.
- Zero network calls, zero external dependencies, zero data retention.

## Tools, inputs and outputs

### `CH-2119` — Epitaxial Growth & Thickness Control — SiHCl3 Precursor Efficiency Calculator

- Slug: `e7-wafer_fab_equipment-08-033--ch-2119` · Site: https://www.supercalculator.top/calc/e7-wafer_fab_equipment-08-033--ch-2119 · Standard: `EXT7-SEMIS8`
- Source: `src/e7-wafer_fab_equipment-08-033--ch-2119.js` / `src/e7-wafer_fab_equipment-08-033--ch-2119.py`
- Inputs:
  - `precursor_flow` (number, default `100`, unit `sccm`, allowed: sccm / slm / mol/min / mol/s)
  - `deposition_time` (number, default `600`, unit `s`, allowed: s / min / h)
  - `wafer_area` (number, default `706.86`, unit `cm²`, allowed: cm² / in² / mm²)
  - `film_thickness` (number, default `4`, unit `µm`, allowed: µm / nm / mil / Å)
  - `temperature` (number, default `1050`, unit `°C`, allowed: °C / K / °F)
  - `activation_energy` (number, default `183`, unit `kJ/mol`, allowed: kJ/mol / kcal/mol / eV)
  - `pre_exponential` (number, default `10000000000000`, unit `1/s`, allowed: 1/s / 1/min)
- Outputs:
  - `precursor_efficiency_pct` (unit `%`, precision 2, PRIMARY)
  - `si_deposited_mol` (unit `mol`, precision 6)
  - `si_fed_mol` (unit `mol`, precision 6)
  - `growth_rate_um_min` (unit `µm/min`, precision 4)
  - `arrhenius_k_s` (unit `s⁻¹`, precision 4)
  - `delta_h_kj_mol` (unit `kJ/mol`, precision 2)
  - `hcl_byproduct_mol` (unit `mol`, precision 6)

### `CH-2021` — Epitaxial Growth & Thickness Control Calculator — 1100 °C Growth Temperature, TTV in µm

- Slug: `e7-wafer_fab_equipment-08-019--ch-2021` · Site: https://www.supercalculator.top/calc/e7-wafer_fab_equipment-08-019--ch-2021 · Standard: `EXT7-SEMIS8`
- Source: `src/e7-wafer_fab_equipment-08-019--ch-2021.js` / `src/e7-wafer_fab_equipment-08-019--ch-2021.py`
- Inputs:
  - `growth_temperature` (number, default `1100`, unit `°C`, allowed: °C / K / °F)
  - `activation_energy` (number, default `180`, unit `kJ/mol`, allowed: kJ/mol / eV / kcal/mol)
  - `ref_growth_rate` (number, default `1`, unit `um/min`, allowed: um/min / nm/min / um/h)
  - `deposition_time` (number, default `15`, unit `min`, allowed: min / s / h)
  - `radial_temp_uniformity` (number, default `0.6`, unit `K`, allowed: K / °C / °F)
  - `tool_baseline_ttv` (number, default `0.05`, unit `um`, allowed: um / nm)
- Outputs:
  - `ttv_um` (unit `µm`, precision 4, PRIMARY)
  - `thickness_um` (unit `µm`, precision 3)
  - `growth_rate_um_per_min` (unit `µm/min`, precision 4)
  - `thermal_ttv_um` (unit `µm`, precision 4)
  - `ttv_ratio_percent` (unit `%`, precision 3)
  - `arrhenius_factor` (unit `empty`, precision 6)
- Formulas:
  - `T[K] = T[°C] + 273.15`
  - `Ea[J/mol] = Ea[kJ/mol] x 1000`
  - `R_ref[um/min] = R_ref x factor`
  - `t[min] = t x 60`

## When to use

- Answering quantitative questions in Chemistry / Thermochemistry & Kinetics, especially unit conversions and threshold interpretation.
- Reproducing any number in the linked Insights article from first principles.
- Building an auditable calculation chain; each `steps` entry carries `formula`, `substituted`, `value` and `unit`.
- Cross-checking against the hosted calculators at https://www.supercalculator.top/calc/<slug> or exporting a PDF report with an audit chain.

## Commands (local scripts)

```bash
# Run every calculator against its sample_cases (no install needed)
node src/run_all.js

# One calculator, Node
node -e 'const {calculate}=require("./src/e7-wafer_fab_equipment-08-033--ch-2119.js"); console.log(calculate({"precursor_flow":100,"deposition_time":600,"wafer_area":706.86,"film_thickness":4,"temperature":1050,"activation_energy":183,"pre_exponential":10000000000000}, {"precursor_flow":"sccm","deposition_time":"s","wafer_area":"cm²","film_thickness":"µm","temperature":"°C","activation_energy":"kJ/mol","pre_exponential":"1/s"}));'

# One calculator, Python
python -c "import runpy; m=runpy.run_path('src/e7-wafer_fab_equipment-08-033--ch-2119.py'); print(m['calculate']({'precursor_flow': 100, 'deposition_time': 600, 'wafer_area': 706.86, 'film_thickness': 4, 'temperature': 1050, 'activation_energy': 183, 'pre_exponential': 10000000000000}, {'precursor_flow': 'sccm', 'deposition_time': 's', 'wafer_area': 'cm²', 'film_thickness': 'µm', 'temperature': '°C', 'activation_energy': 'kJ/mol', 'pre_exponential': '1/s'}))"

# Open the offline interactive preview
# double-click preview.html (single file, no CDN)
```

## Citation & DOI

This repository is registered under three primary DOIs:

- Zenodo: [10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952)
- Kaggle: [10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451)
- HuggingFace: [10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Reference

- Full report: https://www.supercalculator.top/insights/ch-06-precursor-efficiency-material-grade-4-cases
- MCP config example: `mcp-config.json` (stateless JSON-RPC, zero-retention)
- License: MIT © TRANSCEND DATA LLC
