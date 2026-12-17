# 重蒸馏演练记录（P5 · 2026-12-18）

> 依据 PLAN §3.E 重蒸馏规程：触发 → 影响面（依赖闭包）→ 动作 → 留痕；验收：有触发/影响面/动作/留痕，重跑 validator PASS。
> 后续（同日）：真实状态变更演练见 reevidence_drill_R-01_20261218.md（U3-general-equation blocked→falsified）。
> 本轮是**桌面演练（dry run）**：不伪造状态翻转；结论是「复核后维持原判」。

## 案例 A：REJ-loss-entropy-general（falsified）

| 步骤 | 内容 |
|---|---|
| 触发 | 复核一般无条件等式「投影损失=纠缠熵」：反例定理 BridgeLn2.loss_not_reading_entropy 说经典全局信息损失 classical_info_loss=0 ≠ 边缘读数熵 marginal_entropy=ln2（classical_info_loss_zero + H2_half_ln2 + ln2_pos）。本轮重编译 MetaModel exit 0；BridgeLn2 的上轮日志 exit 0。 |
| 影响面 | `query.py --refs REJ-loss-entropy-general` → 反向闭包 = {REJ-loss-entropy-general} 仅自身（1 条）；契约台账里没有任何 parents/connects 引用它。 |
| 动作 | 反例仍成立 → **维持 falsified / rejected / coverage_gap**；不收窄、不降级 blocked、不改 status。 |
| 留痕 | 本文件；contracts.json 未改该条任何字段（仅 CONTRACT/3 新增语料层 4 字段：scope.regime=withdrawn，corpus_class=[retraction_record, lean_proof]）。 |

**演练结论**：回炉流程可走通（触发-影响面-动作-留痕齐全）；重跑 validate_contracts.py 仍 FAILS: 0。

## 案例 B：P1 覆盖矩阵发现悬空引用（不属 blocked/falsified 案例，登记不动作）

- 触发：P1 覆盖矩阵扫描 parents/connects 时发现 6 处指向不在 47 条台账的契约 id：S4-accel ×5、S6-thermo ×1。
- 影响面：EXT-lorentz、EXT-landauer-jaynes、EXT-unruh、EXT-gr、INT-time-freq-dimension 五条契约的依赖边悬空。
- 动作：**不收窄不补造**；在 COVERAGE 矩阵 gaps、validator WARN、README_框架层_v0 发现里显式登记。补 S4-accel / S6-thermo 两条契约会把 headline 47→49 / proven 32→34，需阿余点头。
- 留痕：COVERAGE_语料层覆盖矩阵_20261218.json 的 dangling_references 字段。

## 没做成的

- 没有做真实的状态变更演练（例如把某条 blocked 改为 open/falsified）；因为本轮没找到一条「新证据足以改判」的案例，不制造假变更。
- 没有验证 BridgeLn2 本轮重编译（只沿用上轮 exit 0 日志；本轮只重跑了 MetaModel.lean）。

