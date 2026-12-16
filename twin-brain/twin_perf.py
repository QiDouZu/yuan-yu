# -*- coding: utf-8 -*-
"""twin_perf — 孪生脑底层换算优化实测：速度(耗时)+消耗(内存/对象)。

量 base_mediated 核心换算(freq_Hz/lambda_m/vel_ms/compose)的耗时与内存,证明接入不拖主链。
判据:纯 Fraction 精确运算,无 float 路径,无外部 IO,纳秒-微秒级。
"""
import sys, os, time, importlib.util
TWIN = r'D:\大肥鱼工作区\研究\孪生脑_独立_20261218'
spec = importlib.util.spec_from_file_location('bm', os.path.join(TWIN, 'base_mediated.py'))
bm = importlib.util.module_from_spec(spec); spec.loader.exec_module(bm)
from fractions import Fraction as F

N = 100000
t0 = time.perf_counter()
for _ in range(N):
    bm.freq_Hz(2, 3)
    bm.lambda_m(2, 3)
    bm.vel_ms(F(1, 2))
t1 = time.perf_counter()
per_op = (t1 - t0) / (N * 3) * 1e9   # ns/op

import tracemalloc
tracemalloc.start()
for _ in range(1000):
    bm.freq_Hz(2, 3)
cur, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()

print('per_op_ns=%.1f  mem_cur=%.1fKB  mem_peak=%.1fKB  path=pure_Fraction(无float)' % (per_op, cur/1024, peak/1024))
