[English](README.md) | [简体中文](README.zh-CN.md) | **繁體中文** | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 溫度跨 1120°C 毫無反應，流量一動效率就崩：SiHCl3 前驅體效率 4 組實測差出 3.2 倍

[![Domain](https://img.shields.io/badge/domain-Chemistry-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CH-06-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可透過上方三個已註冊 DOI 引用或下載本儲存庫。

**同一臺外延生長計算器、同一套前驅體引數，4 組「材料牌號」工況跑出 0.206091% → 0.064483% 的單調下滑。**

| 項目 | 值 |
| --- | --- |
| 內容類型 | `data_trend_report` (trend) |
| 所屬領域 | Chemistry / 化学 (`CH`) |
| 二級子類 | Thermochemistry & Kinetics / 热化学与动力学 (`CH-06`) |
| 關聯算子 | 2 |
| 文章 ID | `TRD-00703` |
| 授權條款 | MIT © TRANSCEND DATA LLC |

## 核心結論

> 前驅體效率從 0.206091% 跌到 0.064483%，落差 3.2 倍；而溫度從 410°C 拉到 1530°C，效率讀數幾乎不動——實測擬合顯示效率 ≈ 5255.3 ÷ 前驅體流量，溫度不是這個指標的變數。

### 完整報告中的高頻問題

- **為什麼溫度從 410°C 變到 1530°C，前驅體效率幾乎不變？**
- **0.064483% 和 0.206091% 的差距到底意味著什麼？**
- **四組結果狀態都是 critical，是不是引數填錯了？**
- **410°C 和 1530°C 這兩組能直接用於量產配方嗎？**

## 公式與參數對照表

### 輸入參數

| 算子 | 入參鍵 | 類型 | 預設值 | 單位 | 允許單位 |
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

### 輸出結果

| 算子 | 出參鍵 | 單位 | 精度 | 主輸出 |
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

### 核心公式（摘自 src/ 分步計算）

| 算子 | 公式 |
| --- | --- |
| `e7-wafer_fab_equipment-08-033--ch-2119` | — |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `T[K] = T[°C] + 273.15` |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `Ea[J/mol] = Ea[kJ/mol] x 1000` |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `R_ref[um/min] = R_ref x factor` |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `t[min] = t x 60` |

## 關聯算子清單

下列算子均在 `src/` 中提供真實、零外部依賴的實作。

- **[外延生長與厚度控制 · 前驅體 SiHCl3 效率計算器](https://www.supercalculator.top/zh-tw/calc/e7-wafer_fab_equipment-08-033--ch-2119)** — `CH-2119` / `e7-wafer_fab_equipment-08-033--ch-2119`
  - 輸入參數: precursor_flow (sccm), deposition_time (s), wafer_area (cm²), film_thickness (µm), temperature (°C), activation_energy (kJ/mol), pre_exponential (1/s)
  - 輸出結果: precursor_efficiency_pct (%), si_deposited_mol (mol), si_fed_mol (mol), growth_rate_um_min (µm/min), arrhenius_k_s (s⁻¹), delta_h_kj_mol (kJ/mol), hcl_byproduct_mol (mol)
  - 標準依據: `EXT7-SEMIS8` · 原始碼: `src/e7-wafer_fab_equipment-08-033--ch-2119.js`, `src/e7-wafer_fab_equipment-08-033--ch-2119.py`
- **[外延生長與厚度控制計算器 · 生長溫度 1100℃ · TTV µm](https://www.supercalculator.top/zh-tw/calc/e7-wafer_fab_equipment-08-019--ch-2021)** — `CH-2021` / `e7-wafer_fab_equipment-08-019--ch-2021`
  - 輸入參數: growth_temperature (°C), activation_energy (kJ/mol), ref_growth_rate (um/min), deposition_time (min), radial_temp_uniformity (K), tool_baseline_ttv (um)
  - 輸出結果: ttv_um (µm), thickness_um (µm), growth_rate_um_per_min (µm/min), thermal_ttv_um (µm), ttv_ratio_percent (%), arrhenius_factor (empty)
  - 標準依據: `EXT7-SEMIS8` · 原始碼: `src/e7-wafer_fab_equipment-08-019--ch-2021.js`, `src/e7-wafer_fab_equipment-08-019--ch-2021.py`

## 儲存庫結構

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

## 完整報告

- 完整報告 (資料對比報告): [https://www.supercalculator.top/zh-tw/insights/ch-06-precursor-efficiency-material-grade-4-cases](https://www.supercalculator.top/zh-tw/insights/ch-06-precursor-efficiency-material-grade-4-cases)

## 快速執行

```bash
# 用 sample_cases 串聯執行全部算子
node src/run_all.js

# 單一算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/e7-wafer_fab_equipment-08-033--ch-2119.js"); console.log(calculate({"precursor_flow":100,"deposition_time":600,"wafer_area":706.86,"film_thickness":4,"temperature":1050,"activation_energy":183,"pre_exponential":10000000000000}, {"precursor_flow":"sccm","deposition_time":"s","wafer_area":"cm²","film_thickness":"µm","temperature":"°C","activation_energy":"kJ/mol","pre_exponential":"1/s"}));'

# 單一算子（Python）
python -c "import runpy; m=runpy.run_path('src/e7-wafer_fab_equipment-08-033--ch-2119.py'); print(m['calculate']({'precursor_flow': 100, 'deposition_time': 600, 'wafer_area': 706.86, 'film_thickness': 4, 'temperature': 1050, 'activation_energy': 183, 'pre_exponential': 10000000000000}, {'precursor_flow': 'sccm', 'deposition_time': 's', 'wafer_area': 'cm²', 'film_thickness': 'µm', 'temperature': '°C', 'activation_energy': 'kJ/mol', 'pre_exponential': '1/s'}))"
```

## 引用與 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 授權條款

MIT © TRANSCEND DATA LLC. 詳見 LICENSE。
