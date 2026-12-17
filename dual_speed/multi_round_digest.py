#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""multi_round_digest.py — 一个问题多轮消化（toy）：快路生成代码 → 沙箱判 → 学生整理失败反馈 → 再问快路（多轮），测首轮 vs 多轮。
诚实：当前教师与学生同为 Qwen2.5-1.5B-Instruct + 当前 qwen_lora.pt（本地没有外部更强教师），所以“教师/学生”只在流程角色上区分。
"""
import os, sys, json, re, time, argparse
BRIDGE_DIR = r'D:\大肥鱼工作区\研究\DSH插件_二次消化_20261215\dsh-meta-matrix'
SANDBOX_DIR = r'D:\大肥鱼工作区\研究\代码沙箱_20261212'
for p in (BRIDGE_DIR, SANDBOX_DIR):
    if p not in sys.path: sys.path.insert(0, p)
import qwen_bridge as qb
import torch
from sandbox.sandbox import Sandbox
import grade as G

def extract_code(text):
    m = re.search(r'```(?:python)?\s*\n(.*?)\n?```', text, re.S)
    code = m.group(1) if m else text
    return code.strip() + '\n'

def gen(model, tok, prompt, max_new=360):
    text = tok.apply_chat_template([{'role': 'user', 'content': prompt}], tokenize=False, add_generation_prompt=True)
    inp = tok(text, return_tensors='pt').to('cuda')
    with torch.no_grad():
        out = model.generate(**inp, max_new_tokens=max_new, do_sample=False, pad_token_id=tok.eos_token_id)
    return tok.decode(out[0][inp['input_ids'].shape[1]:], skip_special_tokens=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--tasks', default='T0001,T0004,T0006,T0007,T0010')
    ap.add_argument('--rounds', type=int, default=3)
    ap.add_argument('--out', default=r'D:\大肥鱼工作区\元语\dual_speed\out_multi_round.json')
    ap.add_argument('--lora', default=r'D:\大肥鱼工作区\蒸馏\dsh-meta-matrix\qwen_lora\qwen_lora.pt')
    a = ap.parse_args()
    t0 = time.time()
    tok = qb.AutoTokenizer.from_pretrained(qb.BASE_MODEL, trust_remote_code=True)
    if tok.pad_token is None: tok.pad_token = tok.eos_token
    model = qb.AutoModelForCausalLM.from_pretrained(qb.BASE_MODEL, dtype=torch.bfloat16, trust_remote_code=True)
    model.to('cuda')
    info = qb.load_model(tok, model, a.lora if os.path.isfile(a.lora) else qb.ARCHIVE_LORA, for_train=False)
    model.eval()
    sb = Sandbox(r'D:\大肥鱼工作区\_tmp_meta\multi_round_sb', timeout=10.0, mem_mb=256)
    tasks_root = os.path.join(SANDBOX_DIR, 'tasks')
    results = []
    for tid in [t.strip() for t in a.tasks.split(',') if t.strip()]:
        tdir = os.path.join(tasks_root, tid); task = G.load(tdir)
        spec = open(os.path.join(tdir, 'spec.md'), encoding='utf-8').read()
        spec_short = spec[:1500]
        prompt = '请根据下面的任务说明写出 Python 函数。只输出代码（用 ```python 代码块），不要解释。\n\n' + spec_short
        rounds = []
        last_code = None; last_status = ''
        for r in range(1, a.rounds + 1):
            if r > 1:
                prompt = ('上一轮你写的代码（沙箱未通过）：\n\n```python\n' + last_code + '\n```\n\n' +
                          '沙箱测试结果：status=' + str(last_status) + '。这段代码没有通过隐藏测试。\n' +
                          '请反思可能的原因（边界条件、参数顺序、返回类型、数值精度等），修正后重新输出完整 Python 代码，只输出代码块。\n\n' +
                          '原任务：\n' + spec_short)
            ans = gen(model, tok, prompt, 360)
            code = extract_code(ans)
            row = G.run_task(sb, tdir, task, code, 'mr%d' % r)
            rounds.append({'round': r, 'ok': bool(row['ok']), 'status': row['status'], 'tests_run': row['tests_run'], 'failures': row['failures'], 'code_head': code[:160], 'answer_chars': len(ans)})
            print(json.dumps({'task': tid, 'round': r, 'ok': bool(row['ok']), 'status': row['status'], 'tests_run': row['tests_run'], 'elapsed_s': round(time.time() - t0, 1)}, ensure_ascii=False), flush=True)
            last_code = code; last_status = row['status']
            if row['ok']: break
        results.append({'task': tid, 'rounds': rounds, 'first_round_ok': rounds[0]['ok'], 'final_ok': rounds[-1]['ok'], 'rounds_used': len(rounds)})
    n = len(results)
    summary = {'n_tasks': n, 'first_round_passed': sum(1 for x in results if x['first_round_ok']), 'final_passed': sum(1 for x in results if x['final_ok']),
               'tasks': results, 'loaded_from': a.lora if os.path.isfile(a.lora) else qb.ARCHIVE_LORA, 'loaded_keys': info.get('loaded_keys'),
               'rounds_max': a.rounds, 'elapsed_s': round(time.time() - t0, 1), 'note': 'teacher==student weights in this run; only the loop (failure digest -> re-ask) is tested; sandbox hidden tests are the verifier'}
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    json.dump(summary, open(a.out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('SUMMARY ' + json.dumps({k: v for k, v in summary.items() if k != 'tasks'}, ensure_ascii=False))

if __name__ == '__main__':
    main()
