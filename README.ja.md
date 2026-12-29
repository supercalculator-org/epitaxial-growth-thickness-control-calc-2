[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | **日本語** | [Français](README.fr.md) | [Español](README.es.md)

# 温度を1120°C振っても効率は動かない——流量だけでSiHCl3前駆体効率が3.2倍変わった

[![Domain](https://img.shields.io/badge/domain-Chemistry-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CH-06-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 上記の 3 つの登録済み DOI から本リポジトリの引用・ダウンロードができます。

**同じエピタキシャル成長計算機、同じ前駆体レシピ、材料グレード4ケースで0.206091%から0.064483%へ単調に低下。**

| 項目 | 値 |
| --- | --- |
| コンテンツ種別 | `data_trend_report` (trend) |
| 分野 | Chemistry / 化学 (`CH`) |
| サブカテゴリ | Thermochemistry & Kinetics / 热化学与动力学 (`CH-06`) |
| 関連計算ツール | 2 |
| 記事 ID | `TRD-00703` |
| ライセンス | MIT © TRANSCEND DATA LLC |

## 主な結論

> 前駆体効率は0.206091%から0.064483%へ、実に3.2倍の落差。一方で温度は410°Cから1530°Cまで振っても読み値はほぼ不変。実測フィットは 効率 ≈ 5255.3 ÷ 流量。

### 本レポートで回答するよくある質問

- **温度を410°Cから1530°Cに変えても前駆体効率がほとんど変わらないのはなぜですか？**
- **0.064483%と0.206091%の差は実際に何を意味しますか？**
- **4ケースすべてがcriticalなのは入力ミスですか？**
- **410°Cと1530°Cのケースを量産レシピにそのまま使えますか？**

## 数式・パラメータ対応表

### 入力パラメータ

| 計算ツール | 入力キー | 型 | 既定値 | 単位 | 許容単位 |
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

### 出力結果

| 計算ツール | 出力キー | 単位 | 精度 | 主出力 |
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

### 主要数式（src/ の steps から抽出）

| 計算ツール | 数式 |
| --- | --- |
| `e7-wafer_fab_equipment-08-033--ch-2119` | — |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `T[K] = T[°C] + 273.15` |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `Ea[J/mol] = Ea[kJ/mol] x 1000` |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `R_ref[um/min] = R_ref x factor` |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `t[min] = t x 60` |

## 関連計算ツール一覧

以下の計算ツールは `src/` に外部依存なしの実装として収録されています。

- **[エピタキシャル成長と膜厚制御 · 前駆体 SiHCl3 効率計算機](https://www.supercalculator.top/ja/calc/e7-wafer_fab_equipment-08-033--ch-2119)** — `CH-2119` / `e7-wafer_fab_equipment-08-033--ch-2119`
  - 入力パラメータ: precursor_flow (sccm), deposition_time (s), wafer_area (cm²), film_thickness (µm), temperature (°C), activation_energy (kJ/mol), pre_exponential (1/s)
  - 出力結果: precursor_efficiency_pct (%), si_deposited_mol (mol), si_fed_mol (mol), growth_rate_um_min (µm/min), arrhenius_k_s (s⁻¹), delta_h_kj_mol (kJ/mol), hcl_byproduct_mol (mol)
  - 準拠規格: `EXT7-SEMIS8` · ソース: `src/e7-wafer_fab_equipment-08-033--ch-2119.js`, `src/e7-wafer_fab_equipment-08-033--ch-2119.py`
- **[エピタキシャル成長・膜厚制御計算機 — 成長温度 1100℃ / TTV µm](https://www.supercalculator.top/ja/calc/e7-wafer_fab_equipment-08-019--ch-2021)** — `CH-2021` / `e7-wafer_fab_equipment-08-019--ch-2021`
  - 入力パラメータ: growth_temperature (°C), activation_energy (kJ/mol), ref_growth_rate (um/min), deposition_time (min), radial_temp_uniformity (K), tool_baseline_ttv (um)
  - 出力結果: ttv_um (µm), thickness_um (µm), growth_rate_um_per_min (µm/min), thermal_ttv_um (µm), ttv_ratio_percent (%), arrhenius_factor (empty)
  - 準拠規格: `EXT7-SEMIS8` · ソース: `src/e7-wafer_fab_equipment-08-019--ch-2021.js`, `src/e7-wafer_fab_equipment-08-019--ch-2021.py`

## リポジトリ構成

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

## 完全レポート

- 完全レポート (データ比較レポート): [https://www.supercalculator.top/ja/insights/ch-06-precursor-efficiency-material-grade-4-cases](https://www.supercalculator.top/ja/insights/ch-06-precursor-efficiency-material-grade-4-cases)

## クイック実行

```bash
# sample_cases で全計算ツールを連続実行
node src/run_all.js

# 単一計算ツール（Node、CommonJS）
node -e 'const {calculate}=require("./src/e7-wafer_fab_equipment-08-033--ch-2119.js"); console.log(calculate({"precursor_flow":100,"deposition_time":600,"wafer_area":706.86,"film_thickness":4,"temperature":1050,"activation_energy":183,"pre_exponential":10000000000000}, {"precursor_flow":"sccm","deposition_time":"s","wafer_area":"cm²","film_thickness":"µm","temperature":"°C","activation_energy":"kJ/mol","pre_exponential":"1/s"}));'

# 単一計算ツール（Python）
python -c "import runpy; m=runpy.run_path('src/e7-wafer_fab_equipment-08-033--ch-2119.py'); print(m['calculate']({'precursor_flow': 100, 'deposition_time': 600, 'wafer_area': 706.86, 'film_thickness': 4, 'temperature': 1050, 'activation_energy': 183, 'pre_exponential': 10000000000000}, {'precursor_flow': 'sccm', 'deposition_time': 's', 'wafer_area': 'cm²', 'film_thickness': 'µm', 'temperature': '°C', 'activation_energy': 'kJ/mol', 'pre_exponential': '1/s'}))"
```

## 引用と DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## ライセンス

MIT © TRANSCEND DATA LLC. LICENSE を参照。
