# -*- coding: utf-8 -*-
"""schema_unify — LOCUS/1：把 chromosome_v0（rich locus）与 chromosome_fs（五态字段 locus）统一成一份 locus schema。

只说三件事：
1. 一份地址：address = FIVE-STATE/1 记录里的路径。fs 的 sigma/theta/phi/proposition/falsify/evidence
   落到 sigma / theta / phi / payload.proposition / payload.falsify / R_s；v0 的 phenotype_map=t
   落到 payload.t（表达后做 FS.make(..., extra=...) 的 payload 槽）。
2. 一份 locus：{schema, locus_id, address, value, domain, promoter, promoter_scope, mutation, version}。
3. 两个投影：to_fs(v0_locus) -> fs 视图 {id, field, allele, promoter[, _domain/_promoter_scope/_mutation/_version/_promoter_form]}；
   from_fs(fs 视图) -> LOCUS/1；to_v0(LOCUS/1) -> v0 rich locus。往返无损：fs 没有槽位的 rich 字段放进下划线扩展键，
   四个 fs 核心槽照常承载 id/address/value/promoter，不是把整条记录塞进壳里。

边界：只读 import 原目录三个源件；本文件只写 unify/ 下的 readings.json / selftest_report.json（--run / --selftest）。
不接活链、不改 8765/插件/库、不改 chromosome_v0.py / chromosome_fs.py / fivestate.py。
promoter_scope：v0 的 promoter 读 env 再读已表达 phenotype（env_then_phenotype）；fs 的 promoter 只读 env（env）。
两者分得开，所以统一求值器对两边现存的 genome 结果逐位相同。
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.util
import json
import os
import sys

sys.dont_write_bytecode = True  # 只读 import 原目录时绝不写 __pycache__

HERE = os.path.dirname(os.path.abspath(__file__))
FS_DIR = os.path.dirname(HERE)
RESEARCH = os.path.dirname(FS_DIR)
V0_DIR = os.path.join(RESEARCH, "仿生细胞_20261216")
if FS_DIR not in sys.path:
    sys.path.insert(0, FS_DIR)
import fivestate as FS
import chromosome_fs as CFS


def _load_v0():
    path = os.path.join(V0_DIR, "chromosome_v0.py")
    spec = importlib.util.spec_from_file_location("chromosome_v0_readonly", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod  # dataclass 解析 __module__ 需要它在 sys.modules 里
    spec.loader.exec_module(mod)
    return mod


V0 = _load_v0()

LOCUS_SCHEMA = "locus/1"
READINGS_SCHEMA = "locus-unify/1/readings"
READINGS_FILE = os.path.join(HERE, "readings.json")
SELFTEST_FILE = os.path.join(HERE, "selftest_report.json")

UNIFIED_KEYS = ("schema", "locus_id", "address", "value", "domain",
                "promoter", "promoter_scope", "mutation", "version")
FS_CORE_KEYS = ("id", "field", "allele", "promoter")
FS_EXT_KEYS = ("_domain", "_promoter_scope", "_mutation", "_version", "_promoter_form")
RESERVED_PAYLOAD = ("proposition", "falsify", "status")
PAYLOAD_PREFIX = "payload."

# fs 方言的 field 名 <-> FIVE-STATE/1 记录地址
FS_TO_ADDRESS = {
    "sigma": "sigma", "theta": "theta", "phi": "phi",
    "proposition": "payload.proposition", "falsify": "payload.falsify",
    "evidence": "R_s", "R_s": "R_s", "A": "A",
}
ADDRESS_TO_FS = {
    "sigma": "sigma", "theta": "theta", "phi": "phi",
    "payload.proposition": "proposition", "payload.falsify": "falsify",
    "R_s": "evidence", "A": "A",
}


class SchemaUnifyError(Exception):
    """LOCUS/1 校验或映射失败（显式、可读、不静默）。"""


def _is_int(x):
    return isinstance(x, int) and not isinstance(x, bool)


# ----------------------------------------------------------------------------
# 地址
# ----------------------------------------------------------------------------
def address_of_fs_field(field):
    if field in FS_TO_ADDRESS:
        return FS_TO_ADDRESS[field]
    if field.startswith(PAYLOAD_PREFIX) and len(field) > len(PAYLOAD_PREFIX):
        return field
    raise SchemaUnifyError("unknown_fs_field: %r" % (field,))


def fs_field_of_address(address):
    if address in ADDRESS_TO_FS:
        return ADDRESS_TO_FS[address]
    if address.startswith(PAYLOAD_PREFIX) and len(address) > len(PAYLOAD_PREFIX):
        return address
    raise SchemaUnifyError("address_has_no_fs_field: %r" % (address,))


def _check_address(address, where):
    if not isinstance(address, str) or not address:
        raise SchemaUnifyError(where + ": address must be a non-empty string")
    if address.startswith(PAYLOAD_PREFIX):
        target = address[len(PAYLOAD_PREFIX):]
        if not target or not V0._TARGET_RE.match(target):
            raise SchemaUnifyError(where + ": bad payload target %r" % (target,))
        # payload.proposition / payload.falsify 是 fs 的正式地址；其余保留键（status）不可寻址。
        if target in RESERVED_PAYLOAD and target not in ("proposition", "falsify"):
            raise SchemaUnifyError(where + ": reserved_payload_target %r (FIVE-STATE payload already owns it)" % (target,))
        return
    if address not in ("sigma", "theta", "phi", "A", "R_s"):
        raise SchemaUnifyError(where + ": unknown five-state address %r" % (address,))


# ----------------------------------------------------------------------------
# LOCUS/1 校验
# ----------------------------------------------------------------------------
def validate_u(u):
    """校验统一 locus；合法返回 True，不合法抛 SchemaUnifyError。"""
    where = "locus[%s]" % (u.get("locus_id") if isinstance(u, dict) else None,)
    if not isinstance(u, dict):
        raise SchemaUnifyError(where + ": must be an object")
    missing = [k for k in UNIFIED_KEYS if k not in u]
    unknown = sorted(set(u) - set(UNIFIED_KEYS))
    if missing:
        raise SchemaUnifyError(where + ": missing keys " + repr(missing))
    if unknown:
        raise SchemaUnifyError(where + ": unknown keys " + repr(unknown))
    if u["schema"] != LOCUS_SCHEMA:
        raise SchemaUnifyError(where + ": schema must be %r" % (LOCUS_SCHEMA,))
    lid = u["locus_id"]
    if not isinstance(lid, str) or not lid:
        raise SchemaUnifyError(where + ": locus_id must be a non-empty string")
    where = "locus[%s]" % (lid,)
    _check_address(u["address"], where)
    dom = u["domain"]
    if not isinstance(dom, dict):
        raise SchemaUnifyError(where + ": domain must be an object")
    kind = dom.get("kind")
    v = u["value"]
    if kind == "enum":
        if set(dom) != {"kind", "alleles"}:
            raise SchemaUnifyError(where + ": enum domain must be exactly {kind,alleles}")
        alleles = dom["alleles"]
        if not isinstance(alleles, list) or not alleles:
            raise SchemaUnifyError(where + ": enum alleles must be a non-empty list")
        for a in alleles:
            if not (isinstance(a, str) or _is_int(a)):
                raise SchemaUnifyError(where + ": enum alleles must be str or int")
        if len(set(alleles)) != len(alleles):
            raise SchemaUnifyError(where + ": enum alleles must be unique")
        if not ((isinstance(v, str) and v in alleles) or (_is_int(v) and v in alleles)):
            raise SchemaUnifyError(where + ": value %r is not one of the enum alleles" % (v,))
    elif kind == "int_range":
        if set(dom) != {"kind", "range"}:
            raise SchemaUnifyError(where + ": int_range domain must be exactly {kind,range}")
        r = dom["range"]
        if not isinstance(r, dict) or set(r) != {"min", "max", "step"}:
            raise SchemaUnifyError(where + ": range must be exactly {min,max,step}")
        if not all(_is_int(r[k]) for k in ("min", "max", "step")):
            raise SchemaUnifyError(where + ": range min/max/step must be ints")
        if r["step"] <= 0 or r["min"] > r["max"]:
            raise SchemaUnifyError(where + ": range needs step>0 and min<=max")
        if not _is_int(v):
            raise SchemaUnifyError(where + ": int_range value must be an int")
        if not (r["min"] <= v <= r["max"]):
            raise SchemaUnifyError(where + ": value %r outside range" % (v,))
        if (v - r["min"]) % r["step"] != 0:
            raise SchemaUnifyError(where + ": value %r not aligned to step" % (v,))
    elif kind == "open":
        if set(dom) != {"kind"}:
            raise SchemaUnifyError(where + ": open domain must be exactly {kind}")
        try:
            json.dumps(v, ensure_ascii=False, sort_keys=True, allow_nan=False)
        except (TypeError, ValueError) as e:
            raise SchemaUnifyError(where + ": open value is not JSON: %s" % (e,)) from e
    else:
        raise SchemaUnifyError(where + ": domain.kind must be enum|int_range|open, got %r" % (kind,))
    try:
        V0._validate_promoter(u["promoter"], where + ".promoter")
    except V0.GenomeValidationError as e:
        raise SchemaUnifyError(where + ": " + str(e)) from e
    if u["promoter_scope"] not in ("env", "env_then_phenotype"):
        raise SchemaUnifyError(where + ": promoter_scope must be env|env_then_phenotype")
    want_mut = {"enum": "substitute", "int_range": "offset", "open": "none"}[kind]
    if u["mutation"] != want_mut:
        raise SchemaUnifyError(where + ": mutation for %s domain must be %r, got %r" % (kind, want_mut, u["mutation"]))
    if not _is_int(u["version"]) or u["version"] < 1:
        raise SchemaUnifyError(where + ": version must be an int >= 1")
    return True


# ----------------------------------------------------------------------------
# v0 rich locus -> LOCUS/1 -> v0 rich locus
# ----------------------------------------------------------------------------
def from_v0(v0_locus):
    """v0 rich locus -> LOCUS/1（校验后提升）。"""
    try:
        V0.validate_locus(v0_locus)
    except V0.GenomeValidationError as e:
        raise SchemaUnifyError("from_v0: " + str(e)) from e
    target = v0_locus["phenotype_map"]
    if target in RESERVED_PAYLOAD:
        raise SchemaUnifyError("from_v0: reserved_phenotype_target %r collides with FIVE-STATE payload.%s" % (target, target))
    if v0_locus["type"] == "enum":
        dom = {"kind": "enum", "alleles": copy.deepcopy(v0_locus["alleles"])}
    else:
        dom = {"kind": "int_range", "range": copy.deepcopy(v0_locus["range"])}
    u = {
        "schema": LOCUS_SCHEMA,
        "locus_id": v0_locus["locus_id"],
        "address": PAYLOAD_PREFIX + target,
        "value": copy.deepcopy(v0_locus["value"]),
        "domain": dom,
        "promoter": copy.deepcopy(v0_locus["promoter"]),
        "promoter_scope": "env_then_phenotype",
        "mutation": v0_locus["mutation_op"],
        "version": v0_locus["version"],
    }
    validate_u(u)
    return u


def to_v0(source):
    """LOCUS/1（或任一方言）-> v0 rich locus。open domain（fs 原生、未声明等位域）没有 v0 表示，显式拒绝。"""
    u = to_unified(source)
    kind = u["domain"]["kind"]
    if kind == "open":
        raise SchemaUnifyError("not_v0_expressible: locus %r has an open allele domain (fs-origin) with no v0 alleles/range" % (u["locus_id"],))
    if not u["address"].startswith(PAYLOAD_PREFIX):
        raise SchemaUnifyError("not_v0_expressible: address %r is not a phenotype payload target" % (u["address"],))
    rec = {"locus_id": u["locus_id"], "type": kind, "value": copy.deepcopy(u["value"])}
    if kind == "enum":
        rec["alleles"] = copy.deepcopy(u["domain"]["alleles"])
    else:
        rec["range"] = copy.deepcopy(u["domain"]["range"])
    rec["promoter"] = copy.deepcopy(u["promoter"])
    rec["phenotype_map"] = u["address"][len(PAYLOAD_PREFIX):]
    rec["mutation_op"] = u["mutation"]
    rec["version"] = u["version"]
    try:
        V0.validate_locus(rec)
    except V0.GenomeValidationError as e:
        raise SchemaUnifyError("to_v0: " + str(e)) from e
    return rec


# ----------------------------------------------------------------------------
# LOCUS/1 <-> fs 视图
# ----------------------------------------------------------------------------
def _flat_of_tree(tree):
    """canonical 谓词树 -> fs 老式扁平等值 dict；出了老式片段（ne/gt/lt/or/not…）返回 None。"""
    op = tree["op"]
    if op == "always":
        return {}
    if op == "eq":
        return {tree["key"]: copy.deepcopy(tree["value"])}
    if op == "and":
        out = {}
        for a in tree["args"]:
            sub = _flat_of_tree(a)
            if sub is None:
                return None
            for k, v in sub.items():
                if k in out and out[k] != v:
                    return None
                out[k] = v
        return out
    return None


def _tree_of_flat(flat):
    """fs 老式扁平等值 dict -> canonical 谓词树（env 纯等值）。"""
    if not isinstance(flat, dict):
        raise SchemaUnifyError("from_fs: promoter must be an object")
    items = sorted(flat.items(), key=lambda kv: kv[0])
    for k, _ in items:
        if not isinstance(k, str) or not k:
            raise SchemaUnifyError("from_fs: flat promoter keys must be non-empty strings, got %r" % (k,))
    if not items:
        return {"op": "always"}
    args = [{"op": "eq", "key": k, "value": copy.deepcopy(v)} for k, v in items]
    if len(args) == 1:
        return args[0]
    return {"op": "and", "args": args}


def to_fs(source):
    """v0 rich locus 或 LOCUS/1 -> fs 视图。

    核心四槽 id/field/allele/promoter 承载普通过 fs 语义；fs 没有槽位的 rich 字段进下划线扩展键：
    _domain（非 open 才有）、_promoter_scope（非 env 才有）、_mutation（非 none 才有）、
    _version（非 1 才有）、_promoter_form="tree"（谓词超出老式扁平等值片段时才有，promoter 此时是谓词树）。
    """
    u = to_unified(source)
    view = {"id": u["locus_id"], "field": fs_field_of_address(u["address"]),
            "allele": copy.deepcopy(u["value"])}
    flat = _flat_of_tree(u["promoter"])
    if flat is not None:
        view["promoter"] = flat
    else:
        view["promoter"] = copy.deepcopy(u["promoter"])
        view["_promoter_form"] = "tree"
    if u["domain"]["kind"] != "open":
        view["_domain"] = copy.deepcopy(u["domain"])
    if u["promoter_scope"] != "env":
        view["_promoter_scope"] = u["promoter_scope"]
    if u["mutation"] != "none":
        view["_mutation"] = u["mutation"]
    if u["version"] != 1:
        view["_version"] = u["version"]
    return view


def from_fs(fs_locus):
    """fs 视图（老式四键 locus 或 to_fs 的输出）-> LOCUS/1。"""
    if not isinstance(fs_locus, dict):
        raise SchemaUnifyError("from_fs: locus must be an object")
    keys = set(fs_locus)
    missing = [k for k in FS_CORE_KEYS if k not in keys]
    unknown = sorted(keys - set(FS_CORE_KEYS) - set(FS_EXT_KEYS))
    if missing:
        raise SchemaUnifyError("from_fs: missing core keys " + repr(missing))
    if unknown:
        raise SchemaUnifyError("from_fs: unknown keys " + repr(unknown))
    lid = fs_locus["id"]
    if not isinstance(lid, str) or not lid:
        raise SchemaUnifyError("from_fs: id must be a non-empty string")
    field = fs_locus["field"]
    if not isinstance(field, str) or not field:
        raise SchemaUnifyError("from_fs: field must be a non-empty string")
    address = address_of_fs_field(field)
    prom = fs_locus["promoter"]
    form = fs_locus.get("_promoter_form", "flat")
    if form == "tree":
        tree = copy.deepcopy(prom)
    elif form == "flat":
        tree = _tree_of_flat(prom)
    else:
        raise SchemaUnifyError("from_fs: _promoter_form must be flat|tree, got %r" % (form,))
    u = {
        "schema": LOCUS_SCHEMA,
        "locus_id": lid,
        "address": address,
        "value": copy.deepcopy(fs_locus["allele"]),
        "domain": copy.deepcopy(fs_locus.get("_domain", {"kind": "open"})),
        "promoter": tree,
        "promoter_scope": fs_locus.get("_promoter_scope", "env"),
        "mutation": fs_locus.get("_mutation", "none"),
        "version": fs_locus.get("_version", 1),
    }
    validate_u(u)
    return u


def to_unified(locus):
    """任一方言 -> LOCUS/1（自动识别）。"""
    if not isinstance(locus, dict):
        raise SchemaUnifyError("locus must be an object")
    if "schema" in locus:
        if locus["schema"] != LOCUS_SCHEMA:
            raise SchemaUnifyError("unknown_locus_schema: %r" % (locus["schema"],))
        validate_u(locus)
        return copy.deepcopy(locus)
    if "locus_id" in locus:
        return from_v0(locus)
    if "id" in locus and "field" in locus:
        return from_fs(locus)
    raise SchemaUnifyError("unrecognised_locus_dialect: need locus_id (v0), id+field (fs) or schema=locus/1")


def unify_genome(genome, dialect):
    """整条 genome -> [LOCUS/1]。dialect: "v0" | "fs"（不自动猜，避免把 fs genome 误当 v0）。"""
    if dialect == "v0":
        try:
            V0.validate_genome(genome)
        except V0.GenomeValidationError as e:
            raise SchemaUnifyError("unify_genome(v0): " + str(e)) from e
        out = [from_v0(l) for l in genome]
    elif dialect == "fs":
        out = [from_fs(l) for l in genome]
    else:
        raise SchemaUnifyError("unify_genome: dialect must be v0|fs")
    ids = [u["locus_id"] for u in out]
    if len(set(ids)) != len(ids):
        raise SchemaUnifyError("unify_genome: duplicate locus_id in genome")
    return out


# ----------------------------------------------------------------------------
# 一个求值器，两个适配器
# ----------------------------------------------------------------------------
def express(genome_u, env):
    """顺序表达 LOCUS/1 genome -> ({address: value}, trace)。

    promoter_scope=env：谓词只读 env（fs 语义）；
    promoter_scope=env_then_phenotype：先 env 后已表达 phenotype 目标（v0 语义，复用 v0.eval_promoter）。
    命中写 phenotype[address]；后位点覆盖前位点；缺键/不命中 -> 沉默。
    """
    if not isinstance(env, dict):
        raise TypeError("env must be a dict")
    phenotype = {}
    targets = {}
    expressed = []
    silenced = []
    for idx, u in enumerate(genome_u):
        validate_u(u)
        scope = u["promoter_scope"]
        visible = targets if scope == "env_then_phenotype" else {}
        ok, reason = V0.eval_promoter(u["promoter"], env, visible)
        if ok:
            val = copy.deepcopy(u["value"])
            phenotype[u["address"]] = val
            if scope == "env_then_phenotype" and u["address"].startswith(PAYLOAD_PREFIX):
                targets[u["address"][len(PAYLOAD_PREFIX):]] = val
            expressed.append({"index": idx, "locus_id": u["locus_id"], "address": u["address"],
                              "value": copy.deepcopy(val), "reason": reason})
        else:
            silenced.append({"index": idx, "locus_id": u["locus_id"], "address": u["address"],
                             "reason": reason})
    trace = {"ordered": True, "n_loci": len(genome_u), "n_expressed": len(expressed),
             "n_silenced": len(silenced), "expressed": expressed, "silenced": silenced}
    return phenotype, trace


def express_v0(genome_u, env):
    """LOCUS/1 genome -> v0 phenotype dict（key=phenotype_map 目标）。"""
    ph, _ = express(genome_u, env)
    out = {}
    for address, val in ph.items():
        if not address.startswith(PAYLOAD_PREFIX) or address[len(PAYLOAD_PREFIX):] in RESERVED_PAYLOAD:
            raise SchemaUnifyError("express_v0: address %r is not a v0 phenotype target" % (address,))
        out[address[len(PAYLOAD_PREFIX):]] = copy.deepcopy(val)
    return out


def express_fs(genome_u, env):
    """LOCUS/1 genome -> fs phenotype dict（key=fs field 名）。"""
    ph, _ = express(genome_u, env)
    return {fs_field_of_address(address): copy.deepcopy(val) for address, val in ph.items()}


def to_record(genome_u, env, evidence=None):
    """LOCUS/1 genome + env -> FIVE-STATE/1 记录（同一套 to_record 口径，和 chromosome_fs.to_record 逐字段相同）。"""
    ph = express_fs(genome_u, env)
    sigma = ph.get("sigma")
    theta = ph.get("theta", 2)
    phi = ph.get("phi", "")
    prop = ph.get("proposition")
    fals = ph.get("falsify") or []
    if isinstance(fals, str):
        fals = [fals]
    rec = FS.make(sigma, prop, fals, evidence=evidence or ph.get("evidence") or [], theta=theta, phi=phi)
    return rec, ph


# ----------------------------------------------------------------------------
# 基线 / 读数
# ----------------------------------------------------------------------------
BASELINE_SHA = {
    "仿生细胞_20261216/chromosome_v0.py": "2ee13a4064e434ca79de4b18e79a57b1d6cfd4848464250ea97f2090dd5a2303",
    "仿生细胞_20261216/arithmetic_cell.genome.json": "e98b1075c7c0478bed1b8ab552aca4617721bce6d25711d4795ba3ab41f01fb5",
    "仿生细胞_20261216/transformer_block.genome.json": "af406e1a18c454c29f4eb43371c0092be90801b060086f414fea1cb3f0b001ef",
    "底层重建_20261216/chromosome_fs.py": "7c3660bf0c11c933a5f81a7a4def111258034f700447c106cdeb0a1a30cdadcd",
    "底层重建_20261216/fivestate.py": "7d039410004bff22ca1f7b41e4adff957848e8776b08323184c8f4e57b15305a",
}


def _sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _read_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def _write_json(path, obj):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(obj, ensure_ascii=False, indent=1))
        f.write("\n")


def _sha_of_research(rel):
    return _sha256_file(os.path.join(RESEARCH, rel))


def negative_controls():
    out = {}

    def probe(name, fn):
        try:
            fn()
            out[name] = {"raised": False, "error": None}
        except SchemaUnifyError as e:
            out[name] = {"raised": True, "error": str(e)}
        except Exception as e:  # 意外错误类型也如实记，不算通过
            out[name] = {"raised": False, "error": "unexpected " + type(e).__name__ + ": " + str(e)}

    base = {"id": "L_x", "field": "sigma", "allele": "rule", "promoter": {}}

    def unknown_field():
        d = copy.deepcopy(base); d["field"] = "beta"; from_fs(d)

    def unknown_key():
        d = copy.deepcopy(base); d["bogus"] = 1; from_fs(d)

    def missing_key():
        d = copy.deepcopy(base); del d["allele"]; from_fs(d)

    def open_domain_not_v0():
        to_v0(from_fs(CFS.GENOME[0]))

    def reserved_target():
        l = V0.example_transformer_genome()[0]
        l["phenotype_map"] = "proposition"
        from_v0(l)

    def enum_value_outside():
        u = from_v0(V0.example_transformer_genome()[0]); u["value"] = 97; validate_u(u)

    def unknown_promoter_op():
        u = from_v0(V0.example_transformer_genome()[0]); u["promoter"] = {"op": "xor"}; validate_u(u)

    def mutation_mismatch():
        d = copy.deepcopy(base); d["_mutation"] = "offset"; from_fs(d)

    def tree_form_empty():
        d = copy.deepcopy(base); d["_promoter_form"] = "tree"; from_fs(d)

    for name, fn in [("unknown_fs_field", unknown_field), ("fs_unknown_key", unknown_key),
                     ("fs_missing_key", missing_key), ("open_domain_not_v0", open_domain_not_v0),
                     ("reserved_phenotype_target", reserved_target), ("enum_value_outside_alleles", enum_value_outside),
                     ("unknown_promoter_op", unknown_promoter_op), ("mutation_domain_mismatch", mutation_mismatch),
                     ("tree_form_empty", tree_form_empty)]:
        probe(name, fn)
    return out


def build_readings():
    """只读地算全部读数；返回纯数据 dict（无时间戳，可复算）。"""
    ar_path = os.path.join(V0_DIR, "arithmetic_cell.genome.json")
    tr_path = os.path.join(V0_DIR, "transformer_block.genome.json")
    ar = _read_json(ar_path)
    tr = _read_json(tr_path)
    V0.validate_genome(ar)
    V0.validate_genome(tr)
    fs_gen = copy.deepcopy(CFS.GENOME)

    baseline = {rel: {"expected": sha, "actual": _sha_of_research(rel), "match": sha == _sha_of_research(rel)}
                for rel, sha in BASELINE_SHA.items()}

    u_ar = unify_genome(ar, "v0")
    u_tr = unify_genome(tr, "v0")
    u_fs = unify_genome(fs_gen, "fs")

    # --- v0 往返：v0 -> to_fs -> from_fs -> to_v0 == 原文 ---
    views_ar = [to_fs(l) for l in ar]
    views_tr = [to_fs(l) for l in tr]
    rt_ar = []
    for l, v in zip(ar, views_ar):
        u2 = from_fs(v)
        core = {k: v[k] for k in ("id", "field", "allele")}
        rt_ar.append({"locus_id": l["locus_id"], "fs_view_core_ok": core ==
                      {"id": l["locus_id"], "field": PAYLOAD_PREFIX + l["phenotype_map"], "allele": l["value"]},
                      "unified_roundtrip_equal": u2 == from_v0(l), "v0_roundtrip_equal": to_v0(u2) == l})
    rt_tr = []
    for l, v in zip(tr, views_tr):
        u2 = from_fs(v)
        rt_tr.append({"locus_id": l["locus_id"], "unified_roundtrip_equal": u2 == from_v0(l), "v0_roundtrip_equal": to_v0(u2) == l})

    # --- fs 往返：fs -> from_fs -> to_fs == 原文四键 ---
    rt_fs = []
    for f in fs_gen:
        u = from_fs(f)
        back = to_fs(u)
        rt_fs.append({"id": f["id"], "fs_roundtrip_equal": back == f,
                      "address": u["address"], "promoter_scope": u["promoter_scope"], "domain_kind": u["domain"]["kind"]})

    # --- v0 求值等价 ---
    def v0_expr_block(genome, u_genome, envs):
        rows = []
        for env in envs:
            want = V0.expression(genome, env)
            got = express_v0(u_genome, env)
            trace0 = V0.expression_trace(genome, env)[1]
            trace1 = express(u_genome, env)[1]
            ids0 = [e["locus_id"] for e in trace0["expressed"]]
            ids1 = [e["locus_id"] for e in trace1["expressed"]]
            rows.append({"env": env, "equal": got == want, "phenotype": got,
                         "trace_locus_ids_equal": ids0 == ids1, "expressed": ids1,
                         "n_silenced": trace1["n_silenced"]})
        return rows

    ar_expr = v0_expr_block(ar, u_ar, [{"task": "linear2d"}, {"task": "mul"}, {"task": "addsub"}, {"task": "unknown"}, {}])
    tr_expr = v0_expr_block(tr, u_tr, [{}, {"depth": 1}, {"d_model": 96}])

    # --- fs 求值等价（表达式 + 五态记录 k1） ---
    fs_rows = []
    for env, ev in [({"mode": "rule"}, "sha256:" + "a" * 64), ({"mode": "primitive"}, "sha256:" + "b" * 64)]:
        want_rec, want_ph = CFS.to_record(fs_gen, env, evidence=[ev])
        got_rec, got_ph = to_record(u_fs, env, evidence=[ev])
        fs_rows.append({"env": env, "evidence": ev,
                        "expression_equal": got_ph == want_ph,
                        "record_equal_to_chromosome_fs": got_rec == want_rec,
                        "k1": got_rec["k1"], "validate": FS.validate(got_rec),
                        "sigma": got_rec["sigma"], "theta": got_rec["theta"], "phi": got_rec["phi"]})

    neg = negative_controls()
    canon = FS.canonical
    samples = {
        "v0_locus": tr[0],
        "v0_to_unified": to_unified(tr[0]),
        "v0_to_fs_view": to_fs(tr[0]),
        "v0_predicate_tree_example": {"locus": tr[5], "unified": to_unified(tr[5]), "fs_view": to_fs(tr[5])},
        "fs_locus": fs_gen[0],
        "fs_to_unified": to_unified(fs_gen[0]),
        "fs_to_fs_view_roundtrip": to_fs(from_fs(fs_gen[0])),
    }
    readings = {
        "schema": READINGS_SCHEMA,
        "locus_schema": LOCUS_SCHEMA,
        "baseline_sha256": baseline,
        "genomes": {
            "arithmetic_cell": {"loci": len(ar), "genome_sha256": V0.genome_sha(ar),
                                "all_unified_validate": all(validate_u(u) for u in u_ar),
                                "roundtrip_fs_view_then_v0_all": all(r["v0_roundtrip_equal"] for r in rt_ar),
                                "fs_view_core_ok_all": all(r["fs_view_core_ok"] for r in rt_ar),
                                "roundtrip_per_locus": rt_ar,
                                "to_fs_promoter_flat": sum(1 for v in views_ar if "_promoter_form" not in v),
                                "to_fs_promoter_tree": sum(1 for v in views_ar if v.get("_promoter_form") == "tree")},
            "transformer_block": {"loci": len(tr), "genome_sha256": V0.genome_sha(tr),
                                  "all_unified_validate": all(validate_u(u) for u in u_tr),
                                  "roundtrip_fs_view_then_v0_all": all(r["v0_roundtrip_equal"] for r in rt_tr),
                                  "roundtrip_per_locus": rt_tr,
                                  "to_fs_promoter_flat": sum(1 for v in views_tr if "_promoter_form" not in v),
                                  "to_fs_promoter_tree": sum(1 for v in views_tr if v.get("_promoter_form") == "tree")},
            "chromosome_fs": {"loci": len(fs_gen), "genome_sha256": hashlib.sha256(canon(fs_gen).encode("utf-8")).hexdigest(),
                              "all_unified_validate": all(validate_u(u) for u in u_fs),
                              "roundtrip_fs_all": all(r["fs_roundtrip_equal"] for r in rt_fs),
                              "roundtrip_per_locus": rt_fs},
        },
        "expression_v0": {"arithmetic_cell": ar_expr, "transformer_block": tr_expr},
        "records_fs": fs_rows,
        "negative_controls": neg,
        "samples": samples,
    }
    return readings


# ----------------------------------------------------------------------------
# selftest / CLI
# ----------------------------------------------------------------------------
def run_selftest():
    checks = []

    def chk(name, ok, detail=None):
        checks.append({"name": name, "ok": bool(ok), "detail": detail})

    try:
        r1 = build_readings()
        r2 = build_readings()
        chk("baseline source sha256 x5 match recorded", all(v["match"] for v in r1["baseline_sha256"].values()),
            {k: v["actual"] for k, v in r1["baseline_sha256"].items()})
        g = r1["genomes"]
        chk("arithmetic_cell: %d loci all validate as LOCUS/1" % g["arithmetic_cell"]["loci"], g["arithmetic_cell"]["all_unified_validate"])
        chk("arithmetic_cell: v0 -> to_fs -> from_fs -> to_v0 roundtrip all loci", g["arithmetic_cell"]["roundtrip_fs_view_then_v0_all"],
            [x["locus_id"] for x in g["arithmetic_cell"]["roundtrip_per_locus"] if not x["v0_roundtrip_equal"]])
        chk("transformer_block: %d loci all validate as LOCUS/1" % g["transformer_block"]["loci"], g["transformer_block"]["all_unified_validate"])
        chk("transformer_block: v0 -> to_fs -> from_fs -> to_v0 roundtrip all loci", g["transformer_block"]["roundtrip_fs_view_then_v0_all"],
            [x["locus_id"] for x in g["transformer_block"]["roundtrip_per_locus"] if not x["v0_roundtrip_equal"]])
        chk("transformer_block: gt promoter goes to fs as tree with _promoter_form=tree", g["transformer_block"]["to_fs_promoter_tree"] == 1 and g["transformer_block"]["to_fs_promoter_flat"] == 5,
            {"flat": g["transformer_block"]["to_fs_promoter_flat"], "tree": g["transformer_block"]["to_fs_promoter_tree"]})
        chk("chromosome_fs GENOME: %d loci validate as LOCUS/1" % g["chromosome_fs"]["loci"], g["chromosome_fs"]["all_unified_validate"])
        chk("chromosome_fs GENOME: fs -> from_fs -> to_fs roundtrip all loci (exact 4-key dict)", g["chromosome_fs"]["roundtrip_fs_all"],
            [x["id"] for x in g["chromosome_fs"]["roundtrip_per_locus"] if not x["fs_roundtrip_equal"]])
        for block in ("arithmetic_cell", "transformer_block"):
            rows = r1["expression_v0"][block]
            chk("%s: unified express_v0 == chromosome_v0.expression on %d envs" % (block, len(rows)), all(x["equal"] for x in rows),
                [x["env"] for x in rows if not x["equal"]])
            chk("%s: expressed locus id order == chromosome_v0 trace on %d envs" % (block, len(rows)), all(x["trace_locus_ids_equal"] for x in rows),
                [x["env"] for x in rows if not x["trace_locus_ids_equal"]])
        fr = r1["records_fs"]
        chk("chromosome_fs: unified expression == chromosome_fs.expression for rule+primitive", all(x["expression_equal"] for x in fr))
        chk("chromosome_fs: unified to_record == chromosome_fs.to_record for rule+primitive (incl. k1)", all(x["record_equal_to_chromosome_fs"] for x in fr),
            [x["k1"] for x in fr])
        chk("chromosome_fs: unified records pass fivestate.validate", all(x["validate"] == [] for x in fr), [x["validate"] for x in fr])
        chk("chromosome_fs: rule k1 != primitive k1", len(set(x["k1"] for x in fr)) == 2)
        chk("negative controls: all 9 raise SchemaUnifyError", all(v["raised"] for v in r1["negative_controls"].values()),
            {k: v["error"] for k, v in r1["negative_controls"].items() if not v["raised"]})
        chk("two-pass build_readings in-process canonical equal", FS.canonical(r1) == FS.canonical(r2))
    except Exception as e:  # 自测自身不应炸；炸了如实记红
        checks.append({"name": "unexpected exception in selftest", "ok": False, "detail": type(e).__name__ + ": " + str(e)})
    passed = sum(1 for c in checks if c["ok"])
    return {"schema": READINGS_SCHEMA + "/selftest", "passed": passed, "total": len(checks),
            "all_passed": bool(checks) and passed == len(checks), "checks": checks}


def main(argv=None):
    ap = argparse.ArgumentParser(description="LOCUS/1 schema unify (chromosome_v0 <-> chromosome_fs)")
    ap.add_argument("--run", action="store_true", help="build readings.json (two passes in-process)")
    ap.add_argument("--selftest", action="store_true", help="run checks and write selftest_report.json")
    args = ap.parse_args(argv)
    if not (args.run or args.selftest):
        ap.print_help()
        return 0
    rc = 0
    if args.run:
        r1 = build_readings()
        r2 = build_readings()
        same = FS.canonical(r1) == FS.canonical(r2)
        r1["determinism"] = {"scope": "build_readings() called twice in the same process", "two_pass_equal": same}
        _write_json(READINGS_FILE, r1)
        g = r1["genomes"]
        print(json.dumps({"arithmetic_cell_roundtrip": g["arithmetic_cell"]["roundtrip_fs_view_then_v0_all"],
                          "transformer_block_roundtrip": g["transformer_block"]["roundtrip_fs_view_then_v0_all"],
                          "chromosome_fs_roundtrip": g["chromosome_fs"]["roundtrip_fs_all"],
                          "two_pass_equal": same}, ensure_ascii=False))
        if not same:
            rc = 1
    if args.selftest:
        rep = run_selftest()
        _write_json(SELFTEST_FILE, rep)
        print(json.dumps({"passed": rep["passed"], "total": rep["total"], "all_passed": rep["all_passed"],
                          "failures": [c["name"] for c in rep["checks"] if not c["ok"]]}, ensure_ascii=False))
        if not rep["all_passed"]:
            rc = 1
    return rc


if __name__ == "__main__":
    sys.exit(main())
