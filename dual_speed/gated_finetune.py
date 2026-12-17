#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""gated_finetune.py — 双速结构慢路的“验证门”：从旧 LoRA 继续训练，只有验证损失不劣化超过 tol 才接受，否则回滚。
组装自：Soup 的 eval-gated training 思路 + JKRiver 的原子事务/回滚 + LoRA 续训（Qwen2.5-1.5B-Instruct + 归档 LoRA）。
用法：python gated_finetune.py --train T.jsonl --val V.jsonl --out-dir DIR --steps 4 --tol 0.05
"""
import argparse, json, os, shutil, sys, time, random
HERE = os.path.dirname(os.path.abspath(__file__))
BRIDGE_DIR = r'D:\大肥鱼工作区\研究\DSH插件_二次消化_20261215\dsh-meta-matrix'
if BRIDGE_DIR not in sys.path: sys.path.insert(0, BRIDGE_DIR)
import qwen_bridge as qb
import torch

def eval_loss(model, exs, max_n):
    model.eval(); tot = 0.0; n = 0
    with torch.no_grad():
        for enc, labels, qs in exs[:max_n]:
            inp = {k: v.to('cuda') for k, v in enc.items()}
            loss = model(**inp, labels=labels.to('cuda')).loss
            tot += float(loss.detach().cpu()); n += 1
    model.train()
    return (tot / n) if n else float('nan')

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--train', required=True); ap.add_argument('--val', required=True); ap.add_argument('--out-dir', required=True)
    ap.add_argument('--start-lora', default=''); ap.add_argument('--steps', type=int, default=4); ap.add_argument('--seq', type=int, default=384)
    ap.add_argument('--lr', type=float, default=5e-5); ap.add_argument('--tol', type=float, default=0.05); ap.add_argument('--val-samples', type=int, default=16)
    ap.add_argument('--seed', type=int, default=20261218)
    a = ap.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)
    t0 = time.time()
    start = a.start_lora if a.start_lora and os.path.isfile(a.start_lora) else qb.ARCHIVE_LORA
    tok = qb.AutoTokenizer.from_pretrained(qb.BASE_MODEL, trust_remote_code=True)
    if tok.pad_token is None: tok.pad_token = tok.eos_token
    model = qb.AutoModelForCausalLM.from_pretrained(qb.BASE_MODEL, dtype=torch.bfloat16, trust_remote_code=True)
    model.to('cuda')
    info = qb.load_model(tok, model, start, for_train=True, dropout=0.05)
    val_ex = qb.load_examples(a.val, tok, a.seq)
    tr_ex = qb.load_examples(a.train, tok, a.seq)
    if not val_ex or not tr_ex:
        print(json.dumps({'ok': False, 'error': 'no usable train/val examples', 'n_train': len(tr_ex), 'n_val': len(val_ex)})); return
    pre = eval_loss(model, val_ex, a.val_samples)
    params = [p for p in model.parameters() if p.requires_grad]
    opt = torch.optim.AdamW(params, lr=a.lr, betas=(0.9, 0.95), weight_decay=0.0)
    rng = random.Random(a.seed); losses = []
    print(json.dumps({'event': 'pre_eval', 'val_loss': pre, 'val_examples': min(len(val_ex), a.val_samples), 'train_examples': len(tr_ex), 'loaded_from': start, 'loaded_keys': info.get('loaded_keys')}, ensure_ascii=False), flush=True)
    for step in range(1, a.steps + 1):
        enc, labels, qs = tr_ex[rng.randrange(len(tr_ex))]
        inp = {k: v.to('cuda') for k, v in enc.items()}
        loss = model(**inp, labels=labels.to('cuda')).loss
        loss.backward(); torch.nn.utils.clip_grad_norm_(params, 1.0); opt.step(); opt.zero_grad(set_to_none=True)
        losses.append(float(loss.detach().cpu()))
        print(json.dumps({'event': 'step', 'step': step, 'loss': round(losses[-1], 4), 'elapsed_s': round(time.time() - t0, 1)}, ensure_ascii=False), flush=True)
    post = eval_loss(model, val_ex, a.val_samples)
    accepted = post <= pre + a.tol
    cand = os.path.join(a.out_dir, 'qwen_lora.candidate.pt'); final = os.path.join(a.out_dir, 'qwen_lora.pt'); prev = os.path.join(a.out_dir, 'qwen_lora.prev.pt')
    sd = {k: v.detach().cpu() for k, v in model.state_dict().items() if '.A.' in k or '.B.' in k}
    torch.save(sd, cand)
    reverted = False
    if accepted:
        if os.path.isfile(final):
            shutil.copyfile(final, prev)
        os.replace(cand, final)
    else:
        reverted = True
        # 旧 final 保持不动；候选中保留为 rejected 以便审计
        rej = os.path.join(a.out_dir, 'qwen_lora.rejected.pt')
        if os.path.exists(rej): os.remove(rej)
        os.replace(cand, rej)
    report = {'ok': True, 'gate': 'eval-gate/v1', 'started_from': start, 'steps': a.steps, 'seq': a.seq, 'lr': a.lr, 'tol': a.tol,
              'val_loss_before': pre, 'val_loss_after': post, 'delta': post - pre, 'accepted': bool(accepted), 'reverted': reverted,
              'trainable_params': int(sum(p.numel() for p in params)), 'lora_tensors': len(sd), 'train_losses': losses,
              'n_train_examples': len(tr_ex), 'n_val_examples_evaluated': min(len(val_ex), a.val_samples), 'elapsed_s': round(time.time() - t0, 1),
              'accepted_file': final if accepted else None, 'rolled_back_to': final if not accepted else None, 'note': 'accepted = val_loss_after <= val_loss_before + tol; old qwen_lora.pt kept on reject; prev backup kept on accept'}
    json.dump(report, open(os.path.join(a.out_dir, 'gate_report.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps(report, ensure_ascii=False))

if __name__ == '__main__':
    main()
