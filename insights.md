# 1,120°C of Temperature Did Nothing — Flow Alone Split SiHCl3 Precursor Efficiency by 3.2×

> [English](#english) | [简体中文](#简体中文) · [https://www.supercalculator.top/insights/ch-06-precursor-efficiency-material-grade-4-cases](https://www.supercalculator.top/insights/ch-06-precursor-efficiency-material-grade-4-cases)

## English

**One epitaxial growth calculator, one precursor recipe, four material-grade cases: 0.206091% down to 0.064483%, monotonically.**

> **Key takeaway**: Precursor efficiency drops from 0.206091% to 0.064483% — a 3.2× spread — while temperature sweeps 410°C to 1530°C with almost no effect on the readout. The fitted relation is efficiency ≈ 5255.3 ÷ precursor flow.

## The one-line finding

Same epitaxial growth calculator, same SiHCl3 precursor recipe, four material-grade cases. Precursor efficiency falls from **0.206091%** to **0.064483%** — a **3.2× spread**. The counterintuitive part: temperature sweeps from 410°C to 1530°C (a 1,120°C span) and the efficiency readout barely moves. Flow alone drives the entire spread.

## 1. The four measured cases

| Case | Temp °C | Precursor flow sccm | Efficiency % | vs. baseline |
|---|---|---|---|---|
| Low grade / light duty (baseline) | 410 | 25,500 | 0.206091 | 0.00% |
| Standard grade reference | 760 | 43,000 | 0.122217 | −40.70% |
| High grade / heavy duty | 1,180 | 64,000 | 0.082115 | −60.16% |
| Extreme medium | 1,530 | 81,500 | 0.064483 | −68.71% |

All four trip the same threshold (index 2) and report `critical`. Even the best case sits in the 0.2% range — this is not a broken parameter set, it is the intrinsic single-pass conversion regime of SiHCl3.

## 2. The counterintuitive part: temperature is not a variable here

Normalise each result by flow and the relationship is essentially exact:

- 0.206091 × 25,500 ≈ 5,255.3
- 0.122217 × 43,000 ≈ 5,255.3
- 0.082115 × 64,000 ≈ 5,255.4
- 0.064483 × 81,500 ≈ 5,255.4

So **efficiency (%) ≈ 5255.3 ÷ precursor flow (sccm)**. A 1,120°C temperature span produces zero perturbation on that curve. The reason is the metric definition: efficiency = silicon actually deposited ÷ silicon equivalent supplied. Wafer area (706.86 cm²) and film thickness (4 µm) are held fixed, so deposited silicon is constant at about 0.659 g, while supplied silicon equivalent climbs from ~319.5 g to ~1,021.2 g. Fixed numerator, tripled denominator, tripled dilution.

## 3. Extreme-condition boundary reference

Stated plainly: the "material grade" axis here is carried by two parameters — temperature and precursor flow — and the grade labels are duty-cycle mappings, not metallurgical grades. Specifically:

- **410°C (low grade / light duty)** and **1,530°C (extreme medium)** sit far outside the conventional epitaxial window (~1050–1180°C) and are **extreme-condition boundary references** only — do not extrapolate them to production recipes;
- **760°C (standard grade reference)** is a reduced-temperature reference regime;
- only **1,180°C (high grade / heavy duty)** sits near the conventional epitaxial window.

The robust conclusion is therefore the structural inverse relation between efficiency and flow, not any single absolute efficiency value.

## 4. What it means in practice

1. **Do not buy throughput with flow.** Tripling flow from 25,500 to 81,500 sccm cuts efficiency by 68.71% — the extra precursor goes straight to the exhaust.
2. **Low efficiency is not a bad process.** Sub-1% is normal for SiHCl3; the real cost lever is exhaust recovery and closed-loop recycling, not single-pass conversion.
3. **Temperature matters elsewhere.** It drives growth rate and crystalline quality — see the [growth temperature 1100℃ / TTV µm calculator](https://www.supercalculator.top/calc/e7-wafer_fab_equipment-08-019--ch-2021) — not this efficiency readout.

## 5. Reproduce it yourself

Open the [epitaxial growth & thickness control · SiHCl3 precursor · precursor efficiency % calculator](https://www.supercalculator.top/calc/e7-wafer_fab_equipment-08-033--ch-2119), enter your own flow, deposition time, wafer area and film thickness, and you get the same metric on the same basis. Pair it with the [TTV and growth temperature calculator](https://www.supercalculator.top/calc/e7-wafer_fab_equipment-08-019--ch-2021) to fold thickness uniformity into the same evaluation.

## FAQ

### Why does temperature from 410°C to 1530°C barely change precursor efficiency?

Because the metric is defined as silicon actually deposited ÷ silicon equivalent supplied. With wafer area (706.86 cm²) and film thickness (4 µm) fixed, deposited silicon is constant at about 0.659 g. Temperature affects growth rate and crystalline quality, not this ratio. All four cases satisfy efficiency (%) ≈ 5255.3 ÷ flow (sccm), so the temperature term cancels out entirely.

### What does the 0.064483% vs 0.206091% gap actually mean?

It means 3.2× of precursor waste. Raising flow from 25,500 to 81,500 sccm lifts supplied silicon equivalent from ~319.5 g to ~1,021.2 g, while deposited silicon stays at 0.659 g. The extra precursor never becomes film — it leaves through the exhaust.

### All four cases report critical status — did I enter the parameters wrong?

No. All four trip the same threshold (index 2), meaning they land in the same physical regime: SiHCl3 single-pass conversion is intrinsically sub-1%. Here critical flags 'far below the 100% ideal', not an input error.

### Can I use the 410°C and 1530°C cases directly in a production recipe?

Not recommended. Both sit far outside the conventional epitaxial window (~1050–1180°C) and serve only as extreme-condition boundary references in this report. Only the 1,180°C case is directly comparable to production; 760°C is a reduced-temperature reference regime.

---

## 简体中文

**同一台外延生长计算器、同一套前驱体参数，4 组「材料牌号」工况跑出 0.206091% → 0.064483% 的单调下滑。**

> **核心结论**：前驱体效率从 0.206091% 跌到 0.064483%，落差 3.2 倍；而温度从 410°C 拉到 1530°C，效率读数几乎不动——实测拟合显示效率 ≈ 5255.3 ÷ 前驱体流量，温度不是这个指标的变量。

## 一句话结论

同一台外延生长计算器、同一套 SiHCl3 前驱体参数，4 组「材料牌号」工况跑出的前驱体效率从 **0.206091%** 一路跌到 **0.064483%**——落差 **3.2 倍**。更反直觉的是：温度从 410°C 拉到 1530°C（跨度 1120°C），效率读数几乎纹丝不动；真正决定这 3.2 倍的，只有前驱体流量。

## 一、4 组实测数据

| 工况 | 温度 °C | 前驱体流量 sccm | 前驱体效率 % | 相对基准 |
|---|---|---|---|---|
| 低牌号/轻质工况（基准） | 410 | 25,500 | 0.206091 | 0.00% |
| 常用牌号基准 | 760 | 43,000 | 0.122217 | −40.70% |
| 高牌号/重载工况 | 1,180 | 64,000 | 0.082115 | −60.16% |
| 极端介质工况 | 1,530 | 81,500 | 0.064483 | −68.71% |

四组全部触发同一阈值（index 2），状态均为 critical——即便表现最好的一组，效率也只有 0.2% 量级。这不是某组参数「跑坏了」，而是 SiHCl3 单程转化率本身就在亚 1% 区间。

## 二、反直觉发现：温度不是这个指标的变量

把四组数据按流量归一化，得到一个几乎完美的反比关系：

- 0.206091 × 25,500 ≈ 5,255.3
- 0.122217 × 43,000 ≈ 5,255.3
- 0.082115 × 64,000 ≈ 5,255.4
- 0.064483 × 81,500 ≈ 5,255.4

即 **前驱体效率(%) ≈ 5255.3 ÷ 前驱体流量(sccm)**。温度从 410°C 到 1530°C 的 1120°C 跨度，对这条曲线没有任何扰动。原因在指标定义：效率 = 实际沉积硅量 ÷ 供给硅当量，而本组工况的晶圆面积（706.86 cm²）与膜厚（4 µm）被固定，沉积硅质量恒为约 0.659 g；供给硅当量则随流量从 319.5 g 涨到 1021.2 g。分子不动、分母翻三倍，效率自然被稀释三倍。

## 三、极端工况边界参考

必须如实标注：本组「材料牌号」维度实际由温度与前驱体流量两个参数承载，牌号标签是工况映射，而非真实冶金牌号。其中：

- **410°C（低牌号/轻质工况）** 与 **1530°C（极端介质工况）** 均远离常规外延温区（约 1050–1180°C），属于**极端工况边界参考**，不宜直接外推到量产配方；
- **760°C（常用牌号基准）** 属降温工艺参考区；
- 仅 **1180°C（高牌号/重载工况）** 落在常规外延温区附近。

换言之，本报告最稳健的结论是「效率与流量成反比」这一结构性关系，而不是某个温度点的绝对效率值。

## 四、工程含义

1. **别用堆流量换产能。** 流量从 25,500 提到 81,500 sccm（3.2 倍），效率同步跌 68.71%，多投的前驱体几乎全部进了尾气。
2. **效率低不等于工艺差。** 亚 1% 是 SiHCl3 体系的常态，真正的成本杠杆在尾气回收与闭环循环，而非单程转化率。
3. **温度的作用在别处。** 温度影响的是生长速率与结晶质量（见 [生长温度 1100℃ · TTV µm 计算器](https://www.supercalculator.top/zh-cn/calc/e7-wafer_fab_equipment-08-019--ch-2021)），不是这个效率读数。

## 五、自己复现

打开 [外延生长与厚度控制 · 前驱体 SiHCl3 · 前驱体效率 % 计算器](https://www.supercalculator.top/zh-cn/calc/e7-wafer_fab_equipment-08-033--ch-2119)，输入你自己的流量、沉积时间、晶圆面积与膜厚，即可得到同一口径的效率值；配合 [TTV 与生长温度计算器](https://www.supercalculator.top/zh-cn/calc/e7-wafer_fab_equipment-08-019--ch-2021) 可把厚度均匀性一并纳入评估。

## 常见问题

### 为什么温度从 410°C 变到 1530°C，前驱体效率几乎不变？

因为该指标定义为「实际沉积硅量 ÷ 供给硅当量」。本组工况下晶圆面积（706.86 cm²）与膜厚（4 µm）固定，沉积硅质量恒为约 0.659 g；温度只影响生长速率与结晶质量，不改变这个比值。实测四组数据满足 效率(%) ≈ 5255.3 ÷ 流量(sccm)，温度项被完全抵消。

### 0.064483% 和 0.206091% 的差距到底意味着什么？

意味着 3.2 倍的前驱体浪费。流量从 25,500 sccm 提到 81,500 sccm，供给硅当量从约 319.5 g 涨到约 1021.2 g，而沉积下来的硅仍是 0.659 g。多出来的前驱体没有变成膜，而是进入了尾气系统。

### 四组结果状态都是 critical，是不是参数填错了？

不是。四组都触发同一阈值（index 2），说明它们落在同一个物理区间：SiHCl3 单程转化率本身就在亚 1% 量级。critical 在这里是「远低于 100% 理想值」的提示，而不是输入错误告警。

### 410°C 和 1530°C 这两组能直接用于量产配方吗？

不建议。这两组远离常规外延温区（约 1050–1180°C），在本报告中仅作为极端工况边界参考。可直接对标量产的只有 1180°C 一组；760°C 属降温工艺参考区。

---

Full report / 完整报告: [https://www.supercalculator.top/insights/ch-06-precursor-efficiency-material-grade-4-cases](https://www.supercalculator.top/insights/ch-06-precursor-efficiency-material-grade-4-cases)
