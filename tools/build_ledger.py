# -*- coding: utf-8 -*-
"""build_ledger.py — 从 lean_audit/*.lean 抽取全部 theorem 的结构化审计台账。
只做静态解析，不替代编译。输出 audit/theorem_ledger.json + audit/AUDIT.md + audit/THEOREMS.md。
"""
import json, os, re, sys, collections, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEAN = os.path.join(ROOT, "lean_audit")
OUT = os.path.join(ROOT, "audit")
os.makedirs(OUT, exist_ok=True)

GOLD = {"NcellHomology":"接 Mathlib AlternatingFaceMapComplex.d_squared：任意维 ∂²=0",
        "LandGauss":"一般维离散散度定理（telescoping 求和）",
        "LandHeisenberg":"Lagrange 恒等式与 Cauchy–Schwarz（ℚ 上）",
        "LandNoether":"二维各向同性谐振子 {Q,H}=0（形式偏导）"}
CORE = {"MutualReference":"速度合成=tanh加法；Doppler=exp同态；四元数范数乘法同态",
        "MutualReference2":"内积空间正交投影勾股；微分算子伴随",
        "MutualReference3":"tanh(x/2)=2·sigmoid(x)−1",
        "MutualReference4":"行波=驻波叠加；锁相⟺同频",
        "MutualReference5":"−log(1/2)=log 2（二点均匀分布熵）",
        "MutualReference6":"正交投影损失最小（Hilbert 空间）",
        "MutualReference7":"Lorentz boost 保 Minkowski 范数；快度双曲恒等式",
        "MutualReference8":"正交卦限互斥且覆盖；轴切 2^n",
        "MutualReference9":"弦<弧；2^n 计数",
        "MutualReference10":"同频相位差恒定；异频相位漂移至 π",
        "MutualReference11":"几何级数；二点均匀分布熵=ln2"}
COPPER = {"LeJEPA":"幂等重言式冒充线性可识别性（已撤）",
          "GapProof":"rfl/ring 重言式（已撤）",
          "FiveState":"只有枚举与 rfl，五态是数据结构不是定理（已撤）",
          "QMTopology":"前提即结论/加法交换（已撤）",
          "Relativity":"只有勾股数算例（已撤）",
          "Scratch":"草稿（已撤）"}
SILVER_DESC = {
 "Adjoint":"离散边界/余边界的 0/1 维伴随（自造 Int 定义）",
 "AnchorFixed":"旋转保范；平移差不变",
 "AxesReference":"等分 lift 后求和：π∘L=id；有限算例",
 "Bottom":"整数一阶差分：线性/Leibniz/望远镜/平方非负（自造 delta）",
 "CellRecursion":"ℚ² 叉积反称；二维 ∂²；计数",
 "Coupling":"等分 lift 投影无损；具体算例有损；相位差平移不变",
 "CouplingLift":"(proj,rel) 为 ℚ² 到 ℚ² 的线性双射；投影非单射",
 "CouplingLiftN":"ℚ³ 的均值+二维相对差重构",
 "CouplingThermo":"热容 toy 代数（自造 p0/x）",
 "D2_Stokes":"路径和望远镜（离散线积分）",
 "D7_CurlFree":"离散 curl 的线性与 exact⇒curl-free",
 "D9_TreeCohomology":"良基森林上势函数构造：树上 1-上闭链 exact",
 "D10_StokesAdditivity":"反称权重下四边形/扇形的加性",
 "DimBias":"E_n=θ0/2^(n+1) 的纯算术性质",
 "EigenRegen":"二点方差再生与 Newton 幂和数值例",
 "FrameLink":"二维旋转保范；boost 的代数恒等式",
 "FrameProjection":"列表等分投影的幂等与和",
 "Gate":"Certified/Verdict 门控数据类型与简单性质",
 "IntervalArith":"有理区间的宽度、加法、包含性",
 "LandHJ":"一维自由粒子 Hamilton–Jacobi 的算术核验",
 "MountInvariant":"boost 保 s² 的具体代数证明；幂等",
 "Potential":"离散势函数（自造定义）",
 "Projection":"等分 lift/collapse：π∘L=id；反例 L∘π≠id",
 "ProjectionLoss":"有限有理算例的勾股与损失和零",
 "RecursionCut":"角度减半、compose 具体值、幂等",
 "RelativeRelation":"相位差平移不变；具体算例",
 "RelativityGeneral":"速度合成相关的代数恒等式",
 "RelativityTopology":"光锥 s²=0 ⟺ t=±x；不变性写成 rfl 重言式",
 "SBPart":"整数分部求和",
 "SRDoppler":"Doppler 因子的代数互易/同态恒等式",
 "Telescope":"列表望远镜求和",
 "V2_ReDerivation":"v2 本次重证：二维读数/相对差完全分解、不可恢复反例、等分求和、折半误差递推（新增，见 PAPER_v2 第1–2节）",
 "V3_IntermediateLinks":"v3 中间环节：ℚ² 均值方向正交投影的勾股分解；斜投影 Q(x,y)=(x+2y,0) 幂等但非正交且把 ‖(0,1)‖² 放大到 4；任意幂等分解 x=Px+(x−Px)。新增。",
 "V4_RelativeFrequency":"v4 相对频率内核：相对频率差平移不变；同频无相位漂移；四维波矢 Lorentz boost 保 ω²−k²；光速 Doppler=e^{−u}。新增。",
}

MECH = {"rfl","simp","simp_all","dsimp","ring","ring_nf","norm_num","omega","linarith","nlinarith","grind","field_simp","positivity","trivial","decide","exact","assumption","constructor","intro","subst"}
STRUCT = {"induction","cases","rcases","obtain","have","calc","refine","match","let","conv","specialize","revert","clear"}
ALL_TACTICS = ["rw","simp","ring_nf","ring","norm_num","omega","nlinarith","linarith","unfold","field_simp","grind","positivity","decide","exact","apply","refine","have","calc","constructor","intro","induction","cases","rcases","obtain","use","funext","subst","simpa","conv","let","show","suffices","by_contra","contradiction","left","right","split","ext","specialize","revert","clear"]

def strip_comments(s):
    s = re.sub(r"/-.*?-/", "", s, flags=re.S)
    s = re.sub(r"--[^\n]*", "", s)
    return s

def line_of(text, pos):
    return text.count("\n", 0, pos) + 1

files = sorted(f for f in os.listdir(LEAN) if f.endswith(".lean"))
rows = []
file_rows = []
for fn in files:
    stem = fn[:-5]
    text = open(os.path.join(LEAN, fn), encoding="utf-8").read()
    header = text[:text.find("import")] if "import" in text else text[:300]
    head_flat = " ".join(header.replace("/-", " ").replace("-/", " ").split())
    deprecated = ("DEPRECATED" in header) or ("deprecated" in header.lower() and "铜级" in header)
    if stem in COPPER:
        tier, note = "铜级", COPPER[stem]
        deprecated = True
    elif stem in GOLD:
        tier, note = "金级", GOLD[stem]
    elif stem in CORE:
        tier, note = "核心互指", CORE[stem]
    elif stem in SILVER_DESC:
        tier, note = "银级", SILVER_DESC[stem]
    else:
        tier, note = "银级（补录）", "MutualReference 系列补录；未在原中文索引逐条说明"
    imports = re.findall(r"^import\s+(\S+)", text, re.M)
    DECL = r"^(?=(?:theorem|lemma|def|abbrev|inductive|noncomputable|private|example|namespace|end|section|open|variable|@|#|/-|axiom|structure|class|instance)\b)"
    ms = list(re.finditer(r"^theorem\s+([^\s:({]+)", text, re.M))
    f_tactics = collections.Counter(); f_forms = collections.Counter()
    for m in ms:
        name = m.group(1)
        rest = text[m.end():]
        nxt = re.search(DECL, rest, re.M)
        block = rest[:nxt.start()] if nxt else rest
        decl, sep, proof_all = block.partition(":=")
        if not sep:
            first, _, tail = block.partition("\n")
            decl, proof_all = first, tail
        proof = strip_comments(proof_all)
        stmt = " ".join(decl.split())
        ln = line_of(text, m.start())
        tact = [t for t in ALL_TACTICS if re.search(r"(?<![\w.'])" + re.escape(t) + r"(?![\w'])", proof)]
        tact_set = set(tact)
        if not tact or tact_set <= {"rfl"}:
            form = "定义重言（rfl/无策略）"
        elif tact_set <= MECH:
            form = "机械闭合（" + "+".join(sorted(tact_set - {"by"})) + "）"
        elif tact_set & STRUCT:
            form = "结构化推导（" + "+".join(sorted(tact_set & STRUCT)) + "）"
        else:
            form = "重写/引用（" + "+".join(tact) + "）"
        body = strip_comments(decl + proof_all)
        refs = sorted(set(re.findall(r"\b(?:Real|Quaternion|Finset|List|Int|Nat|Fintype|Equiv|Submodule|inner|norm|Complex|IsPrimitiveRoot|Function|Set|MvPolynomial|pderiv|AlternatingFaceMapComplex|ModuleCat|SimplicialObject|CategoryTheory|Mathlib)\b(?:\.[A-Za-z0-9_']+)*", body)))
        row = {"id": stem + "::" + name, "file": "lean_audit/" + fn, "name": name, "line": ln,
               "statement": stmt, "proof": " ".join(proof.split())[:1200], "tactics": tact, "proof_form": form,
               "mathlib_refs": refs, "file_imports": imports, "tier": tier, "status": "deprecated" if deprecated else "active",
               "note": note}
        rows.append(row)
        f_tactics.update(tact_set); f_forms[form] += 1
    file_rows.append({"file": "lean_audit/" + fn, "stem": stem, "theorems": len(ms), "tier": tier,
                      "status": "deprecated" if deprecated else "active", "note": note,
                      "imports": imports, "proof_forms": dict(f_forms), "tactics": dict(f_tactics),
                      "declared_lemmas": len(re.findall(r"^(?:lemma|def|abbrev|inductive|noncomputable def|private lemma)\s", text, re.M)), "examples": len(re.findall(r"^example\b", text, re.M))})
summary = {
  "schema": "YUANYU-AUDIT-LEDGER/2",
  "generated_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
  "method": "静态解析 lean_audit/*.lean 的 theorem 块；tactics 为关键词匹配；不替代 Lean 编译。",
  "counts": {"lean_files": len(files), "theorems": len(rows), "examples": sum(f["examples"] for f in file_rows),
             "by_tier": dict(collections.Counter(r["tier"] for r in rows)),
             "by_status": dict(collections.Counter(r["status"] for r in rows)),
             "by_proof_form": dict(collections.Counter(r["proof_form"].split("（")[0] for r in rows))},
  "files": file_rows, "theorems": rows,
}
with open(os.path.join(OUT, "theorem_ledger.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(summary, f, ensure_ascii=False, indent=1)

L = []
L.append("# 全量 Lean 审计台账（静态解析）\n")
L.append("> 证据等级：解析器实测（对 lean_audit 全部文件跑 `tools/build_ledger.py`）；编译结果另见 `audit/COMPILE.md`。\n")
L.append("- 文件数：%d；theorem 数：%d；active：%d；deprecated：%d" % (len(files), len(rows), summary["counts"]["by_status"].get("active",0), summary["counts"]["by_status"].get("deprecated",0)))
L.append("- 分级（沿用现有口径）：" + "；".join("%s %d 条" % (k,v) for k,v in summary["counts"]["by_tier"].items()))
L.append("- 证明形态（关键词自动分类，粗筛）：" + "；".join("%s %d 条" % (k,v) for k,v in summary["counts"]["by_proof_form"].items()))
L.append("- 读法：`定义重言`=只靠 rfl 或定义即成立；`机械闭合`=只调用 simp/ring/omega/norm_num 等；`重写/引用`=rw/exact 等引用已有引理；`结构化推导`=含 induction/cases/have/calc/refine 等。自动分类是保守下界，人工复核以逐条 `proof` 字段为准。\n")
L.append("## 文件级汇总\n")
L.append("| 文件 | 级别 | 状态 | 定理数 | 证明形态 | 说明 |")
L.append("|---|---|---|---:|---|---|")
for f in file_rows:
    forms = "；".join("%s %d" % (k,v) for k,v in f["proof_forms"].items())
    L.append("| %s | %s | %s | %d | %s | %s |" % (f["file"], f["tier"], f["status"], f["theorems"], forms, f["note"]))
open(os.path.join(OUT, "AUDIT.md"), "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")

T = ["# 全部 theorem 逐条台账\n", "> 由 `tools/build_ledger.py` 自动生成；`statement` 为去掉名字后的绑定与类型文本。\n"]
for r in rows:
    T.append("## `%s`（%s · %s）" % (r["id"], r["tier"], r["status"]))
    T.append("- 位置：`%s:%d`" % (r["file"], r["line"]))
    T.append("- 形态：%s" % r["proof_form"])
    T.append("- 陈述：`%s`" % r["statement"][:500])
    T.append("- 策略：%s" % (", ".join(r["tactics"]) or "rfl/term"))
    T.append("")
open(os.path.join(OUT, "THEOREMS.md"), "w", encoding="utf-8", newline="\n").write("\n".join(T) + "\n")

print(json.dumps(summary["counts"], ensure_ascii=False))
print("theorems:", len(rows), "files:", len(files))
print("zero-theorem files:", [f["file"] for f in file_rows if f["theorems"] == 0])