**English** | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 1,120°C of Temperature Did Nothing — Flow Alone Split SiHCl3 Precursor Efficiency by 3.2×

[![Domain](https://img.shields.io/badge/domain-Chemistry-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CH-06-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Cite or download this repository using the three registered DOIs above.

**One epitaxial growth calculator, one precursor recipe, four material-grade cases: 0.206091% down to 0.064483%, monotonically.**

| Field | Value |
| --- | --- |
| Content type | `data_trend_report` (trend) |
| Domain | Chemistry / 化学 (`CH`) |
| Sub-category | Thermochemistry & Kinetics / 热化学与动力学 (`CH-06`) |
| Calculators | 2 |
| Article ID | `TRD-00703` |
| License | MIT © TRANSCEND DATA LLC |

## Key takeaways

> Precursor efficiency drops from 0.206091% to 0.064483% — a 3.2× spread — while temperature sweeps 410°C to 1530°C with almost no effect on the readout. The fitted relation is efficiency ≈ 5255.3 ÷ precursor flow.

### Questions answered in the full report

- **Why does temperature from 410°C to 1530°C barely change precursor efficiency?**
- **What does the 0.064483% vs 0.206091% gap actually mean?**
- **All four cases report critical status — did I enter the parameters wrong?**
- **Can I use the 410°C and 1530°C cases directly in a production recipe?**

## Formula & parameter matrix

### Inputs

| Calculator | Input key | Type | Default | Unit | Allowed units |
| --- | --- | --- | ---: | --- | --- |
| `e7-wafer_fab_equipment-08-033--ch-2119` | `precursor_flow` | number | 100 | sccm | sccm, slm, mol/min, mol/s |
| `e7-wafer_fab_equipment-08-033--ch-2119` | `deposition_time` | number | 600 | s | s, min, h |
| `e7-wafer_fab_equipment-08-033--ch-2119` | `wafer_area` | number | 706.86 | cm² | cm², in², mm² |
| `e7-wafer_fab_equipment-08-033--ch-2119` | `film_thickness` | number | 4 | µm | µm, nm, mil, Å |
| `e7-wafer_fab_equipment-08-033--ch-2119` | `temperature` | number | 1050 | °C | °C, K, °F |
| `e7-wafer_fab_equipment-08-033--ch-2119` | `activation_energy` | number | 183 | kJ/mol | kJ/mol, kcal/mol, eV |
| `e7-wafer_fab_equipment-08-033--ch-2119` | `pre_exponential` | number | 10000000000000 | 1/s | 1/s, 1/min |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `growth_temperature` | number | 1100 | °C | °C, K, °F |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `activation_energy` | number | 180 | kJ/mol | kJ/mol, eV, kcal/mol |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `ref_growth_rate` | number | 1 | um/min | um/min, nm/min, um/h |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `deposition_time` | number | 15 | min | min, s, h |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `radial_temp_uniformity` | number | 0.6 | K | K, °C, °F |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `tool_baseline_ttv` | number | 0.05 | um | um, nm |

### Outputs

| Calculator | Output key | Unit | Precision | Primary |
| --- | --- | --- | ---: | :---: |
| `e7-wafer_fab_equipment-08-033--ch-2119` | `precursor_efficiency_pct` | % | 2 | ✓ |
| `e7-wafer_fab_equipment-08-033--ch-2119` | `si_deposited_mol` | mol | 6 |  |
| `e7-wafer_fab_equipment-08-033--ch-2119` | `si_fed_mol` | mol | 6 |  |
| `e7-wafer_fab_equipment-08-033--ch-2119` | `growth_rate_um_min` | µm/min | 4 |  |
| `e7-wafer_fab_equipment-08-033--ch-2119` | `arrhenius_k_s` | s⁻¹ | 4 |  |
| `e7-wafer_fab_equipment-08-033--ch-2119` | `delta_h_kj_mol` | kJ/mol | 2 |  |
| `e7-wafer_fab_equipment-08-033--ch-2119` | `hcl_byproduct_mol` | mol | 6 |  |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `ttv_um` | µm | 4 | ✓ |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `thickness_um` | µm | 3 |  |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `growth_rate_um_per_min` | µm/min | 4 |  |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `thermal_ttv_um` | µm | 4 |  |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `ttv_ratio_percent` | % | 3 |  |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `arrhenius_factor` | empty | 6 |  |

### Core formulas (extracted from src/ steps)

| Calculator | Formula |
| --- | --- |
| `e7-wafer_fab_equipment-08-033--ch-2119` | — |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `T[K] = T[°C] + 273.15` |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `Ea[J/mol] = Ea[kJ/mol] x 1000` |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `R_ref[um/min] = R_ref x factor` |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `t[min] = t x 60` |

## Related calculators

Every calculator below is a real, dependency-free implementation in `src/`.

- **[Epitaxial Growth & Thickness Control — SiHCl3 Precursor Efficiency Calculator](https://www.supercalculator.top/calc/e7-wafer_fab_equipment-08-033--ch-2119)** — `CH-2119` / `e7-wafer_fab_equipment-08-033--ch-2119`
  - Inputs: precursor_flow (sccm), deposition_time (s), wafer_area (cm²), film_thickness (µm), temperature (°C), activation_energy (kJ/mol), pre_exponential (1/s)
  - Outputs: precursor_efficiency_pct (%), si_deposited_mol (mol), si_fed_mol (mol), growth_rate_um_min (µm/min), arrhenius_k_s (s⁻¹), delta_h_kj_mol (kJ/mol), hcl_byproduct_mol (mol)
  - Standard ref: `EXT7-SEMIS8` · Source: `src/e7-wafer_fab_equipment-08-033--ch-2119.js`, `src/e7-wafer_fab_equipment-08-033--ch-2119.py`
- **[Epitaxial Growth & Thickness Control Calculator — 1100 °C Growth Temperature, TTV in µm](https://www.supercalculator.top/calc/e7-wafer_fab_equipment-08-019--ch-2021)** — `CH-2021` / `e7-wafer_fab_equipment-08-019--ch-2021`
  - Inputs: growth_temperature (°C), activation_energy (kJ/mol), ref_growth_rate (um/min), deposition_time (min), radial_temp_uniformity (K), tool_baseline_ttv (um)
  - Outputs: ttv_um (µm), thickness_um (µm), growth_rate_um_per_min (µm/min), thermal_ttv_um (µm), ttv_ratio_percent (%), arrhenius_factor (empty)
  - Standard ref: `EXT7-SEMIS8` · Source: `src/e7-wafer_fab_equipment-08-019--ch-2021.js`, `src/e7-wafer_fab_equipment-08-019--ch-2021.py`

## Repository layout

```text
1-120-c-of-temperature-did-nothing-flow-alone-split-sihcl3-precursor-efficiency/
├── README.md · README.zh-CN.md · README.zh-TW.md
├── README.ja.md · README.fr.md · README.es.md
├── insights.md
├── SKILL.md
├── mcp-config.json
├── preview.html
├── package.json
├── LICENSE
├── src/   (one .js + .py per calculator, plus run_all.js)
├── data/  (sample_cases.json, chart_data.json)
└── assets/ (optional cover.webp)
```

## Full report

- Full report (data comparison report): [https://www.supercalculator.top/insights/ch-06-precursor-efficiency-material-grade-4-cases](https://www.supercalculator.top/insights/ch-06-precursor-efficiency-material-grade-4-cases)

## Quick run

```bash
# Run all calculators against their sample_cases
node src/run_all.js

# Single calculator (Node, CommonJS)
node -e 'const {calculate}=require("./src/e7-wafer_fab_equipment-08-033--ch-2119.js"); console.log(calculate({"precursor_flow":100,"deposition_time":600,"wafer_area":706.86,"film_thickness":4,"temperature":1050,"activation_energy":183,"pre_exponential":10000000000000}, {"precursor_flow":"sccm","deposition_time":"s","wafer_area":"cm²","film_thickness":"µm","temperature":"°C","activation_energy":"kJ/mol","pre_exponential":"1/s"}));'

# Single calculator (Python)
python -c "import runpy; m=runpy.run_path('src/e7-wafer_fab_equipment-08-033--ch-2119.py'); print(m['calculate']({'precursor_flow': 100, 'deposition_time': 600, 'wafer_area': 706.86, 'film_thickness': 4, 'temperature': 1050, 'activation_energy': 183, 'pre_exponential': 10000000000000}, {'precursor_flow': 'sccm', 'deposition_time': 's', 'wafer_area': 'cm²', 'film_thickness': 'µm', 'temperature': '°C', 'activation_energy': 'kJ/mol', 'pre_exponential': '1/s'}))"
```

## Citation & DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## License

MIT © TRANSCEND DATA LLC. See LICENSE.
