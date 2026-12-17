# 条例候选 · 待阿余/教师判对错

## rule_T0004_serve_student  [accepted]
- 条例: 任务 T0004 的函数签名 def kappa(mu, L)：学生（Qwen+LoRA）已独立通过沙箱验证时，优先学生直接作答（serve_student），无需调用教师。
- 动作: serve_student
- 证据: ep_d095394344, ep_f7e37c881a

## rule_T0012_escalate  [accepted]
- 条例: 任务 T0012 的函数签名 def lsq_x1(A, b)：学生与本地无 LoRA 基座教师都未通过沙箱时，升级到外部教师或人工（escalate_or_human），不把错误答案记为已验证解答。
- 动作: escalate_or_human
- 证据: ep_201ff8919a

## rule_T0004_escalate  [candidate]
- 条例: 任务 T0004 的函数签名 def kappa(mu, L)：学生与本地无 LoRA 基座教师都未通过沙箱时，升级到外部教师或人工（escalate_or_human），不把错误答案记为已验证解答。
- 动作: escalate_or_human
- 证据: ep_d095394344, ep_f7e37c881a, ep_9da31a9c12, ep_a4bd30c9dd

## rule_T0004_escalate  [candidate]
- 条例: 任务 T0004 的函数签名 def kappa(mu, L)：学生与本地无 LoRA 基座教师都未通过沙箱时，升级到外部教师或人工（escalate_or_human），不把错误答案记为已验证解答。
- 动作: escalate_or_human
- 证据: ep_d095394344, ep_f7e37c881a, ep_9da31a9c12, ep_a4bd30c9dd

## rule_T0001_serve_student  [candidate]
- 条例: 任务 T0001 的函数签名 def dot(u, v)：学生（Qwen+LoRA）已独立通过沙箱验证时，优先学生直接作答（serve_student），无需调用教师。
- 动作: serve_student
- 证据: ep_787bfc71bf

## rule_T0006_serve_student  [candidate]
- 条例: 任务 T0006 的函数签名 def n_functions(m, n)：学生（Qwen+LoRA）已独立通过沙箱验证时，优先学生直接作答（serve_student），无需调用教师。
- 动作: serve_student
- 证据: ep_7ffc9a6890

## rule_T0007_serve_student  [candidate]
- 条例: 任务 T0007 的函数签名 def simplex_faces(n, k)：学生（Qwen+LoRA）已独立通过沙箱验证时，优先学生直接作答（serve_student），无需调用教师。
- 动作: serve_student
- 证据: ep_d80dd8d633

## rule_T0010_serve_student  [candidate]
- 条例: 任务 T0010 的函数签名 def gcd_int(a, b)：学生（Qwen+LoRA）已独立通过沙箱验证时，优先学生直接作答（serve_student），无需调用教师。
- 动作: serve_student
- 证据: ep_4baedc2980

## rule_T0011_serve_student  [candidate]
- 条例: 任务 T0011 的函数签名 def trace_pow(A, k)：学生（Qwen+LoRA）已独立通过沙箱验证时，优先学生直接作答（serve_student），无需调用教师。
- 动作: serve_student
- 证据: ep_6c32d2a07c

## rule_T0013_serve_student  [candidate]
- 条例: 任务 T0013 的函数签名 def nodes_components(n, edges)：学生（Qwen+LoRA）已独立通过沙箱验证时，优先学生直接作答（serve_student），无需调用教师。
- 动作: serve_student
- 证据: ep_8966729aa5

## rule_T0014_serve_student  [candidate]
- 条例: 任务 T0014 的函数签名 def solve(M, b)：学生（Qwen+LoRA）已独立通过沙箱验证时，优先学生直接作答（serve_student），无需调用教师。
- 动作: serve_student
- 证据: ep_27444fcd14

## rule_T0015_serve_student  [candidate]
- 条例: 任务 T0015 的函数签名 def as_frac(x)：学生（Qwen+LoRA）已独立通过沙箱验证时，优先学生直接作答（serve_student），无需调用教师。
- 动作: serve_student
- 证据: ep_5928e6a933

