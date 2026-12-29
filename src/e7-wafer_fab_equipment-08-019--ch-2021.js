/* eslint-disable */
// Auto-exported from items_workspaces/CH-2021.json -> implementation.js_code
// Calculator CH-2021 | slug e7-wafer_fab_equipment-08-019--ch-2021 | https://www.supercalculator.top/calc/e7-wafer_fab_equipment-08-019--ch-2021
// Standard ref: EXT7-SEMIS8
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const inp = inputs || {};
  const u = units || {};
  const num = (v, d) => (typeof v === 'number' && isFinite(v)) ? v : d;
  const R_GAS = 8.314462618;
  const T_REF_K = 1373.15;
  const steps = [];
  const push = (key, formula, substituted, value, unit) => {
    steps.push({ step_no: steps.length + 1, key: key, formula: formula, substituted: substituted, value: value, unit: unit });
  };

  const tRaw = num(inp.growth_temperature, 1100);
  const tUnit = u.growth_temperature || '°C';
  let T_K;
  if (tUnit === 'K') { T_K = tRaw; }
  else if (tUnit === '°F') { T_K = (tRaw - 32) * 5 / 9 + 273.15; }
  else { T_K = tRaw + 273.15; }
  push('T_K', 'T[K] = T[°C] + 273.15', tRaw + ' ' + tUnit + ' -> ' + T_K.toFixed(2) + ' K', T_K, 'K');

  const eaRaw = num(inp.activation_energy, 180);
  const eaUnit = u.activation_energy || 'kJ/mol';
  let EA_J;
  if (eaUnit === 'eV') { EA_J = eaRaw * 96485.33212; }
  else if (eaUnit === 'kcal/mol') { EA_J = eaRaw * 4184; }
  else { EA_J = eaRaw * 1000; }
  push('EA_J', 'Ea[J/mol] = Ea[kJ/mol] x 1000', eaRaw + ' ' + eaUnit + ' -> ' + EA_J.toFixed(1) + ' J/mol', EA_J, 'J/mol');

  const rrefRaw = num(inp.ref_growth_rate, 1.0);
  const rrefUnit = u.ref_growth_rate || 'um/min';
  let R_REF;
  if (rrefUnit === 'nm/min') { R_REF = rrefRaw / 1000; }
  else if (rrefUnit === 'um/h') { R_REF = rrefRaw / 60; }
  else { R_REF = rrefRaw; }
  push('R_REF', 'R_ref[um/min] = R_ref x factor', rrefRaw + ' ' + rrefUnit + ' -> ' + R_REF.toFixed(6) + ' um/min', R_REF, 'um/min');

  const tRaw2 = num(inp.deposition_time, 15);
  const tUnit2 = u.deposition_time || 'min';
  let T_MIN;
  if (tUnit2 === 's') { T_MIN = tRaw2 / 60; }
  else if (tUnit2 === 'h') { T_MIN = tRaw2 * 60; }
  else { T_MIN = tRaw2; }
  push('T_MIN', 't[min] = t x 60', tRaw2 + ' ' + tUnit2 + ' -> ' + T_MIN.toFixed(3) + ' min', T_MIN, 'min');

  const dtRaw = num(inp.radial_temp_uniformity, 0.6);
  const dtUnit = u.radial_temp_uniformity || 'K';
  const DT_K = dtUnit === '°F' ? dtRaw * 5 / 9 : dtRaw;
  push('DT_K', 'dT[K] = dT[F] x 5/9', dtRaw + ' ' + dtUnit + ' -> ' + DT_K.toFixed(3) + ' K', DT_K, 'K');

  const toolRaw = num(inp.tool_baseline_ttv, 0.05);
  const toolUnit = u.tool_baseline_ttv || 'um';
  const TOOL = toolUnit === 'nm' ? toolRaw / 1000 : toolRaw;
  push('TTV_TOOL', 'TTV_tool[um] = TTV_tool x factor', toolRaw + ' ' + toolUnit + ' -> ' + TOOL.toFixed(4) + ' um', TOOL, 'um');

  if (!(T_K > 0) || !isFinite(T_K) || !(T_MIN > 0)) {
    return {
      outputs: { growth_rate_um_per_min: 0, thickness_um: 0, thermal_ttv_um: 0, ttv_um: 0, ttv_ratio_percent: 0, arrhenius_factor: 0 },
      steps: steps,
      status: 'critical',
      triggered_threshold_index: 2
    };
  }

  const invT = 1 / T_K;
  const invTref = 1 / T_REF_K;
  const exponent = -(EA_J / R_GAS) * (invT - invTref);
  const arr = Math.exp(exponent);
  push('arrhenius_factor', 'k = exp[-(Ea/Rg)(1/T - 1/T_ref)]', 'exp[' + exponent.toFixed(6) + '] = ' + arr.toFixed(6), arr, 'empty');

  const R = R_REF * arr;
  push('growth_rate_um_per_min', 'R = R_ref x k', R_REF.toFixed(6) + ' x ' + arr.toFixed(6) + ' = ' + R.toFixed(6), R, 'um/min');

  const thickness = R * T_MIN;
  push('thickness_um', 'h = R x t', R.toFixed(6) + ' x ' + T_MIN.toFixed(3) + ' = ' + thickness.toFixed(4), thickness, 'um');

  const dRdT = R * EA_J / (R_GAS * T_K * T_K);
  push('dR_dT', 'dR/dT = R*Ea/(Rg*T^2)', dRdT.toFixed(6), dRdT, 'um/(min*K)');

  const thermal = dRdT * DT_K * T_MIN;
  push('thermal_ttv_um', 'TTV_th = (dR/dT)*dT*t', dRdT.toFixed(6) + ' x ' + DT_K.toFixed(3) + ' x ' + T_MIN.toFixed(3) + ' = ' + thermal.toFixed(4), thermal, 'um');

  const ttv = Math.sqrt(thermal * thermal + TOOL * TOOL);
  push('ttv_um', 'TTV = sqrt(TTV_th^2 + TTV_tool^2)', 'sqrt(' + (thermal * thermal).toFixed(6) + ' + ' + (TOOL * TOOL).toFixed(6) + ') = ' + ttv.toFixed(4), ttv, 'um');

  const ratio = thickness > 0 ? (ttv / thickness) * 100 : 999;
  push('ttv_ratio_percent', 'U = TTV/h x 100%', ttv.toFixed(4) + ' / ' + thickness.toFixed(4) + ' x 100 = ' + ratio.toFixed(3), ratio, '%');

  let status = 'safe';
  let idx = 0;
  if (T_K < 873.15 || T_K > 1673.15) { status = 'critical'; idx = 2; }
  else if (ratio > 2.0 || ttv > 3.0) { status = 'critical'; idx = 2; }
  else if (ratio > 1.0 || ttv > 1.5) { status = 'warning'; idx = 1; }

  return {
    outputs: {
      growth_rate_um_per_min: R,
      thickness_um: thickness,
      thermal_ttv_um: thermal,
      ttv_um: ttv,
      ttv_ratio_percent: ratio,
      arrhenius_factor: arr
    },
    steps: steps,
    status: status,
    triggered_threshold_index: idx
  };
}

module.exports = { calculate };
