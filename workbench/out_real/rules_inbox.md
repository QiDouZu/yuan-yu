# 条例候选 · 待阿余/教师判对错

## rule_T0004_serve_student  [candidate]
- 条例: 任务 T0004 的函数签名 def kappa(mu, L)：学生（Qwen+LoRA）已独立通过沙箱验证时，优先学生直接作答（serve_student），无需调用教师。
- 动作: serve_student
- 证据: ep_d095394344, ep_f7e37c881a

## rule_T0004_serve_student  [candidate]
- 条例: 任务 T0004 的函数签名 def kappa(mu, L)：学生（Qwen+LoRA）已独立通过沙箱验证时，优先学生直接作答（serve_student），无需调用教师。
- 动作: serve_student
- 证据: ep_d095394344, ep_f7e37c881a

## rule_T0012_escalate  [candidate]
- 条例: 任务 T0012 的函数签名 def lsq_x1(A, b)：学生与本地无 LoRA 基座教师都未通过沙箱时，升级到外部教师或人工（escalate_or_human），不把错误答案记为已验证解答。
- 动作: escalate_or_human
- 证据: ep_201ff8919a

## rule_T0012_escalate  [candidate]
- 条例: 任务 T0012 的函数签名 def lsq_x1(A, b)：学生与本地无 LoRA 基座教师都未通过沙箱时，升级到外部教师或人工（escalate_or_human），不把错误答案记为已验证解答。
- 动作: escalate_or_human
- 证据: ep_201ff8919a

