# 推导记录目录（derivations/）

手写样例（3 份）：R_accel_lorentz.md / R_obs_proj.md / R_ln2_bridge.md

全部 proven 契约的自动派生结构化记录（derivations/<id>.md）：

- [S1-phase](S1-phase.md) — 自由线性相位：相位差恒定 ⟺ ω₁=ω₂
- [S2-proj](S2-proj.md) — 正交投影勾股/最小性；斜投影丢相对放大范数
- [S3-observer](S3-observer.md) — 自项不可见 ⇒ 读数恰捕获外部、丢自身项
- [S4-accel](S4-accel.md) — 匀固有加速 a、光like、瞬时共动：加速读数 = boost 读数 = ω₀exp(−aτ)
- [S5-entropy-max](S5-entropy-max.md) — 二点熵 H(p,1−p)≤ln2，均匀取最大
- [S6-thermo](S6-thermo.md) — 二能级 Gibbs 分布（β=1/kT）：细致平衡 p₁/p₀=exp(−β(E₁−E₀))；β=0 时熵=ln2
- [S7-dec](S7-dec.md) — ∂²=0 任意维（切=边界，边界再取边界=空）
- [R-obs-entropy](R-obs-entropy.md) — 自项不可见 ⇒ 读数零信息 ⇒ 自项熵 ln2 不减（二类信息论内核）
- [R-ln2-bridge](R-ln2-bridge.md) — 均匀二点共同模型：边缘读数熵=量子约化熵=ln2（读数熵层面；一般投影损失=熵见 U3/REJ）
- [U1-omega-self](U1-omega-self.md) — 我以为 ω_self=观测者自身推动/时间/自耦合项（切/维度已有定义；ω_self 自项对象待定义），外部光只给相对读数
- [U2-type2-to-type1](U2-type2-to-type1.md) — 我猜 二类(丢自身推动频率)→错认外部为自身→一类(错参考系读高维只得影子)
- [YU-cut-orthant](YU-cut-orthant.md) — 切=数学面切（轴切/超平面切）：n 轴→2ⁿ 开卦限，两两不交，非零点恰属一个；维度=轴数=切次数（有定义，无损原型）
- [YU-lossy-approx](YU-lossy-approx.md) — 精度递推/割圆是有损逼近：弦<弧，差距恒正（不等式层面；「一类错误=无穷逼近」解释层见 YU-type1-interpret）
- [YU-recover-relative](YU-recover-relative.md) — 投影丢相对，补回相对差 D 可完全重建（正切耦合恢复精确）
- [YU-causal-chain](YU-causal-chain.md) — 二类(自判丢ω_self)→错认ω_ext为自身→一类(错参考系读高维只得影子)——因果序，非统计
- [YU-spacetime-default](YU-spacetime-default.md) — 我以为 时空一体；空间=默认耦合形式，默认又是投影；投影磨损
- [EXT-hilbert](EXT-hilbert.md) — Hilbert 正交投影 ↔ 正交切/读法、投影丢相对（外部标准接元语）
- [EXT-lorentz](EXT-lorentz.md) — Lorentz/Poincaré ↔ 相对频率、Doppler、惯性参考系
- [EXT-kuramoto](EXT-kuramoto.md) — Kuramoto/同步 ↔ 同频、锁相（注意：耦合层≠自由线性相位层）
- [EXT-landauer-jaynes](EXT-landauer-jaynes.md) — Landauer/Jaynes/Gibbs ↔ 信息—能量—温度、零点能
- [EXT-unruh](EXT-unruh.md) — Unruh/Rindler ↔ 观测者自判、频率—温度（加速观测者读数依赖参考系）
- [EXT-bell-vn](EXT-bell-vn.md) — Bell/von Neumann ↔ 最小二分=1bit、投影磨损
- [EXT-gr](EXT-gr.md) — GR 连接/曲率 ↔ 广义参考系、空间=默认耦合候选
- [HEB-struct-coupling](HEB-struct-coupling.md) — 启发=结构耦合：两结构共享子结构 S（部分原理相似），相似点=耦合点，耦合映射 f:A→S/g:B→S，重组=纤维积{(a,b):f(a)=g(b)}，重组保持
- [YU-three-sides-shared](YU-three-sides-shared.md) — 三侧面（QM/DEC/相对论）共享具体子结构：Z2 符号 + 投影非单射 + 平移不变群作用（结构耦合交集模型，非全同构）
- [YU-emergence](YU-emergence.md) — 我以为 连续=离散涌现（4 由 3 生）；具体线性实例已证，一般涌现 G8 开放
- [REL-circle-method-closure](REL-circle-method-closure.md) — 割圆术精度递推=二类错误叠加→一类错误无限接近但不等价；自身一次推动≥1次耦合；耦合频率递推→维度可递推→相对时间回狭义自身/外部时间
- [INT-projection-loss-unified](INT-projection-loss-unified.md) — 大模型整合：投影损失统一链（S2投影+S3观测者+S5熵+割圆+纠缠熵 子模型参考→共享读数熵结构耦合→分层结论→整合即证伪）
- [INT-time-freq-dimension](INT-time-freq-dimension.md) — 大模型整合：时间/频率/维度统一链（S1相位+S4加速+时间耦合频率+维度递推+相对时间回狭义 子模型参考→共享相对时间结构→分层结论规范不变量→整合即证伪）
- [INT-observation-theory](INT-observation-theory.md) — 大模型整合：观察论统一链（S3观测者+Φ自判+错认算子+投影+二类一类 子模型参考→共享投影丢自身结构→分层结论观察论统一→整合即证伪）
- [INT-gr-sr-dec](INT-gr-sr-dec.md) — 大模型整合：GR/SR/DEC 统一链（曲率+切分观测+Regge缺陷角+∂²=0 子模型参考→共享平坦零结构→分层结论GR平坦极限=SR→整合即证伪全等价待验
- [INT-number-coupling-contraction](INT-number-coupling-contraction.md) — 大模型整合：数论/耦合/收缩统一链（1+1=2+维度递推+收缩根+割圆 子模型参考→共享切/收缩循环结构→分层结论循环→整合即证伪一般Collatz待验）
- [INT-thermo-info-entropy](INT-thermo-info-entropy.md) — 大模型整合：热力学/信息/熵统一链（Landauer+Jaynes+Bell+退相干 子模型参考→共享熵泛函连接信息-能量-温度→分层结论→整合即证伪等温/平衡
- [INT-three-sides](INT-three-sides.md) — 大模型整合：三侧面统一链（QM/DEC/相对论 子模型参考→共享切=读法结构Z2/投影/群作用→分层结论共享点→整合即证伪全同构G7待验）
