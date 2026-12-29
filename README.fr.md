[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | **Français** | [Español](README.es.md)

# 1 120 °C d'écart de température sans effet : le débit seul fait varier l'efficacité du précurseur SiHCl3 d'un facteur 3,2

[![Domain](https://img.shields.io/badge/domain-Chemistry-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CH-06-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Citez ou téléchargez ce dépôt via les trois DOI enregistrés ci-dessus.

**Un même calculateur de croissance épitaxiale, une même recette de précurseur, quatre nuances de matériau : de 0,206091 % à 0,064483 %, de façon monotone.**

| Champ | Valeur |
| --- | --- |
| Type de contenu | `data_trend_report` (trend) |
| Domaine | Chemistry / 化学 (`CH`) |
| Sous-catégorie | Thermochemistry & Kinetics / 热化学与动力学 (`CH-06`) |
| Calculateurs associés | 2 |
| ID de l’article | `TRD-00703` |
| Licence | MIT © TRANSCEND DATA LLC |

## Points clés

> L'efficacité du précurseur chute de 0,206091 % à 0,064483 %, soit un facteur 3,2, alors que la température balaie 410 °C à 1 530 °C sans presque modifier la lecture. La relation ajustée est efficacité ≈ 5255,3 ÷ débit.

### Questions traitées dans le rapport complet

- **Pourquoi la température de 410 °C à 1 530 °C ne change-t-elle presque pas l'efficacité du précurseur ?**
- **Que signifie concrètement l'écart entre 0,064483 % et 0,206091 % ?**
- **Les quatre cas renvoient l'état critical : ai-je mal saisi les paramètres ?**
- **Puis-je utiliser directement les cas 410 °C et 1 530 °C dans une recette de production ?**

## Matrice des formules et paramètres

### Entrées

| Calculateur | Clé d’entrée | Type | Valeur par défaut | Unité | Unités autorisées |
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

### Sorties

| Calculateur | Clé de sortie | Unité | Précision | Sortie principale |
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

### Formules principales (extraites des étapes src/)

| Calculateur | Formule |
| --- | --- |
| `e7-wafer_fab_equipment-08-033--ch-2119` | — |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `T[K] = T[°C] + 273.15` |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `Ea[J/mol] = Ea[kJ/mol] x 1000` |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `R_ref[um/min] = R_ref x factor` |
| `e7-wafer_fab_equipment-08-019--ch-2021` | `t[min] = t x 60` |

## Calculateurs associés

Chaque calculateur ci-dessous est une implémentation réelle sans dépendance externe dans `src/`.

- **[Croissance épitaxiale et contrôle d'épaisseur — Calculateur d'efficacité du précurseur SiHCl3](https://www.supercalculator.top/fr/calc/e7-wafer_fab_equipment-08-033--ch-2119)** — `CH-2119` / `e7-wafer_fab_equipment-08-033--ch-2119`
  - Entrées: precursor_flow (sccm), deposition_time (s), wafer_area (cm²), film_thickness (µm), temperature (°C), activation_energy (kJ/mol), pre_exponential (1/s)
  - Sorties: precursor_efficiency_pct (%), si_deposited_mol (mol), si_fed_mol (mol), growth_rate_um_min (µm/min), arrhenius_k_s (s⁻¹), delta_h_kj_mol (kJ/mol), hcl_byproduct_mol (mol)
  - Référence normative: `EXT7-SEMIS8` · Source: `src/e7-wafer_fab_equipment-08-033--ch-2119.js`, `src/e7-wafer_fab_equipment-08-033--ch-2119.py`
- **[Calculateur de croissance épitaxiale et de contrôle d'épaisseur — Température de croissance 1100 °C, TTV en µm](https://www.supercalculator.top/fr/calc/e7-wafer_fab_equipment-08-019--ch-2021)** — `CH-2021` / `e7-wafer_fab_equipment-08-019--ch-2021`
  - Entrées: growth_temperature (°C), activation_energy (kJ/mol), ref_growth_rate (um/min), deposition_time (min), radial_temp_uniformity (K), tool_baseline_ttv (um)
  - Sorties: ttv_um (µm), thickness_um (µm), growth_rate_um_per_min (µm/min), thermal_ttv_um (µm), ttv_ratio_percent (%), arrhenius_factor (empty)
  - Référence normative: `EXT7-SEMIS8` · Source: `src/e7-wafer_fab_equipment-08-019--ch-2021.js`, `src/e7-wafer_fab_equipment-08-019--ch-2021.py`

## Structure du dépôt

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

## Rapport complet

- Rapport complet (rapport de comparaison de données): [https://www.supercalculator.top/fr/insights/ch-06-precursor-efficiency-material-grade-4-cases](https://www.supercalculator.top/fr/insights/ch-06-precursor-efficiency-material-grade-4-cases)

## Démarrage rapide

```bash
# Exécuter tous les calculateurs avec leurs sample_cases
node src/run_all.js

# Un calculateur (Node, CommonJS)
node -e 'const {calculate}=require("./src/e7-wafer_fab_equipment-08-033--ch-2119.js"); console.log(calculate({"precursor_flow":100,"deposition_time":600,"wafer_area":706.86,"film_thickness":4,"temperature":1050,"activation_energy":183,"pre_exponential":10000000000000}, {"precursor_flow":"sccm","deposition_time":"s","wafer_area":"cm²","film_thickness":"µm","temperature":"°C","activation_energy":"kJ/mol","pre_exponential":"1/s"}));'

# Un calculateur (Python)
python -c "import runpy; m=runpy.run_path('src/e7-wafer_fab_equipment-08-033--ch-2119.py'); print(m['calculate']({'precursor_flow': 100, 'deposition_time': 600, 'wafer_area': 706.86, 'film_thickness': 4, 'temperature': 1050, 'activation_energy': 183, 'pre_exponential': 10000000000000}, {'precursor_flow': 'sccm', 'deposition_time': 's', 'wafer_area': 'cm²', 'film_thickness': 'µm', 'temperature': '°C', 'activation_energy': 'kJ/mol', 'pre_exponential': '1/s'}))"
```

## Citation et DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licence

MIT © TRANSCEND DATA LLC. Voir LICENSE.
