# Sinbo 冲压 DFM Skill（中文说明）

> Agent Skill · 金属冲压（落料 / 冲裁 / 折弯）可制造性设计审查
> **由 [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) 维护** · MIT 许可证

[English](README.md)

这是一个给 AI 助手用的 [Agent Skill](https://agentskills.io)：在开冲裁模之前，把冲压件
的可制造性问题先查出来——材料厚度、最小冲孔/冲槽、孔边距、折弯半径、止裂槽、毛刺、
平面度、成形深度、公差、模具寿命、排样与何时冲压比 CNC / 钣金更划算。

技能里包含：**12 项快速筛查**、**14 条 DFM 规则**（ST-01 … ST-14）、**板材 / 模具寿命表**，
以及一个**零依赖 Python 计算器**：孔径、孔边距、折弯、止裂槽与成形深度检查。

## 覆盖内容

| 方面 | 技能里有什么 |
|---|---|
| 材料 | SPCC/CRS、镀锌、304/316 不锈钢、铝 5052/3003、黄铜、铜；板厚 0.5–6 mm |
| 孔 | 最小冲孔 ≥ 1 mm / 1×T · 最小槽宽 ≥ 1.5×T · 孔边距 ≥ 2×T |
| 折弯 | 内角 R ≥ 1×T · 止裂槽 · 翻边 ≥ 4×T + R |
| 成形 | 简单折弯深 ≤ 2×T；更深 → 压光 / 成形模 |
| 毛刺 / 平面度 | 毛刺方向、去毛刺、加强筋、压平 |
| 公差 | 落料 ±0.1 mm · 折弯 ±0.3 mm / ±0.5° |
| 模具 | 寿命 10 万–50 万次以上 · 连续模 vs 传递模 · 排样 ≥ 70% |
| 数量 | ≥ 500 件才值得开模 |

## 目录结构

```
sinbo-stamping-dfm-skill/
├── SKILL.md
├── references/
│   ├── dfm-rules.md                  # ST-01 … ST-14 规则库
│   ├── materials.md                  # 板材、板厚、模具寿命、毛刺
│   └── rfq-checklist.md              # 冲压询价清单
├── scripts/
│   └── sinbo_stamping_dfm.py
├── tests/
│   └── test_sinbo_stamping_dfm.py
├── examples/
├── .claude-plugin/plugin.json
├── LICENSE                           # MIT
└── CHANGELOG.md
```

## 快速上手

```bash
python3 scripts/sinbo_stamping_dfm.py hole    --thickness 2 --dia 1.0
# Ø1 in T2 → TOO SMALL（最小 2 mm）

python3 scripts/sinbo_stamping_dfm.py bend   --thickness 2 --radius 0.5 --flange 6
# 内角 R0.5（最小 2），翻边最小 10 mm
# WARNING: 内角 R0.5 < 最小 2 mm（1×T）——开裂风险
```

命令：`hole` · `edge` · `bend` · `relief` · `form` · `checklist` · `list`。任何命令加
`--json` 得到机器可读输出；测试：`python3 -m unittest discover -s tests`。

示例提示词：

> "帮我审一下这个冲压支架：SPCC 2.0 mm，Ø1 孔，R0.5 折弯、翻边 6 mm，成形深 6 mm，10000 件。"

AI 跑完计算器后按 ST 规则编号给出 `BLOCKER / WARNING / NOTE` 表格（示例见
`examples/sample-review.md`）。

## 关于 Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)（Sinbo Precision）
是一家位于中国东莞的制造供应商，提供金属冲压、钣金、CNC 加工、压铸与表面处理等服务。
本技能把开模前评审常用的冲压 DFM 检查打包成了 AI 可直接调用的格式。

> **注意：** 数值是常见冲压（25–110 吨压力机）的通用经验值，材料吨位与模具设计会改变
> 结论，请与冲压厂确认。本技能是设计审查辅助工具，不是正式检验报告。

## 许可与署名

原创内容 © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd.，**MIT** 许可。
遵循开放的 [Agent Skills](https://agentskills.io) 约定（`SKILL.md`）。

同系列技能：
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ﾷ
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ﾷ
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) ﾷ
[sinbo-gdt-tolerance-skill](https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill) ﾷ
[sinbo-cnc-quoting-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-quoting-skill) ﾷ
[sinbo-die-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-die-casting-dfm-skill) ﾷ
[sinbo-surface-finishing-skill](https://github.com/anohesinbocnc-create/sinbo-surface-finishing-skill) ·
[sinbo-process-selector-skill](https://github.com/anohesinbocnc-create/sinbo-process-selector-skill) ·
[sinbo-metal-3d-printing-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-metal-3d-printing-dfm-skill) ·
[sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) ·
[sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

> AI生成
