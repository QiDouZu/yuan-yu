# -*- coding: utf-8 -*-
"""twin_ab_spectrum_full — 孪生脑 held-out A-B：Balmer 全系 + Lyman 系（NIST ASD 实测真空波长）。

口径（frozen/float_distinction.json + frozen/distinction_standard_v4.json）：
  L0 结构形式无浮点（Fraction/符号/严格区间）；L2 真实经验数值有浮点，只作区间对齐。
本件做到更强：连对照/显示也全用 Fraction + 整数定点，全文没有 float()、float 字面量、math.xxx、numpy。

A（底层换算 = 孪生脑结构）：只用一条实测线标定 K = c/R∞（nm）。
  Balmer: δE(n) = 1/2² − 1/n² = 1/4 − 1/n²
  Lyman : δE(n) = 1/1² − 1/n² = 1 − 1/n²
  K = λ_anchor · δE(anchor)   （Fraction 精确有理数）
  λ_A(n) = K / δE(n)          （Fraction 精确有理数，无任何浮点）
  主标定线：Lyα（1→2）。稳健性副标定线：Hα（2→3）。每次只用其中一条。
B（基线）：所有线都猜标定线的波长。

真实值【实测】：NIST Atomic Spectra Database (ASD) Lines Form，H I，观测真空波长 obs_wl_vac(nm) 与
  观测不确定度 unc_obs_wl(nm)。选行规则：每个上能级主量子数 n 的“主线”观测行——lower 为整壳层
  （Balmer lower=2，Lyman lower=1s），upper 为整数 n、无 J/term 分裂的 NIST 推荐混合值。
  取数日期：2026-12-16（UTC+8），show_av=3 强制 Vacuum (all wavelengths)。
  入口: https://physics.nist.gov/PhysRefData/ASD/lines_form.html
  查询（均附 &spectra=H+I&unit=1&format=3&show_av=3&show_obs_wl=1&show_calc_wl=1&unc_out=1）：
    Balmer: lines1.pl?low_w=380&upp_w=700
    Balmer: lines1.pl?low_w=360&upp_w=383.6
    Lyman : lines1.pl?low_w=90&upp_w=125
  完整 URL 与原始行见同目录 twin_ab_spectrum_full.NIST_ASD_vacuum.tsv。

【重要更正·口径】任务书里的 Hα 656.28 / Hβ 486.13 / Hγ 434.05 / Hδ 410.17 / Hε 397.00 是 NIST ASD 的
  空气波长（obs_wl_air，show_av=2 默认），不是真空波长；Rydberg 公式 λ=c/(R∞Δ) 给的是真空波长，故本件
  用 show_av=3 的真空观测值 Hα 656.460 / Hβ 486.271 / Hγ 434.1692 / Hδ 410.2892 / Hε 397.1198 nm。
  两者系统性相差约 0.1–0.25 nm（n→3 最大）。旧件 twin_ab_spectrum.py 也把空气值标成真空；未改旧件。
  Ritz 真空波长（由实测能级推算）只作【推算对照】，不进主 MSE。

标签: NIST 观测=【实测】；A 预测=【推算】；Ritz 对照=【推算】；MSE/误差=由前两者精确有理数算出。
"""
from fractions import Fraction as F
from math import isqrt  # 仅整数开方，用于把 MSE 显示成 RMSE；不做浮点运算
import json
import sys

# -----------------------------------------------------------------------------
# L2 经验数据（NIST ASD 观测真空波长，nm，原样十进制字符串 -> Fraction 精确读入）
# (series, n_hi, obs_wl_vac_nm, unc_obs_nm, ritz_wl_vac_nm, unc_ritz_nm, intensity, blend_flag, tp_ref, line_ref)
# n_lo: Balmer=2, Lyman=1。blend_flag=True 表示 NIST intensity 标了 bl（混合/未分辨，观测值可靠性较低）。
# -----------------------------------------------------------------------------
NIST_ROWS = [
    ("Balmer", 3, "656.460", "0.003", "656.4632", "0.0007", "500000", False, "T8637", "L7400c29"),
    ("Balmer", 4, "486.271", "0.005", "486.2691", "0.0003", "180000", False, "T8637", "L7439c30"),
    ("Balmer", 5, "434.1692", "0.0006", "434.1691", "0.0003", "90000", False, "T8637", "L7436c29"),
    ("Balmer", 6, "410.2892", "0.0006", "410.28991", "0.00024", "70000", False, "T8637", "L7436c29"),
    ("Balmer", 7, "397.1198", "0.0006", "397.12020", "0.00022", "30000", False, "T8637", "L7436c29"),
    ("Balmer", 8, "389.0166", "0.0006", "389.01577", "0.00021", "70000", False, "T8637", "L7436c29"),
    ("Balmer", 9, "383.6485", "0.0006", "383.64789", "0.00021", "30000", False, "T8637", "L7436c29"),
    ("Balmer", 10, "379.8987", "0.0006", "379.89827", "0.00020", "17000", False, "T8637", "L7436c29"),
    ("Balmer", 11, "377.1704", "0.0006", "377.17081", "0.00020", "9000", False, "T8637", "L7436c29"),
    ("Balmer", 12, "375.1217", "0.0006", "375.12244", "0.00020", "8000", False, "T8637", "L7436c29"),
    ("Balmer", 13, "373.5431", "0.0006", "373.54365", "0.00020", "6000", False, "T8637", "L7436c29"),
    ("Balmer", 14, "372.3005", "0.0006", "372.30035", "0.00019", "5000", False, "T8637", "L7436c29"),
    ("Balmer", 15, "371.3034", "0.0006", "371.30334", "0.00019", "3300", False, "T8637", "L7436c29"),
    ("Balmer", 16, "370.4913", "0.0006", "370.49132", "0.00019", "2800", False, "T8637", "L7436c29"),
    ("Balmer", 17, "369.8209", "0.0006", "369.82103", "0.00019", "2300", False, "T8637", "L7436c29"),
    ("Balmer", 18, "369.2602", "0.0006", "369.26119", "0.00019", "2300", False, "T8637", "L7436c29"),
    ("Balmer", 19, "368.7881", "0.0006", "368.78871", "0.00019", "2000", False, "T8637", "L7436c29"),
    ("Balmer", 20, "368.3871", "0.0006", "368.38627", "0.00019", "1700", False, "T8637", "L7436c29"),
    ("Balmer", 21, "368.0418", "0.0006", "368.04065", "0.00019", "1700", False, "T8637", "L7436c29"),
    ("Balmer", 22, "367.7423", "0.0006", "367.74160", "0.00019", "1400", False, "T8637", "L7436c29"),
    ("Balmer", 23, "367.486", "0.003", "367.48110", "0.00019", "1300", False, "T8637", "L7400c29"),
    ("Balmer", 24, "367.237", "0.010", "367.25279", "0.00019", "1200bl", True, "T8637", "L7400c29"),
    ("Balmer", 25, "367.050", "0.003", "367.05155", "0.00019", "1300", False, "T8637", "L7400c29"),
    ("Balmer", 26, "366.877", "0.003", "366.87327", "0.00019", "1000", False, "T8637", "L7400c29"),
    ("Balmer", 27, "366.712", "0.003", "366.71458", "0.00019", "900", False, "T8637", "L7400c29"),
    ("Balmer", 28, "366.569", "0.010", "366.57269", "0.00019", "1000bl", True, "T8637", "L7400c29"),
    ("Balmer", 29, "366.445", "0.010", "366.44533", "0.00019", "900bl", True, "T8637", "L7400c29"),
    ("Balmer", 30, "366.326", "0.010", "366.33056", "0.00019", "1100bl", True, "T8637", "L7400c29"),
    ("Balmer", 31, "366.231", "0.003", "366.22678", "0.00019", "800", False, "T8637", "L7400c29"),
    ("Balmer", 32, "366.136", "0.010", "366.13263", "0.00019", "700bl", True, "T8637", "L7400c29"),
    ("Balmer", 33, "366.045", "0.003", "366.04695", "0.00019", "700", False, "T8637", "L7400c29"),
    ("Balmer", 34, "365.969", "0.003", "365.96876", "0.00019", "700", False, "T8637", "L7400c29"),
    ("Balmer", 35, "365.908", "0.010", "365.89720", "0.00019", "700bl", True, "T8637", "L7400c29"),
    ("Balmer", 36, "365.829", "0.003", "365.83154", "0.00019", "700", False, "T8637", "L7400c29"),
    ("Balmer", 37, "365.769", "0.003", "365.77116", "0.00019", "700", False, "T8637", "L7400c29"),
    ("Lyman", 2, "121.56701", "0.00021", "121.56701", "0.00015", "840000", False, "T8637", "L12020"),
    ("Lyman", 3, "102.5728", "0.0003", "102.57220", "0.00003", "250000", False, "T8637", "L3545"),
    ("Lyman", 4, "97.2517", "0.0014", "97.253650", "0.000011", "83000", False, "T8637", "L8834"),
    ("Lyman", 5, "94.9742", "0.0004", "94.974287", "0.000005", "33000", False, "T8637", "L3545"),
    ("Lyman", 6, "93.7814", "0.0014", "93.780331", "0.000004", "19000", False, "T8637", "L8834"),
    ("Lyman", 7, "93.0751", "0.0014", "93.0748142", "0.0000020", "5600", False, "T8637", "L8834"),
    ("Lyman", 8, "92.6249", "0.0014", "92.6225605", "0.0000013", "11000", False, "T8637", "L8834"),
    ("Lyman", 9, "92.3148", "0.0014", "92.3150275", "0.0000009", "12000", False, "T8637", "L8834"),
    ("Lyman", 10, "92.0947", "0.0014", "92.0963006", "0.0000007", "7400", False, "T8637", "L8834"),
    ("Lyman", 11, "91.9342", "0.0014", "91.9351334", "0.0000005", "6100", False, "T8637", "L8834"),
    ("Lyman", 12, "91.8125", "0.0013", "91.8129300", "0.0000004", "5600", False, "T8637", "L8834"),
]

GREEK = "αβγδεζηθικλμνξοπρστυφχψω"


def D(s):
    """十进制字符串 -> 精确 Fraction（L2 测量值的精确有理表示，不用浮点）。"""
    return F(s)


def delta(series, n):
    """底层换算的无浮点结构：Balmer = 1/4 − 1/n²，Lyman = 1 − 1/n²。"""
    lo = 2 if series == "Balmer" else 1
    return F(1, lo * lo) - F(1, n * n)


def label(series, n):
    if series == "Balmer":
        i = n - 3
        return "H" + GREEK[i] if 0 <= i < len(GREEK) else "Balmer-n%d" % n
    return "Ly" + GREEK[n - 2]


def fixed(x, places):
    """Fraction -> 定点十进制字符串（四舍五入 half-up），纯整数运算，无浮点。"""
    sign = "-" if x < 0 else ""
    if x < 0:
        x = -x
    scale = 10 ** places
    q, r = divmod(x.numerator * scale, x.denominator)
    if 2 * r >= x.denominator:
        q += 1
    if q == 0:
        sign = ""
    ip, fp = divmod(q, scale)
    return sign + str(ip) + "." + str(fp).zfill(places)


def sqrt_fixed(x, places):
    """正 Fraction 的平方根向下截断到 places 位（整数 isqrt，无浮点）。仅用于显示 RMSE。"""
    q = isqrt((x.numerator * 10 ** (2 * places)) // x.denominator)
    return fixed(F(q, 10 ** places), places)


def rat(x):
    return "%d/%d" % (x.numerator, x.denominator)


# -----------------------------------------------------------------------------
# 数据完整性的结构自检（精确整数/Fraction）
# -----------------------------------------------------------------------------
assert len(NIST_ROWS) == 46
assert sum(1 for r in NIST_ROWS if r[0] == "Balmer") == 35
assert sum(1 for r in NIST_ROWS if r[0] == "Lyman") == 11
assert sorted(r[1] for r in NIST_ROWS if r[0] == "Balmer") == list(range(3, 38))
assert sorted(r[1] for r in NIST_ROWS if r[0] == "Lyman") == list(range(2, 13))
for r in NIST_ROWS:
    assert D(r[2]) > 0 and D(r[3]) > 0 and D(r[4]) > 0 and D(r[5]) > 0
    assert delta(r[0], r[1]) > 0

COLS = ("series", "n_hi", "obs", "unc_obs", "ritz", "unc_ritz", "intensity", "blend", "tp_ref", "line_ref")


def evaluate(anchor_series, anchor_n, detail=True):
    rows = [dict(zip(COLS, r)) for r in NIST_ROWS]
    anchor = next(r for r in rows if r["series"] == anchor_series and r["n_hi"] == anchor_n)
    lam0 = D(anchor["obs"])
    u0 = D(anchor["unc_obs"])
    d0 = delta(anchor_series, anchor_n)
    K = lam0 * d0                       # 标定常数 K=c/R∞，单位 nm，精确有理数
    Klo = (lam0 - u0) * d0               # L2 观测区间 -> K 的严格区间（δ>0，方向保序）
    Khi = (lam0 + u0) * d0
    held = [r for r in rows if not (r["series"] == anchor_series and r["n_hi"] == anchor_n)]
    out_rows = []
    sums = {}

    def bucket(key):
        return sums.setdefault(key, {"a2": F(0), "b2": F(0), "r2": F(0), "n": 0, "overlap": 0,
                                     "nonblend_n": 0, "nonblend_a2": F(0), "nonblend_b2": F(0)})

    for r in held:
        n = r["n_hi"]
        d = delta(r["series"], n)
        pred = K / d                    # A: Fraction 精确预测
        plo = Klo / d
        phi = Khi / d                   # A 的预测区间（只来自标定线观测不确定度）
        obs = D(r["obs"])
        unc = D(r["unc_obs"])
        olo = obs - unc
        ohi = obs + unc
        ritz = D(r["ritz"])
        a_err = pred - obs              # 有符号：A − NIST观测
        b_err = lam0 - obs              # B（全猜标定线）− NIST观测
        ritz_err = pred - ritz
        overlap = (plo <= ohi) and (olo <= phi)
        for key in (r["series"], "ALL"):
            s = bucket(key)
            a2 = a_err * a_err
            b2 = b_err * b_err
            s["a2"] += a2
            s["b2"] += b2
            s["r2"] += ritz_err * ritz_err
            s["n"] += 1
            s["overlap"] += 1 if overlap else 0
            if not r["blend"]:
                s["nonblend_n"] += 1
                s["nonblend_a2"] += a2
                s["nonblend_b2"] += b2
        if detail:
            out_rows.append({
                "series": r["series"], "line": label(r["series"], n), "n_lower": 2 if r["series"] == "Balmer" else 1, "n_upper": n,
                "deltaE_exact": rat(d),
                "[实测]NIST_obs_vac_nm": r["obs"], "[实测]NIST_unc_nm": r["unc_obs"],
                "[实测]NIST_interval_nm": [fixed(olo, 9), fixed(ohi, 9)],
                "[推算]A_pred_nm": fixed(pred, 9), "[推算]A_interval_nm_from_anchor_unc": [fixed(plo, 9), fixed(phi, 9)],
                "[推算]A_err_nm": fixed(a_err, 9), "[推算]A_abs_err_nm": fixed(abs(a_err), 9),
                "[推算]A_in_NIST_interval": bool(overlap),
                "[推算]B_pred_nm": fixed(lam0, 9), "[推算]B_err_nm": fixed(b_err, 9), "[推算]B_abs_err_nm": fixed(abs(b_err), 9),
                "[推算对照]NIST_Ritz_vac_nm": r["ritz"], "[推算对照]A_minus_Ritz_nm": fixed(ritz_err, 9),
                "blend_flagged_by_NIST": bool(r["blend"]), "NIST_intensity": r["intensity"],
                "NIST_tp_ref": r["tp_ref"], "NIST_line_ref": r["line_ref"],
            })
    A = sums["ALL"]
    mse_A = A["a2"] / A["n"]
    mse_B = A["b2"] / A["n"]
    mse_R = A["r2"] / A["n"]
    by = {}
    for k in ("Balmer", "Lyman"):
        if k in sums:
            s = sums[k]
            by[k] = {"heldout": s["n"], "mse_A_nm2": fixed(s["a2"] / s["n"], 12), "mse_B_nm2": fixed(s["b2"] / s["n"], 12),
                     "benefit": bool(s["a2"] < s["b2"]), "A_interval_overlap": "%d/%d" % (s["overlap"], s["n"]),
                     "rmse_A_nm": sqrt_fixed(s["a2"] / s["n"], 9), "rmse_B_nm": sqrt_fixed(s["b2"] / s["n"], 9),
                     "nonblend_heldout": s["nonblend_n"],
                     "nonblend_mse_A_nm2": fixed(s["nonblend_a2"] / s["nonblend_n"], 12),
                     "nonblend_mse_B_nm2": fixed(s["nonblend_b2"] / s["nonblend_n"], 12)}
    res = {
        "anchor": {"series": anchor_series, "line": label(anchor_series, anchor_n),
                   "n_lower": 2 if anchor_series == "Balmer" else 1, "n_upper": anchor_n,
                   "[实测]lambda_anchor_vac_nm": anchor["obs"], "[实测]unc_nm": anchor["unc_obs"],
                   "deltaE_exact": rat(d0),
                   "K_c_over_Rinf_nm_exact": rat(K), "K_nm_decimal": fixed(K, 12),
                   "K_interval_nm_exact": [rat(Klo), rat(Khi)]},
        "counts": {"total_lines": len(rows), "calibration_lines": 1, "heldout": A["n"],
                   "balmer_total": 35, "lyman_total": 11,
                   "balmer_heldout": sums.get("Balmer", {}).get("n", 0),
                   "lyman_heldout": sums.get("Lyman", {}).get("n", 0),
                   "calibration_in_heldout": False,
                   "blend_flagged_heldout": A["n"] - A["nonblend_n"]},
        "totals": {"mse_A_nm2": fixed(mse_A, 12), "mse_A_nm2_exact": rat(mse_A),
                   "mse_B_nm2": fixed(mse_B, 12), "mse_B_nm2_exact": rat(mse_B),
                   "benefit": bool(mse_A < mse_B),
                   "rmse_A_nm": sqrt_fixed(mse_A, 9), "rmse_B_nm": sqrt_fixed(mse_B, 9),
                   "mse_A_over_mse_B_exact": rat(mse_A / mse_B),
                   "mse_A_over_mse_B_decimal": fixed(mse_A / mse_B, 15),
                   "A_interval_overlap": "%d/%d" % (A["overlap"], A["n"]),
                   "nonblend_heldout": A["nonblend_n"],
                   "nonblend_mse_A_nm2": fixed(A["nonblend_a2"] / A["nonblend_n"], 12),
                   "nonblend_mse_B_nm2": fixed(A["nonblend_b2"] / A["nonblend_n"], 12),
                   "[推算对照]mse_A_vs_NIST_Ritz_nm2": fixed(mse_R, 12),
                   "[推算对照]rmse_A_vs_NIST_Ritz_nm": sqrt_fixed(mse_R, 9)},
        "by_series": by,
    }
    if detail:
        res["heldout_lines"] = out_rows
    return res


def main():
    primary = evaluate("Lyman", 2, detail=True)   # 只用 Lyα 一条线标定
    alt = evaluate("Balmer", 3, detail=False)     # 稳健性：只用 Hα 一条线标定
    doc = {
        "schema": "TWIN-AB-SPECTRUM-FULL/1",
        "primary": primary,
        "robustness_alt_anchor": {"note": "换一条线单独标定（只用 Hα，不用 Lyα）；held-out=其余45条，含 Lyα。",
                                  "summary": alt},
        "labels": {"A": "【推算】底层换算：单线标定 K=c/R∞，λ=K/δE；全程 Fraction 精确有理数",
                   "B": "【推算】基线：所有线都猜标定线波长",
                   "truth": "【实测】NIST ASD obs_wl_vac(nm) ± unc_obs_wl；主 MSE 以它为真值",
                   "ritz": "【推算对照】NIST ASD ritz_wl_vac，由实测能级推算，只对照不进主 MSE"},
        "source": {"database": "NIST Atomic Spectra Database (ASD) Lines Form, H I",
                   "url": "https://physics.nist.gov/PhysRefData/ASD/lines_form.html",
                   "retrieved": "2026-12-16", "vacuum_option": "show_av=3 (Vacuum all wavelengths)", "unit": "nm",
                   "balmer_query_range_nm": ["360", "700"], "lyman_query_range_nm": ["90", "125"],
                   "selection": "per n: lower=2 (Balmer) or 1s (Lyman), upper integer n without J/term fine-structure label; NIST observed vacuum wavelength + unc_obs"},
        "float_audit": {"A_path": "Fraction only (decimal strings -> Fraction; integer arithmetic formatting); zero float()/float literals/math.*/numpy",
                        "comparison_path": "also Fraction; floats not needed even for comparison/display",
                        "note": "L2 empirical values enter as exact rationals of their published decimal strings plus symmetric uncertainty intervals."},
        "caveats": [
            "更正：Hα 656.28/Hβ 486.13/Hγ 434.05/Hδ 410.17/Hε 397.00 是空气波长，不是真空；本件用 NIST ASD show_av=3 真空观测值。",
            "真值取 NIST 每 n 的主线观测混合值（无 J 分裂），不是单条精细结构分量；Rydberg 公式不含精细结构/兰姆移位/超精细。",
            "高 n Balmer 部分主线被 NIST 标 bl（blend）；仍按实测列入主统计并逐行标记，另给非混合子集 MSE。",
            "预测区间只传播标定线观测不确定度，不含理论模型误差；A_in_NIST_interval=False 表示模型误差/真值不确定度超出观测区间。",
            "MSE 两个系各线等权（不是按测量精度加权）；分系列 MSE 另见 by_series。",
        ],
    }
    text = json.dumps(doc, ensure_ascii=False, sort_keys=True, indent=1)
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
