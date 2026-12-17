# 真重蒸馏演练 · R-20261218-01（唯一一次真实状态变更）

> 依 PLAN §3.E 重蒸馏规程：触发 → 依赖闭包影响面 → 动作 → 留痕；验收：状态真的改了 + 重跑 validator PASS。
> 与 P5 桌面演练（reevidence_drill_20261218.md，只复核不改状态）区别：这次真的改了契约状态。

## 案例：U3-general-equation

| 项 | 内容 |
|---|---|
| 改前 | `kind=hypothesis`，`status=blocked`，`blocker=coverage_gap`；claim「我以为 投影损失=纠缠熵=面积（一般无条件等式，位置假设）」；scope.regime=candidate |
| 触发 | 审计发现：该条的 `<theorem_annotation>.statement` 与 `falsification.condition` 自己已经写着「一般等式有反例（经典信息损失=0≠ln2，BridgeLn2）」，且反例是 exit 0 的 Lean 定理——但状态还停在 blocked（应为 falsified）。属「审计发现陈述超出范围/已有反例但状态未更新」。 |
| 触发证据 | `BridgeLn2.lean:66 loss_not_reading_entropy : classical_info_loss ≠ marginal_entropy`（classical_info_loss_zero + H2_half_ln2 + ln2_pos）；编译 `bridge_20261218/compile_results.json`：BridgeLn2 exit 0（28014 ms，上轮）；本轮重跑 BridgeLn2 日志仍 exit 0 存在。 |
| 影响面 | `query.py --refs U3-general-equation` 反向闭包 = **仅自身**（1 条）；无任何契约的 parents/connects 引用它。`U3-loss-entropy-area` 的 blocker 文本里提到它（mention），不是依赖边，不随此次改判。 |
| 动作 | `kind: hypothesis → rejected`；`status: blocked → falsified`；`blocker.detail` 改写为改判记录；新增 `reclassification` 字段保留 from/to/trigger/decided_by；annotations: `scope.regime: candidate → withdrawn`，corpus_class 加 retraction_record，origins 加 retraction；**不删原 blocked 记录**（from 保留）。 |
| 留痕 | `contracts.json` 的 `reclassification`：`drill_id=R-20261218-01`，from/to，trigger=「BridgeLn2.loss_not_reading_entropy…证伪」；本文件；`version_ledger.json` 下一条版本锚。 |
| 改后 | `kind=rejected, status=falsified, blocker.kind=coverage_gap`，discharge_path=「已改判 falsified；保留为撤回记录；缩声称到读数熵定义见 R-ln2-bridge」 |
| 重跑 | `build_all.py` → PASS；`validate_contracts.py` FAILS 0；`validate_framework.py` FAILS 0；`verify_all.py` 5/5 PASS。 |

## 计数变化
- 改前：proven 34 / blocked 5 / open 7 / falsified 3；by_kind: hypothesis 13 / rejected 3。
- 改后：proven **34** / blocked **4** / open **7** / falsified **4**；by_kind: hypothesis **12** / rejected **4**。
- proven 不变（34），criteria 卡 34 不变；coupling 边 19 不变（该条本就不是耦合端点）。

## 没做的（边界）
- 没有动 `U3-loss-entropy-area`（仍 blocked）：它只在文本里 mention U3-general-equation，无依赖边，不在影响闭包。
- 没有动 `REJ-loss-entropy-general`（另一条同名主题、早已 falsified）：两条都指向同一反例，但契约 id 不同、未合并。
- 没有改任何 Lean 源。
- 只做了一条真实重蒸馏演练；其它 blocked/open 仍维持原状。

