# Auto-exported from items_workspaces/CH-2021.json -> implementation.python_code
# Calculator CH-2021 | slug e7-wafer_fab_equipment-08-019--ch-2021 | https://www.supercalculator.top/calc/e7-wafer_fab_equipment-08-019--ch-2021
# Standard ref: EXT7-SEMIS8
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    inp = inputs or {}
    u = units or {}
    R_GAS = 8.314462618
    T_REF_K = 1373.15
    steps = []

    def push(key, formula, substituted, value, unit):
        steps.append({'step_no': len(steps) + 1, 'key': key, 'formula': formula, 'substituted': substituted, 'value': value, 'unit': unit})

    def num(v, d):
        if isinstance(v, bool):
            return d
        if isinstance(v, (int, float)) and math.isfinite(float(v)):
            return float(v)
        return d

    t_raw = num(inp.get('growth_temperature'), 1100.0)
    t_unit = u.get('growth_temperature', '°C')
    if t_unit == 'K':
        T_K = t_raw
    elif t_unit == '°F':
        T_K = (t_raw - 32.0) * 5.0 / 9.0 + 273.15
    else:
        T_K = t_raw + 273.15
    push('T_K', 'T[K] = T[°C] + 273.15', '%.2f %s -> %.2f K' % (t_raw, t_unit, T_K), T_K, 'K')

    ea_raw = num(inp.get('activation_energy'), 180.0)
    ea_unit = u.get('activation_energy', 'kJ/mol')
    if ea_unit == 'eV':
        EA_J = ea_raw * 96485.33212
    elif ea_unit == 'kcal/mol':
        EA_J = ea_raw * 4184.0
    else:
        EA_J = ea_raw * 1000.0
    push('EA_J', 'Ea[J/mol] = Ea[kJ/mol] x 1000', '%.4f %s -> %.1f J/mol' % (ea_raw, ea_unit, EA_J), EA_J, 'J/mol')

    rref_raw = num(inp.get('ref_growth_rate'), 1.0)
    rref_unit = u.get('ref_growth_rate', 'um/min')
    if rref_unit == 'nm/min':
        R_REF = rref_raw / 1000.0
    elif rref_unit == 'um/h':
        R_REF = rref_raw / 60.0
    else:
        R_REF = rref_raw
    push('R_REF', 'R_ref[um/min] = R_ref x factor', '%.6f %s -> %.6f um/min' % (rref_raw, rref_unit, R_REF), R_REF, 'um/min')

    t_raw2 = num(inp.get('deposition_time'), 15.0)
    t_unit2 = u.get('deposition_time', 'min')
    if t_unit2 == 's':
        T_MIN = t_raw2 / 60.0
    elif t_unit2 == 'h':
        T_MIN = t_raw2 * 60.0
    else:
        T_MIN = t_raw2
    push('T_MIN', 't[min] = t x 60', '%.3f %s -> %.3f min' % (t_raw2, t_unit2, T_MIN), T_MIN, 'min')

    dt_raw = num(inp.get('radial_temp_uniformity'), 0.6)
    dt_unit = u.get('radial_temp_uniformity', 'K')
    DT_K = dt_raw * 5.0 / 9.0 if dt_unit == '°F' else dt_raw
    push('DT_K', 'dT[K] = dT[F] x 5/9', '%.3f %s -> %.3f K' % (dt_raw, dt_unit, DT_K), DT_K, 'K')

    tool_raw = num(inp.get('tool_baseline_ttv'), 0.05)
    tool_unit = u.get('tool_baseline_ttv', 'um')
    TOOL = tool_raw / 1000.0 if tool_unit == 'nm' else tool_raw
    push('TTV_TOOL', 'TTV_tool[um] = TTV_tool x factor', '%.4f %s -> %.4f um' % (tool_raw, tool_unit, TOOL), TOOL, 'um')

    if not (T_K > 0) or not math.isfinite(T_K) or not (T_MIN > 0):
        return {'outputs': {'growth_rate_um_per_min': 0.0, 'thickness_um': 0.0, 'thermal_ttv_um': 0.0, 'ttv_um': 0.0, 'ttv_ratio_percent': 0.0, 'arrhenius_factor': 0.0}, 'steps': steps, 'status': 'critical', 'triggered_threshold_index': 2}

    inv_t = 1.0 / T_K
    inv_tref = 1.0 / T_REF_K
    exponent = -(EA_J / R_GAS) * (inv_t - inv_tref)
    arr = math.exp(exponent)
    push('arrhenius_factor', 'k = exp[-(Ea/Rg)(1/T - 1/T_ref)]', 'exp[%.6f] = %.6f' % (exponent, arr), arr, 'empty')

    R = R_REF * arr
    push('growth_rate_um_per_min', 'R = R_ref x k', '%.6f x %.6f = %.6f' % (R_REF, arr, R), R, 'um/min')

    thickness = R * T_MIN
    push('thickness_um', 'h = R x t', '%.6f x %.3f = %.4f' % (R, T_MIN, thickness), thickness, 'um')

    d_rdt = R * EA_J / (R_GAS * T_K * T_K)
    push('dR_dT', 'dR/dT = R*Ea/(Rg*T^2)', '%.6f' % d_rdt, d_rdt, 'um/(min*K)')

    thermal = d_rdt * DT_K * T_MIN
    push('thermal_ttv_um', 'TTV_th = (dR/dT)*dT*t', '%.6f x %.3f x %.3f = %.4f' % (d_rdt, DT_K, T_MIN, thermal), thermal, 'um')

    ttv = math.sqrt(thermal * thermal + TOOL * TOOL)
    push('ttv_um', 'TTV = sqrt(TTV_th^2 + TTV_tool^2)', 'sqrt(%.6f + %.6f) = %.4f' % (thermal * thermal, TOOL * TOOL, ttv), ttv, 'um')

    ratio = (ttv / thickness) * 100.0 if thickness > 0 else 999.0
    push('ttv_ratio_percent', 'U = TTV/h x 100%', '%.4f / %.4f x 100 = %.3f' % (ttv, thickness, ratio), ratio, '%')

    status = 'safe'
    idx = 0
    if T_K < 873.15 or T_K > 1673.15:
        status = 'critical'
        idx = 2
    elif ratio > 2.0 or ttv > 3.0:
        status = 'critical'
        idx = 2
    elif ratio > 1.0 or ttv > 1.5:
        status = 'warning'
        idx = 1

    return {'outputs': {'growth_rate_um_per_min': R, 'thickness_um': thickness, 'thermal_ttv_um': thermal, 'ttv_um': ttv, 'ttv_ratio_percent': ratio, 'arrhenius_factor': arr}, 'steps': steps, 'status': status, 'triggered_threshold_index': idx}

if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'growth_temperature': 1100, 'activation_energy': 180, 'ref_growth_rate': 1, 'deposition_time': 15, 'radial_temp_uniformity': 0.6, 'tool_baseline_ttv': 0.05}, {'growth_temperature': '°C', 'activation_energy': 'kJ/mol', 'ref_growth_rate': 'um/min', 'deposition_time': 'min', 'radial_temp_uniformity': 'K', 'tool_baseline_ttv': 'um'}), ensure_ascii=False, indent=2))
