/* eslint-disable */
// Auto-exported from items_workspaces/CH-2119.json -> implementation.js_code
// Calculator CH-2119 | slug e7-wafer_fab_equipment-08-033--ch-2119 | https://www.supercalculator.top/calc/e7-wafer_fab_equipment-08-033--ch-2119
// Standard ref: EXT7-SEMIS8
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const inp = inputs || {};
  const u = units || {};
  const num = (v, d) => (typeof v === 'number' && isFinite(v)) ? v : d;
  const pick = (m, k, d) => (m[k] !== undefined ? m[k] : d);

  const FLOW = { sccm: 1 / 22414 / 60, slm: 1000 / 22414 / 60, 'mol/min': 1 / 60, 'mol/s': 1 };
  const TIME = { s: 1, min: 60, h: 3600 };
  const AREA = { 'cm2': 1, 'cm²': 1, 'in2': 6.4516, 'in²': 6.4516, 'mm2': 0.01, 'mm²': 0.01 };
  const THK = { 'um': 1e-4, 'µm': 1e-4, 'nm': 1e-7, 'mil': 2.54e-3, 'A': 1e-8, 'Å': 1e-8 };
  const EA = { 'kJ/mol': 1000, 'kcal/mol': 4184, 'eV': 96485, 'J/mol': 1 };
  const PRE = { '1/s': 1, 's^-1': 1, '1/min': 1 / 60 };

  const R = 8.314462618;
  const M_SI = 28.0855;
  const M_TCS = 135.45;
  const RHO_SI = 2.3290;
  const DHF_TCS = -496.22;
  const DHF_HCL = -92.31;

  const toK = (v, unit) => {
    const un = String(unit || '°C');
    if (un === 'K' || un === 'k') return v;
    if (un === '°F' || un === 'F' || un === 'degF') return (v - 32) * 5 / 9 + 273.15;
    return v + 273.15;
  };

  const qFlow = num(inp.precursor_flow, 100) * pick(FLOW, u.precursor_flow || 'sccm', FLOW.sccm);
  const tSec = num(inp.deposition_time, 600) * pick(TIME, u.deposition_time || 's', 1);
  const aCm2 = num(inp.wafer_area, 706.86) * pick(AREA, u.wafer_area || 'cm²', 1);
  const dCm = num(inp.film_thickness, 4) * pick(THK, u.film_thickness || 'µm', 1e-4);
  const tK = toK(num(inp.temperature, 1050), u.temperature || '°C');
  const eaJ = num(inp.activation_energy, 183) * pick(EA, u.activation_energy || 'kJ/mol', 1000);
  const a0 = num(inp.pre_exponential, 1e13) * pick(PRE, u.pre_exponential || '1/s', 1);

  const nFed = qFlow * tSec;
  const volCm3 = aCm2 * dCm;
  const mSi = RHO_SI * volCm3;
  const nDep = mSi / M_SI;
  const eta = nFed > 0 ? (nDep / nFed) * 100 : 0;
  const growth = tSec > 0 ? (dCm * 1e4) / (tSec / 60) : 0;
  const k = a0 * Math.exp(-eaJ / (R * tK));
  const dH = 3 * DHF_HCL - DHF_TCS;
  const nHcl = 3 * nDep;

  let status = 'safe';
  let idx = 0;
  if (!(nFed > 0) || eta < 30) { status = 'critical'; idx = 2; }
  else if (eta < 50) { status = 'warning'; idx = 1; }
  if (status === 'safe' && (tK < 1173.15 || tK > 1473.15)) { status = 'warning'; idx = 1; }

  const steps = [
    { step_no: 1, key: 'precursor_flow', formula: 'Q_mol = Q × f_unit', substituted: 'Q = ' + qFlow.toExponential(4) + ' mol/s', value: qFlow, unit: 'mol/s' },
    { step_no: 2, key: 'deposition_time', formula: 't = t × f_unit', substituted: 't = ' + tSec.toFixed(3) + ' s', value: tSec, unit: 's' },
    { step_no: 3, key: 'wafer_area', formula: 'A = A × f_unit', substituted: 'A = ' + aCm2.toFixed(3) + ' cm²', value: aCm2, unit: 'cm²' },
    { step_no: 4, key: 'film_thickness', formula: 'd = d × f_unit', substituted: 'd = ' + dCm.toExponential(4) + ' cm', value: dCm, unit: 'cm' },
    { step_no: 5, key: 'temperature', formula: 'T[K] = T[°C] + 273.15', substituted: 'T = ' + tK.toFixed(2) + ' K', value: tK, unit: 'K' },
    { step_no: 6, key: 'si_fed_mol', formula: 'n_fed = Q_mol × t', substituted: 'n_fed = ' + qFlow.toExponential(4) + ' × ' + tSec.toFixed(1) + ' = ' + nFed.toExponential(4) + ' mol', value: nFed, unit: 'mol' },
    { step_no: 7, key: 'si_volume', formula: 'V = A × d; m = ρ × V', substituted: 'V = ' + volCm3.toExponential(4) + ' cm³; m = ' + mSi.toFixed(5) + ' g', value: volCm3, unit: 'cm³' },
    { step_no: 8, key: 'si_deposited_mol', formula: 'n_dep = m / M_Si', substituted: 'n_dep = ' + mSi.toFixed(5) + ' / 28.0855 = ' + nDep.toExponential(4) + ' mol', value: nDep, unit: 'mol' },
    { step_no: 9, key: 'precursor_efficiency_pct', formula: 'η = n_dep / n_fed × 100%', substituted: 'η = ' + nDep.toExponential(4) + ' / ' + nFed.toExponential(4) + ' × 100% = ' + eta.toFixed(2) + '%', value: eta, unit: '%' },
    { step_no: 10, key: 'growth_rate_um_min', formula: 'GR = d / t', substituted: 'GR = ' + (dCm * 1e4).toFixed(3) + ' µm / ' + (tSec / 60).toFixed(2) + ' min = ' + growth.toFixed(4) + ' µm/min', value: growth, unit: 'µm/min' },
    { step_no: 11, key: 'arrhenius_k_s', formula: 'k = A₀ exp(-Ea/RT)', substituted: 'k = ' + a0.toExponential(2) + ' × exp(-' + eaJ.toFixed(0) + '/(8.3145×' + tK.toFixed(2) + ')) = ' + k.toExponential(3) + ' s⁻¹', value: k, unit: 's⁻¹' },
    { step_no: 12, key: 'delta_h_kj_mol', formula: 'ΔH = Σν ΔH_f', substituted: 'ΔH = 3×(-92.31) - (-496.22) = ' + dH.toFixed(2) + ' kJ/mol', value: dH, unit: 'kJ/mol' },
    { step_no: 13, key: 'hcl_byproduct_mol', formula: 'n_HCl = 3 n_dep', substituted: 'n_HCl = 3 × ' + nDep.toExponential(4) + ' = ' + nHcl.toExponential(4) + ' mol', value: nHcl, unit: 'mol' }
  ];

  return {
    outputs: {
      precursor_efficiency_pct: eta,
      si_deposited_mol: nDep,
      si_fed_mol: nFed,
      growth_rate_um_min: growth,
      arrhenius_k_s: k,
      delta_h_kj_mol: dH,
      hcl_byproduct_mol: nHcl
    },
    steps: steps,
    status: status,
    triggered_threshold_index: idx
  };
}

module.exports = { calculate };
