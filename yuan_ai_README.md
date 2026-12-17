# 元语 AI（基于 yuan-yu 理论的实现）

> 历史说明（v3 · 2026-12-18）：本文件是 v2 期「元语 AI」实现说明，保留原文不改。v3 当前口径以 [README](README.md) 与 [META 大模型推导卷 §0b](bridge_20261218/META_大模型推导卷_20261218.md) 为准：**理论为主**；五态/元语口径后续再定，五态是可选落地标注（能用就用、不能就换）。

> 理论基础：github.com/QiDouZu/yuan-yu（元语=切=唯一原语=读法，五态+元语）。
> 本仓库：基于这个理论的 AI 实现——透明 AI + JEPA 逆向，结构借鉴仿生（不宣称仿生）。

## 目录结构

- `core/` — 底座（耦合/投影/切，couple_lift / complete_logic / mount_checker 等）
- `transparent_ai/` — 透明 AI（矩阵+五态账本，transparent_ai / transparent_ai_core）
- `learning/` — 学习机制（黏菌学习法 / 变异筛选 / 多维二进制，slime_* / multidim_*）
- `multimodal/` — 多模态（源滤波器 / 双眼视觉 / 记忆检索，multimodal_modules / real_parse）
- `shell/` — 分层骨架（分子→意识，yuan_ai_full / yuan_ai_shell）
- `verify/` — 验证件（recursion_cut / theory_conflict_loss）

## 核心

- 透明 AI：参数=权重矩阵，每步=五态账本(σ/R_s/A/θ/φ/K1)，可查可审计。
- JEPA 逆向：观测→底座逆解析（real_parse.py）。
- 黏菌学习法：增强/修剪/阈值 = 加轴/减轴/一类二类错误（slime_*）。
- 多维二进制 = 五态的 θ 切分 + R_s 轴数（存储形式）。

## 原理（为什么仿生结构强）

仿生结构 = 切在生物层的实现。黏菌迷宫法（探索/收缩/阈值）= 切（加轴/减轴/一类二类错误）的最小实现。借「怎么做」（机制），不借「是什么」（宣称）。
