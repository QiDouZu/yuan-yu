# -*- coding: utf-8 -*-
"""
Self-contained synthetic identifiability test for JEPA-style representations.

World: z ~ N(0, I_d);  x = sin(W z) in R^D, D = T*P tokens; fixed hidden W.
Model: small I-JEPA-style transformer encoder + EMA target + latent predictor +
       SIGReg (Epps-Pulley characteristic-function test, as in LeJEPA) on embeddings.
Probe: frozen encoder -> linear OLS from pooled embedding e to z, held-out MSE / R2.
Baselines: raw-observation OLS, PCA-k + OLS, random-feature OLS.

Everything is measured by actually running this file. No numbers are baked in.
"""
import argparse, json, math, os, time
import torch
import torch.nn as nn
import torch.nn.functional as F


# ----------------------------------------------------------------------------- data
class World:
    def __init__(self, d, T, P, w_scale, seed):
        self.d, self.T, self.P = d, T, P
        self.D = T * P
        g = torch.Generator(device="cpu").manual_seed(seed)
        self.W = torch.randn(d, self.D, generator=g) * w_scale  # fixed hidden map

    def sample(self, n, gen):
        z = torch.randn(n, self.d, generator=gen)
        x = torch.sin(z @ self.W)
        return x.view(n, self.T, self.P), z


# ----------------------------------------------------------------------------- model
class Encoder(nn.Module):
    """Per-token MLP -> positional embedding -> transformer -> per-token embedding."""
    def __init__(self, tok_dim, T, d_model, n_layers, n_heads, emb_dim, ffn=128, dropout=0.0, use_cls=False):
        super().__init__()
        self.T = T
        self.use_cls = use_cls
        self.inp = nn.Sequential(nn.Linear(tok_dim, d_model), nn.GELU(), nn.Linear(d_model, d_model))
        self.pos = nn.Parameter(torch.randn(1, T, d_model) * 0.02)
        if use_cls:
            self.cls = nn.Parameter(torch.randn(1, 1, d_model) * 0.02)
        layer = nn.TransformerEncoderLayer(
            d_model=d_model, nhead=n_heads, dim_feedforward=ffn, dropout=dropout,
            batch_first=True, norm_first=True, activation="gelu")
        self.tf = nn.TransformerEncoder(layer, num_layers=n_layers)
        self.norm = nn.LayerNorm(d_model)
        self.head = nn.Linear(d_model, emb_dim)

    def forward(self, tokens, visible_mask=None):
        h = self.inp(tokens) + self.pos
        if visible_mask is not None:
            h = h * visible_mask.unsqueeze(-1)
        if self.use_cls:
            cls = self.cls.expand(h.shape[0], -1, -1)
            h = torch.cat([cls, h], 1)
        h = self.norm(self.tf(h))
        return self.head(h)  # use_cls=False: (B,T,E); True: (B,1+T,E) with [:,0] the CLS embedding


class Predictor(nn.Module):
    """One shared MLP predicts each masked token's target embedding from context + target position."""
    def __init__(self, T, emb_dim, d_model, pos_dim, hidden=256):
        super().__init__()
        self.T = T
        self.net = nn.Sequential(
            nn.Linear(T * emb_dim + pos_dim, hidden), nn.GELU(),
            nn.Linear(hidden, hidden), nn.GELU(),
            nn.Linear(hidden, emb_dim))

    def forward(self, ctx_emb, tgt_pos_idx, pos_table):
        # ctx_emb: (B, T, E) with masked tokens zeroed; tgt_pos_idx: (B, M)
        B, M = tgt_pos_idx.shape
        ctx = ctx_emb.flatten(1).unsqueeze(1).expand(B, M, -1)
        pos = pos_table[tgt_pos_idx]  # (B, M, pos_dim)
        return self.net(torch.cat([ctx, pos], -1))


# ----------------------------------------------------------------------------- SIGReg (LeJEPA)
def l2norm(t, eps=1e-6):
    return F.normalize(t, dim=-1, eps=eps)


def sigreg_loss(x, num_slices=256, domain=(-5.0, 5.0), num_knots=17):
    """Epps-Pulley characteristic-function test against N(0,1), random 1-D slices.
    Ported from philwang's vit_pytorch/lejepa.py (Balestriero & LeCun, LeJEPA)."""
    x = x.float()
    dim = x.shape[-1]
    rand_projs = l2norm(torch.randn((num_slices, dim), device=x.device, dtype=x.dtype))
    t = torch.linspace(domain[0], domain[1], num_knots, device=x.device, dtype=x.dtype)
    exp_f = (-0.5 * t.square()).exp()
    x_t = torch.einsum("...d,md->...m", x, rand_projs)
    x_t = x_t.reshape(-1, num_slices, 1) * t
    ecf_cos = x_t.cos().mean(dim=0)
    ecf_sin = x_t.sin().mean(dim=0)
    err = ((ecf_cos - exp_f).square() + ecf_sin.square()) * exp_f
    return torch.trapezoid(err, t, dim=-1).mean()


# ----------------------------------------------------------------------------- probes / baselines
def ols_metrics(Ftr, Ztr, Fte, Zte):
    """Closed-form least squares (with intercept). Returns MSE (mean over dims), R2 (mean over dims)."""
    Ftr = Ftr.double(); Fte = Fte.double(); Ztr = Ztr.double(); Zte = Zte.double()
    Xtr = torch.cat([Ftr, torch.ones(len(Ftr), 1, dtype=torch.float64, device=Ftr.device)], 1)
    Xte = torch.cat([Fte, torch.ones(len(Fte), 1, dtype=torch.float64, device=Fte.device)], 1)
    # lstsq: solve X W = Z (minimum-norm via linalg.lstsq)
    W = torch.linalg.lstsq(Xtr, Ztr).solution
    P = Xte @ W
    res = ((P - Zte) ** 2).mean(0)
    tot = ((Zte - Zte.mean(0)) ** 2).mean(0)
    r2_per = 1 - res / tot
    return float(res.mean().item()), float(r2_per.mean().item()), [float(v) for v in r2_per.cpu()]


@torch.no_grad()
def encode_reps(encoder, x, device, bs=2048):
    """Frozen-encoder representations for every sample: (mean-pooled tokens, CLS if any, concat tokens)."""
    means, clss, concats = [], [], []
    for i in range(0, len(x), bs):
        e = encoder(x[i:i + bs].to(device))  # (b,T,E) or (b,1+T,E) with CLS
        if getattr(encoder, 'use_cls', False):
            clss.append(e[:, 0].cpu()); tok = e[:, 1:]
        else:
            tok = e
        means.append(tok.mean(1).cpu()); concats.append(tok.flatten(1).cpu())
    cls = torch.cat(clss, 0) if clss else None
    return torch.cat(means, 0), cls, torch.cat(concats, 0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--d", type=int, default=6)
    ap.add_argument("--T", type=int, default=8)
    ap.add_argument("--P", type=int, default=8)
    ap.add_argument("--w_scale", type=float, default=0.8)
    ap.add_argument("--d_model", type=int, default=64)
    ap.add_argument("--layers", type=int, default=2)
    ap.add_argument("--heads", type=int, default=4)
    ap.add_argument("--emb_dim", type=int, default=64)
    ap.add_argument("--ffn", type=int, default=128)
    ap.add_argument("--pred_hidden", type=int, default=256)
    ap.add_argument("--steps", type=int, default=10000)
    ap.add_argument("--batch", type=int, default=256)
    ap.add_argument("--mask_ratio", type=float, default=0.5)
    ap.add_argument("--lr", type=float, default=1e-3)
    ap.add_argument("--wd", type=float, default=1e-4)
    ap.add_argument("--ema", type=float, default=0.996)
    ap.add_argument("--lam_tok", type=float, default=1.0)
    ap.add_argument("--lam_pool", type=float, default=1.0)
    ap.add_argument("--slices", type=int, default=256)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--probe_train", type=int, default=100000)
    ap.add_argument("--probe_test", type=int, default=20000)
    ap.add_argument("--log_every", type=int, default=2000)
    ap.add_argument("--out", type=str, default="")  # e.g. run_main.json
    ap.add_argument("--device", type=str, default="cuda")
    ap.add_argument("--use_cls", action="store_true")
    ap.add_argument("--mode", type=str, default="ijepa", choices=["ijepa", "lejepa"])
    ap.add_argument("--keep", type=float, default=0.6)
    ap.add_argument("--proj_dim", type=int, default=64)
    args = ap.parse_args()

    device = torch.device(args.device if (args.device != "cuda" or torch.cuda.is_available()) else "cpu")
    t_start = time.time()
    torch.manual_seed(args.seed)
    world = World(args.d, args.T, args.P, args.w_scale, seed=args.seed + 1000)
    gen_train = torch.Generator(device="cpu").manual_seed(args.seed + 7)

    emb_dim = args.emb_dim
    pos_dim = 16
    pos_table = nn.Parameter(torch.randn(args.T, pos_dim, device=device) * 0.5)
    encoder = Encoder(args.P, args.T, args.d_model, args.layers, args.heads, emb_dim, args.ffn, use_cls=args.use_cls).to(device)
    target_encoder = Encoder(args.P, args.T, args.d_model, args.layers, args.heads, emb_dim, args.ffn, use_cls=args.use_cls).to(device)
    target_encoder.load_state_dict(encoder.state_dict())
    for p in target_encoder.parameters():
        p.requires_grad_(False)
    predictor = Predictor(args.T, emb_dim, args.d_model, pos_dim, args.pred_hidden).to(device)

    projector = None
    if args.mode == "lejepa":
        # projector used only for the invariance/prediction loss; SIGReg keeps the encoder embedding isotropic-Gaussian
        projector = nn.Sequential(nn.Linear(emb_dim, 128), nn.GELU(), nn.Linear(128, args.proj_dim)).to(device)
    params = [p for p in encoder.parameters()] + [p for p in predictor.parameters()] + [pos_table]
    if projector is not None:
        params = params + list(projector.parameters())
    n_enc = sum(p.numel() for p in encoder.parameters())
    n_pred = sum(p.numel() for p in predictor.parameters())
    n_proj = sum(p.numel() for p in projector.parameters()) if projector is not None else 0
    n_pos = pos_table.numel()
    opt = torch.optim.AdamW(params, lr=args.lr, weight_decay=args.wd)

    M = int(round(args.T * args.mask_ratio))
    history = []
    log = []
    running = {"pred": 0.0, "tok": 0.0, "pool": 0.0, "n": 0}
    for step in range(1, args.steps + 1):
        x_cpu, _ = world.sample(args.batch, gen_train)
        x = x_cpu.to(device)
        B, T, P = x.shape
        # random mask: M target tokens per sample, no replacement
        perm = torch.randperm(T, generator=gen_train)[:M]
        mask = torch.zeros(B, T, dtype=torch.bool, device=device)
        mask[:, perm.to(device)] = True
        visible = (~mask).float()

        if args.mode == "ijepa":
            enc_out = encoder(x, visible)         # online, context only
            if args.use_cls:
                ctx_tok = enc_out[:, 1:]
            else:
                ctx_tok = enc_out
            z_pred = predictor(ctx_tok, perm.view(1, -1).expand(B, M).to(device), pos_table)  # (B,M,E)
            with torch.no_grad():
                tgt_all = target_encoder(x)       # full-view target, EMA weights
                tgt_all = tgt_all[:, 1:] if args.use_cls else tgt_all
                tgt = tgt_all[:, perm.to(device), :]  # (B,M,E)
            loss_pred = ((F.normalize(z_pred, dim=-1) - F.normalize(tgt, dim=-1)) ** 2).sum(-1).mean()
            # SIGReg on full-view online tokens + pooled embedding
            full_out = encoder(x)                 # (B,T,E) or (B,1+T,E)
            if args.use_cls:
                full_tok, pool_emb = full_out[:, 1:], full_out[:, 0]
            else:
                full_tok, pool_emb = full_out, full_out.mean(1)
        else:
            # LeJEPA-style: two independently dropped views, predict view-2 embedding from view-1 embedding
            vis1 = (torch.rand(B, T, generator=gen_train) < args.keep).float().to(device)
            vis2 = (torch.rand(B, T, generator=gen_train) < args.keep).float().to(device)
            h1 = encoder(x, vis1); h2 = encoder(x, vis2)
            e1 = h1.mean(1); e2 = h2.mean(1)
            p1 = projector(e1)
            with torch.no_grad():
                e2t = target_encoder(x, vis2).mean(1)
                p2t = projector(e2t)
            loss_pred = F.mse_loss(p1, p2t)
            full_tok = h1                         # (B,T,E) online view-1 token embeddings
            pool_emb = e1                         # (B,E) pooled embedding (probed)
        s_tok = sigreg_loss(full_tok.reshape(-1, emb_dim), num_slices=args.slices)
        s_pool = sigreg_loss(pool_emb, num_slices=args.slices)
        loss = loss_pred + args.lam_tok * s_tok + args.lam_pool * s_pool

        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(params, 5.0)
        opt.step()
        with torch.no_grad():
            for pe, pt in zip(encoder.parameters(), target_encoder.parameters()):
                pt.mul_(args.ema).add_(pe, alpha=1 - args.ema)
            for pe, pt in zip(encoder.buffers(), target_encoder.buffers()):
                pt.copy_(pe)

        running["pred"] += float(loss_pred.item()); running["tok"] += float(s_tok.item()); running["pool"] += float(s_pool.item()); running["n"] += 1
        if step % args.log_every == 0 or step == 1:
            rec = {"step": step, "pred": running["pred"] / running["n"], "sigreg_tok": running["tok"] / running["n"], "sigreg_pool": running["pool"] / running["n"], "elapsed": time.time() - t_start}
            history.append(rec)
            print("[step %5d] pred %.4f sigreg_tok %.4f sigreg_pool %.4f  elapsed %.1fs" % (step, rec["pred"], rec["sigreg_tok"], rec["sigreg_pool"], rec["elapsed"]), flush=True)
            running = {"pred": 0.0, "tok": 0.0, "pool": 0.0, "n": 0}

    t_train = time.time() - t_start

    # ---------------------------------------------------------------- frozen-encoder evaluation
    encoder.eval()
    gen_eval = torch.Generator(device="cpu").manual_seed(args.seed + 99)
    x_tr, z_tr = world.sample(args.probe_train, gen_eval)
    x_te, z_te = world.sample(args.probe_test, gen_eval)

    def probe(name, Ftr, Fte):
        mse, r2, per = ols_metrics(Ftr, z_tr, Fte, z_te)
        print("[probe] %-28s MSE %.4f  R2 %.4f" % (name, mse, r2), flush=True)
        return {"name": name, "mse": mse, "r2": r2, "r2_per_dim": per}

    results = {}
    m_tr, cls_tr, c_tr = encode_reps(encoder, x_tr, device)
    m_te, cls_te, c_te = encode_reps(encoder, x_te, device)
    if cls_tr is not None:
        results["jepa_cls"] = probe("JEPA encoder CLS", cls_tr, cls_te)
    results["jepa_meanpool"] = probe("JEPA encoder mean-pool", m_tr, m_te)
    # JEPA concatenated tokens (T*E dims)
    results["jepa_concat"] = probe("JEPA encoder concat tokens", c_tr, c_te)

    x_tr_flat = x_tr.flatten(1); x_te_flat = x_te.flatten(1)
    results["raw_x"] = probe("raw x OLS (D dims)", x_tr_flat, x_te_flat)

    # PCA-k on raw x
    mu = x_tr_flat.mean(0, keepdim=True)
    Xc = x_tr_flat - mu
    # economical SVD on cpu; D=64 so covariance eig is cheap
    cov = (Xc.T @ Xc) / len(Xc)
    evals, evecs = torch.linalg.eigh(cov)
    order = torch.argsort(evals, descending=True)
    V = evecs[:, order]  # columns are PCs
    for k in (args.d, args.d * 2, 32):
        if k > V.shape[1]:
            continue
        Ptr = Xc @ V[:, :k]; Pte = (x_te_flat - mu) @ V[:, :k]
        results["pca_%d" % k] = probe("PCA %d + OLS" % k, Ptr, Pte)

    # random-representation baseline (same dim as embedding)
    for k in (emb_dim,):
        g = torch.Generator().manual_seed(123)
        Rtr = torch.randn(len(x_tr), k, generator=g); Rte = torch.randn(len(x_te), k, generator=g)
        results["random_%d" % k] = probe("random %d-dim OLS" % k, Rtr, Rte)
    # random nonlinear features baseline (fixed random MLP on raw x -> emb_dim), untrained
    g = torch.Generator().manual_seed(321)
    R1 = torch.randn(world.D, 256, generator=g) / math.sqrt(world.D); b1 = torch.randn(256, generator=g) * 0.1
    R2m = torch.randn(256, emb_dim, generator=g) / 16.0
    rf = lambda X: torch.tanh(X @ R1 + b1) @ R2m
    results["random_features"] = probe("random MLP features", rf(x_tr_flat), rf(x_te_flat))

    # ---- diagnostics on the frozen representation (evidence about collapse / spread)
    def diag(name, F):
        F = F.double()
        Fc = F - F.mean(0, keepdim=True)
        sd = Fc.std(0)
        cov = (Fc.T @ Fc) / len(Fc)
        ev = torch.linalg.eigvalsh(cov).clamp_min(0)
        pr = float((ev.sum() ** 2 / (ev ** 2).sum()).item())  # participation ratio (effective rank)
        out = {"mean_std": float(sd.mean().item()), "std_min": float(sd.min().item()), "std_max": float(sd.max().item()), "effective_rank": pr, "top5_eig": [float(v) for v in ev.flip(0)[:5].cpu()]}
        print("[diag] %-24s mean_std %.4f  eff_rank %.2f" % (name, out["mean_std"], out["effective_rank"]), flush=True)
        return out
    diagnostics = {"jepa_meanpool": diag("mean-pool", m_tr), "jepa_concat": diag("concat tokens", c_tr)}
    if cls_tr is not None:
        diagnostics["jepa_cls"] = diag("CLS", cls_tr)
    # per-token decodability of the target encoder (before mean-pooling)
    with torch.no_grad():
        e_tok_tr = encoder(x_tr[:20000].to(device)); e_tok_te = encoder(x_te[:20000].to(device))
        if args.use_cls:
            e_tok_tr = e_tok_tr[:, 1:]; e_tok_te = e_tok_te[:, 1:]
    e_tok_tr = e_tok_tr.cpu(); e_tok_te = e_tok_te.cpu()
    per_tok = []
    for t in range(args.T):
        mse, r2, _ = ols_metrics(e_tok_tr[:, t], z_tr[:20000], e_tok_te[:, t], z_te[:20000])
        per_tok.append({"token": t, "mse": mse, "r2": r2})
    diagnostics["per_token"] = per_tok
    print("[diag] per-token R2 to z:", [round(v["r2"], 3) for v in per_tok], flush=True)
    # target-encoder vs online-encoder agreement (embedding drift check)
    with torch.no_grad():
        te_m, _, _ = encode_reps(target_encoder, x_te, device)
    diagnostics["target_online_cos_mean"] = float(F.cosine_similarity(te_m, m_te, dim=-1).mean().item())

    t_total = time.time() - t_start
    summary = {
        "args": vars(args),
        "model": {"encoder_params": n_enc, "predictor_params": n_pred, "pos_params": n_pos, "projector_params": n_proj, "total_trainable": n_enc + n_pred + n_pos + n_proj},
        "device": str(device), "cuda": torch.cuda.is_available(), "gpu_name": torch.cuda.get_device_name(0) if torch.cuda.is_available() else None,
        "train_seconds": t_train, "total_seconds": t_total, "history": history, "results": results, "diagnostics": diagnostics,
    }
    print(json.dumps({k: summary[k] for k in ("model", "device", "train_seconds", "total_seconds")}, ensure_ascii=False, indent=1))
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(summary, f, ensure_ascii=False, indent=1)
        print("saved", args.out)


if __name__ == "__main__":
    main()
