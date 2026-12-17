# JEPA 可识别性复现（合成世界）— 实测记录

目录：`D:\大肥鱼工作区\元语\jepa_repro\`

- 主脚本：`jepa_identifiability.py`（自包含：造数据 → 训练 → 冻结编码器线性探针 → 基线 → 诊断，一条命令跑完）
- 主结果：`run_main.json`（退出码 0，日志 `logs/run_main.log`）
- 其它：`run_trial*.json`、`run_variant*.json`、`run_ablate_*.json` 为调参与消融的原始记录；`_pilot_gen.py` 是生成映射的原始线性可解码性预实验；`_collect.py` 汇总各 JSON。

## 1. 合成世界（实测前先跑 `_pilot_gen.py` 选型，避免事后挑数）

- 潜在变量 z ~ N(0, I_d)，d = 6。
- 固定隐藏映射 W ∈ R^{6×64}，元素 ~ N(0, 0.8²)（seed=1000）；观测 x = sin(W z) ∈ [-1,1]^64。
- x 按位置切成 T = 8 个 token，每 token P = 8 维（D = 64）。
- 世界非线性使得：raw x OLS R² 仅 0.88（MSE 0.12）；PCA-6 只有 0.618。
- 探针数据：训练集 100,000 条、held-out 测试集 20,000 条（独立采样，seed+99）。训练每步在线新采 256 条。

## 2. 模型（I-JEPA 式 + LeJEPA 的 SIGReg）

- 编码器：每 token MLP(8→64→64, GELU) + 位置嵌入 → 2 层 TransformerEncoder（d_model 64, 4 头, FFN 128, pre-norm, GELU）→ LayerNorm → 线性投影到 emb_dim=64。
- 目标编码器：同结构 EMA 副本（decay 0.996，stop-grad）。
- 预测器：共享 MLP（context 展平 T×64 + 目标位置嵌入 16 维 = 528 → 256 → 256 → 64）。
- 目标：每个样本随机选 4/8 个 token 作为预测目标；在线编码器只看 4 个可见 token，预测器在表征空间预测 EMA 目标编码器在目标位置的表征；损失为 L2 归一化嵌入的平方误差。不做像素重建。
- SIGReg（LeJEPA 的 Epps–Pulley 切片特征函数检验，对照 N(0,1)，num_slices=256, domain±5, 17 knots）：分别施加在全视图在线 token 嵌入（权重 1）和池化嵌入（权重 1）。
- 参数量：编码器 76,480；预测器 217,664；位置表 128；合计 294,272。
- 优化：AdamW lr 1e-3, wd 1e-4, batch 256, 步数 10,000, clip 5.0, seed 0。

## 3. 复现命令

```
cd D:\大肥鱼工作区
tools\train-venv\Scripts\python.exe 元语\jepa_repro\jepa_identifiability.py --out 元语\jepa_repro\run_main.json
```
（脚本默认参数即主结果配置：--w_scale 0.8 --steps 10000 --emb_dim 64 --lam_tok 1 --lam_pool 1 --mode ijepa；其它变体见 JSON 内 args。）

## 4. 主结果（run_main.json，实测）

设备：cuda，NVIDIA GeForce RTX 4060 Laptop GPU；torch 2.6.0+cu124，Python 3.12.10。
耗时：训练 181.17 s，全程（含探针/基线/诊断）186.20 s。

| 探针（冻结后闭式 OLS + 截距，held-out 20,000） | 特征维度 | MSE | R² |
|---|---|---|---|
| JEPA 编码器 mean-pool embedding | 64 | 0.6489 | 0.3502 |
| JEPA 编码器 concat 全部 token embedding | 512 | 0.1578 | 0.8423 |
| 原始观测 x 的 OLS（线性基线） | 64 | 0.1200 | 0.8800 |
| PCA-6 + OLS | 6 | 0.3818 | 0.6181 |
| PCA-12 + OLS | 12 | 0.3510 | 0.6486 |
| PCA-32 + OLS | 32 | 0.2166 | 0.7835 |
| 随机 64 维表征 OLS | 64 | 0.9999 | -0.0010 |
| 未训练的随机 MLP 特征（tanh） | 64 | 0.1860 | 0.8139 |

诊断：mean-pool 嵌入 mean std 0.9497、有效秩 34.39；concat 有效秩 46.76（SIGReg 有效，未坍缩成常数）；逐 token R² = [0.512, 0.425, 0.470, 0.520, 0.352, 0.457, 0.360, 0.511]。

## 5. 变体 / 消融（均为实测，全部 JSON 在本目录）

| 运行 | 配置要点 | 步数 | mean-pool R² | concat R² | raw x OLS R² | 训练秒 |
|---|---|---|---|---|---|---|
| run_trial2 | w_scale 1.2, emb64, SIGReg 1/1 | 8000 | 0.1393 | 0.4624 | 0.4714 | 163.4 |
| run_variantA | w 1.2, emb16, SIGReg 0.1/0.05 | 4000 | 0.0575 | 0.4338 | 0.4714 | 75.5 |
| run_variantB | w 1.2, emb32, +CLS token | 6000 | 0.1021 (CLS 0.0656) | 0.4591 | 0.4714 | 118.0 |
| run_variantC | w 0.8, emb8 (≈d), SIGReg 1/1 | 10000 | 0.2204 | 0.8095 | 0.8800 | 180.5 |
| run_variantD | LeJEPA 双视图(keep0.6)+投影器, emb16 | 6000 | 0.2758 | 0.7421 | 0.8800 | 85.1 |
| run_variantE | LeJEPA 双视图(keep0.8, lam_tok 0.1) | 6000 | 0.2685 | 0.6570 | 0.8800 | 87.5 |
| run_ablate_nosigreg | w 0.8, emb64, SIGReg 0（消融） | 4000 | 0.5291 | 0.8854 | 0.8800 | 76.3 |
| run_ablate_nosigreg_12k | 同上，更长 | 12000 | 0.6849 | 0.8908 | 0.8800 | 216.7 |

无 SIGReg 消融里 mean-pool std 从 0.95 降到 0.164、有效秩 16.89（出现坍缩迹象），concat R² 0.8908 仅比 raw x 的 0.8800 高 0.011（MSE 0.1093 vs 0.1200），且用了 512 维特征对 64 维。

## 6. 结论（实测口径）

在这套自造的合成世界与最小 I-JEPA/LeJEPA 实现里，**未复现**「JEPA 表征能线性恢复真实潜在变量且显著优于基线」的核心结论：主配置下 JEPA 最好的 concat 探针 R² 0.842 低于 raw x 线性探针 0.880，mean-pool 只有 0.350（低于 PCA-6 的 0.618）；只能确认它显著优于随机表征（0 附近）。无 SIGReg 的 12k 步消融 concat 0.8908 仅以 0.011 R² / 0.0107 MSE 之差略超 raw x，但维度 8 倍、伴随有效秩下降，不能称显著复现。

未完成 / 局限：
- 未跑论文官方 LeJEPA/I-JEPA 权重或原代码的原生配置（只有自造最小实现 + philwang SIGReg 的移植）。
- 单种子（seed 0），无多种子误差棒；微小的 ±0.01 R² 差异无法判定显著性。
- 没有系统搜索超参到收敛（每次 ≤ 3.6 分钟训练），调参预算有限；因此只能报告「本实现未复现」，不能推断论文结论错。
- 线性探针只在冻结编码器输出上做（mean-pool / concat / CLS），未做非线性探针，也未做下游预测任务。
