# Auto-exported from items_workspaces/CH-2119.json -> implementation.python_code
# Calculator CH-2119 | slug e7-wafer_fab_equipment-08-033--ch-2119 | https://www.supercalculator.top/calc/e7-wafer_fab_equipment-08-033--ch-2119
# Standard ref: EXT7-SEMIS8
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    inp = inputs or {}
    u = units or {}

    def num(v, d):
        try:
            f = float(v)
            return f if math.isfinite(f) else d
        except (TypeError, ValueError):
            return d

    def pick(m, k, d):
        return m[k] if k in m else d

    FLOW = {'sccm': 1.0 / 22414.0 / 60.0, 'slm': 1000.0 / 22414.0 / 60.0, 'mol/min': 1.0 / 60.0, 'mol/s': 1.0}
    TIME = {'s': 1.0, 'min': 60.0, 'h': 3600.0}
    AREA = {'cm2': 1.0, 'cm²': 1.0, 'in2': 6.4516, 'in²': 6.4516, 'mm2': 0.01, 'mm²': 0.01}
    THK = {'um': 1e-4, 'µm': 1e-4, 'nm': 1e-7, 'mil': 2.54e-3, 'A': 1e-8, 'Å': 1e-8}
    EA = {'kJ/mol': 1000.0, 'kcal/mol': 4184.0, 'eV': 96485.0, 'J/mol': 1.0}
    PRE = {'1/s': 1.0, 's^-1': 1.0, '1/min': 1.0 / 60.0}

    R = 8.314462618
    M_SI = 28.0855
    M_TCS = 135.45
    RHO_SI = 2.3290
    DHF_TCS = -496.22
    DHF_HCL = -92.31

    def to_k(v, unit):
        un = str(unit or '°C')
        if un in ('K', 'k'):
            return v
        if un in ('°F', 'F', 'degF'):
            return (v - 32.0) * 5.0 / 9.0 + 273.15
        return v + 273.15

    q_flow = num(inp.get('precursor_flow', 100), 100) * pick(FLOW, u.get('precursor_flow') or 'sccm', FLOW['sccm'])
    t_sec = num(inp.get('deposition_time', 600), 600) * pick(TIME, u.get('deposition_time') or 's', 1.0)
    a_cm2 = num(inp.get('wafer_area', 706.86), 706.86) * pick(AREA, u.get('wafer_area') or 'cm²', 1.0)
    d_cm = num(inp.get('film_thickness', 4), 4) * pick(THK, u.get('film_thickness') or 'µm', 1e-4)
    t_k = to_k(num(inp.get('temperature', 1050), 1050), u.get('temperature') or '°C')
    ea_j = num(inp.get('activation_energy', 183), 183) * pick(EA, u.get('activation_energy') or 'kJ/mol', 1000.0)
    a0 = num(inp.get('pre_exponential', 1e13), 1e13) * pick(PRE, u.get('pre_exponential') or '1/s', 1.0)

    n_fed = q_flow * t_sec
    vol_cm3 = a_cm2 * d_cm
    m_si = RHO_SI * vol_cm3
    n_dep = m_si / M_SI
    eta = (n_dep / n_fed) * 100.0 if n_fed > 0 else 0.0
    growth = (d_cm * 1e4) / (t_sec / 60.0) if t_sec > 0 else 0.0
    k = a0 * math.exp(-ea_j / (R * t_k))
    d_h = 3.0 * DHF_HCL - DHF_TCS
    n_hcl = 3.0 * n_dep

    status = 'safe'
    idx = 0
    if (not (n_fed > 0)) or eta < 30.0:
        status = 'critical'
        idx = 2
    elif eta < 50.0:
        status = 'warning'
        idx = 1
    if status == 'safe' and (t_k < 1173.15 or t_k > 1473.15):
        status = 'warning'
        idx = 1

    steps = [
        {'step_no': 1, 'key': 'precursor_flow', 'formula': 'Q_mol = Q × f_unit', 'substituted': 'Q = ' + format(q_flow, '.4e') + ' mol/s', 'value': q_flow, 'unit': 'mol/s'},
        {'step_no': 2, 'key': 'deposition_time', 'formula': 't = t × f_unit', 'substituted': 't = ' + format(t_sec, '.3f') + ' s', 'value': t_sec, 'unit': 's'},
        {'step_no': 3, 'key': 'wafer_area', 'formula': 'A = A × f_unit', 'substituted': 'A = ' + format(a_cm2, '.3f') + ' cm²', 'value': a_cm2, 'unit': 'cm²'},
        {'step_no': 4, 'key': 'film_thickness', 'formula': 'd = d × f_unit', 'substituted': 'd = ' + format(d_cm, '.4e') + ' cm', 'value': d_cm, 'unit': 'cm'},
        {'step_no': 5, 'key': 'temperature', 'formula': 'T[K] = T[°C] + 273.15', 'substituted': 'T = ' + format(t_k, '.2f') + ' K', 'value': t_k, 'unit': 'K'},
        {'step_no': 6, 'key': 'si_fed_mol', 'formula': 'n_fed = Q_mol × t', 'substituted': 'n_fed = ' + format(q_flow, '.4e') + ' × ' + format(t_sec, '.1f') + ' = ' + format(n_fed, '.4e') + ' mol', 'value': n_fed, 'unit': 'mol'},
        {'step_no': 7, 'key': 'si_volume', 'formula': 'V = A × d; m = ρ × V', 'substituted': 'V = ' + format(vol_cm3, '.4e') + ' cm³; m = ' + format(m_si, '.5f') + ' g', 'value': vol_cm3, 'unit': 'cm³'},
        {'step_no': 8, 'key': 'si_deposited_mol', 'formula': 'n_dep = m / M_Si', 'substituted': 'n_dep = ' + format(m_si, '.5f') + ' / 28.0855 = ' + format(n_dep, '.4e') + ' mol', 'value': n_dep, 'unit': 'mol'},
        {'step_no': 9, 'key': 'precursor_efficiency_pct', 'formula': 'η = n_dep / n_fed × 100%', 'substituted': 'η = ' + format(n_dep, '.4e') + ' / ' + format(n_fed, '.4e') + ' × 100% = ' + format(eta, '.2f') + '%', 'value': eta, 'unit': '%'},
        {'step_no': 10, 'key': 'growth_rate_um_min', 'formula': 'GR = d / t', 'substituted': 'GR = ' + format(d_cm * 1e4, '.3f') + ' µm / ' + format(t_sec / 60.0, '.2f') + ' min = ' + format(growth, '.4f') + ' µm/min', 'value': growth, 'unit': 'µm/min'},
        {'step_no': 11, 'key': 'arrhenius_k_s', 'formula': 'k = A₀ exp(-Ea/RT)', 'substituted': 'k = ' + format(a0, '.2e') + ' × exp(-' + format(ea_j, '.0f') + '/(8.3145×' + format(t_k, '.2f') + ')) = ' + format(k, '.3e') + ' s⁻¹', 'value': k, 'unit': 's⁻¹'},
        {'step_no': 12, 'key': 'delta_h_kj_mol', 'formula': 'ΔH = Σν ΔH_f', 'substituted': 'ΔH = 3×(-92.31) - (-496.22) = ' + format(d_h, '.2f') + ' kJ/mol', 'value': d_h, 'unit': 'kJ/mol'},
        {'step_no': 13, 'key': 'hcl_byproduct_mol', 'formula': 'n_HCl = 3 n_dep', 'substituted': 'n_HCl = 3 × ' + format(n_dep, '.4e') + ' = ' + format(n_hcl, '.4e') + ' mol', 'value': n_hcl, 'unit': 'mol'}
    ]

    return {
        'outputs': {
            'precursor_efficiency_pct': eta,
            'si_deposited_mol': n_dep,
            'si_fed_mol': n_fed,
            'growth_rate_um_min': growth,
            'arrhenius_k_s': k,
            'delta_h_kj_mol': d_h,
            'hcl_byproduct_mol': n_hcl
        },
        'steps': steps,
        'status': status,
        'triggered_threshold_index': idx
    }


if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'precursor_flow': 100, 'deposition_time': 600, 'wafer_area': 706.86, 'film_thickness': 4, 'temperature': 1050, 'activation_energy': 183, 'pre_exponential': 10000000000000}, {'precursor_flow': 'sccm', 'deposition_time': 's', 'wafer_area': 'cm²', 'film_thickness': 'µm', 'temperature': '°C', 'activation_energy': 'kJ/mol', 'pre_exponential': '1/s'}), ensure_ascii=False, indent=2))
