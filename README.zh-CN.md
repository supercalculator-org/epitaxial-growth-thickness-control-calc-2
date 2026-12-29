[English](README.md) | **简体中文** | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 温度跨 1120°C 毫无反应，流量一动效率就崩：SiHCl3 前驱体效率 4 组实测差出 3.2 倍

[![Domain](https://img.shields.io/badge/domain-Chemistry-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CH-06-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可通过上方三个已注册 DOI 引用或下载本仓库。

**同一台外延生长计算器、同一套前驱体参数，4 组「材料牌号」工况跑出 0.206091% → 0.064483% 的单调下滑。**

| 项目 | 值 |
| --- | --- |
| 内容类型 | `data_trend_report` (trend) |
| 所属领域 | Chemistry / 化学 (`CH`) |
| 二级子类 | Thermochemistry & Kinetics / 热化学与动力学 (`CH-06`) |
| 关联算子 | 2 |
| 文章 ID | `TRD-00703` |
| 许可证 | MIT © TRANSCEND DATA LLC |

## 核心结论

> 前驱体效率从 0.206091% 跌到 0.064483%，落差 3.2 倍；而温度从 410°C 拉到 1530°C，效率读数几乎不动——实测拟合显示效率 ≈ 5255.3 ÷ 前驱体流量，温度不是这个指标的变量。

### 完整报告中的高频问题

- **为什么温度从 410°C 变到 1530°C，前驱体效率几乎不变？**
- **0.064483% 和 0.206091% 的差距到底意味着什么？**
- **四组结果状态都是 critical，是不是参数填错了？**
- **410°C 和 1530°C 这两组能直接用于量产配方吗？**

## 公式与参数对照表

### 输入参数

| 算子 | 入参键 | 类型 | 默认值 | 单位 | 允许单位 |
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

### 输出结果

| 算子 | 出参键 | 单位 | 精度 | 主输出 |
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

### 核心公式（摘自 src/ 分步计算）

| 算子 | 公式 |
| --- | --- |
| `e7-wafer_fab_equipment-08-033--ch-2119` | — |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `T[K] = T[°C] + 273.15` |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `Ea[J/mol] = Ea[kJ/mol] x 1000` |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `R_ref[um/min] = R_ref x factor` |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `t[min] = t x 60` |

## 关联算子列表

下列算子均在 `src/` 中提供真实、零外部依赖的实现。

- **[外延生长与厚度控制 · 前驱体 SiHCl3 效率计算器](https://www.supercalculator.top/zh-cn/calc/e7-wafer_fab_equipment-08-033--ch-2119)** — `CH-2119` / `e7-wafer_fab_equipment-08-033--ch-2119`
  - 输入参数: precursor_flow (sccm), deposition_time (s), wafer_area (cm²), film_thickness (µm), temperature (°C), activation_energy (kJ/mol), pre_exponential (1/s)
  - 输出结果: precursor_efficiency_pct (%), si_deposited_mol (mol), si_fed_mol (mol), growth_rate_um_min (µm/min), arrhenius_k_s (s⁻¹), delta_h_kj_mol (kJ/mol), hcl_byproduct_mol (mol)
  - 标准依据: `EXT7-SEMIS8` · 源码: `src/e7-wafer_fab_equipment-08-033--ch-2119.js`, `src/e7-wafer_fab_equipment-08-033--ch-2119.py`
- **[外延生长与厚度控制计算器 · 生长温度 1100℃ · TTV µm](https://www.supercalculator.top/zh-cn/calc/e7-wafer_fab_equipment-08-019--ch-2021)** — `CH-2021` / `e7-wafer_fab_equipment-08-019--ch-2021`
  - 输入参数: growth_temperature (°C), activation_energy (kJ/mol), ref_growth_rate (um/min), deposition_time (min), radial_temp_uniformity (K), tool_baseline_ttv (um)
  - 输出结果: ttv_um (µm), thickness_um (µm), growth_rate_um_per_min (µm/min), thermal_ttv_um (µm), ttv_ratio_percent (%), arrhenius_factor (empty)
  - 标准依据: `EXT7-SEMIS8` · 源码: `src/e7-wafer_fab_equipment-08-019--ch-2021.js`, `src/e7-wafer_fab_equipment-08-019--ch-2021.py`

## 仓库结构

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

## 完整报告

- 完整报告 (数据对比报告): [https://www.supercalculator.top/zh-cn/insights/ch-06-precursor-efficiency-material-grade-4-cases](https://www.supercalculator.top/zh-cn/insights/ch-06-precursor-efficiency-material-grade-4-cases)

## 快速运行

```bash
# 用 sample_cases 串联运行全部算子
node src/run_all.js

# 单个算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/e7-wafer_fab_equipment-08-033--ch-2119.js"); console.log(calculate({"precursor_flow":100,"deposition_time":600,"wafer_area":706.86,"film_thickness":4,"temperature":1050,"activation_energy":183,"pre_exponential":10000000000000}, {"precursor_flow":"sccm","deposition_time":"s","wafer_area":"cm²","film_thickness":"µm","temperature":"°C","activation_energy":"kJ/mol","pre_exponential":"1/s"}));'

# 单个算子（Python）
python -c "import runpy; m=runpy.run_path('src/e7-wafer_fab_equipment-08-033--ch-2119.py'); print(m['calculate']({'precursor_flow': 100, 'deposition_time': 600, 'wafer_area': 706.86, 'film_thickness': 4, 'temperature': 1050, 'activation_energy': 183, 'pre_exponential': 10000000000000}, {'precursor_flow': 'sccm', 'deposition_time': 's', 'wafer_area': 'cm²', 'film_thickness': 'µm', 'temperature': '°C', 'activation_energy': 'kJ/mol', 'pre_exponential': '1/s'}))"
```

## 引用与 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 许可证

MIT © TRANSCEND DATA LLC. 详见 LICENSE。
