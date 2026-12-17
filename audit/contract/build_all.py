#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_all.py — 透明框架 v0 一键重建（P1→P4）

顺序（有依赖，别乱）：
  1. build_corpus_layer.py   annotations → contracts.json (CONTRACT/3) + 覆盖矩阵
  2. build_coupling.py       coupling/*.json → 契约 coupling_refs
  3. build_criteria.py       proven 32 → criteria.json + 判据卡索引
  4. build_framework.py      → framework.json
  5. validate_contracts.py   → 契约校验
  6. validate_framework.py   → 框架/判据指回校验
用法： python audit/contract/build_all.py
"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
steps = ['build_corpus_layer.py', 'build_experiment_registry.py', 'build_coupling.py', 'build_criteria.py', 'build_framework.py', 'build_shape_index.py', 'build_references.py', 'build_reasoning.py', 'build_authority_registry.py', 'build_authority_forms.py', 'build_explanations.py', 'build_derivation_records.py', 'build_derivation_md.py', 'scan_redrill_tickets.py', 'propose_couplings.py', 'validate_contracts.py', 'validate_framework.py', 'validate_references.py', 'validate_reasoning.py', 'validate_authorities.py', 'validate_authority_forms.py', 'validate_experiment.py', 'validate_explanations.py', 'validate_proposals.py', 'validate_derivations.py']
rc = 0
for s in steps:
    print('==== ' + s + ' ====')
    p = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(HERE, s)])
    if p.returncode != 0:
        print('FAILED at ' + s + ' (exit %d)' % p.returncode); rc = p.returncode; break
print('BUILD_ALL', 'PASS' if rc == 0 else 'FAIL')
sys.exit(rc)
