# -*- coding: utf-8 -*-
"""reference_classifier v4 — 放弃自动判定，读手工三层口径汇总。

结论：关键词自动分类不可靠（把'精确有理恒等式'误判为区间，如谐振子/SU(3)）。
正确区分 = 手工三层（189 区间类型表 + 底层完整口径）：
  结构精确 = 核心 residual=0（约 40 行，Fraction/符号/严格区间夹逼）
  经验区间 = ln 无理/连续谱/定性/误差界（约 10 行，已夹逼 2.5e-24）
  open = NS 正则性（1 行，外部也 open）
"""
THREE_LAYERS = {
  '结构精确(接完整,约40行)': [
    '相对论 Lorentz 43/43(rel dev 3.42e-16)', 'DFT 785/785', 'Parseval 12/12',
    '卷积 83/83', '谱定理 785/785', 'Green 6/6', 'Maxwell 2.2e-16',
    'SU(2) 13824/13824', 'SU(2)spin 576/576', 'SU(3) 全套', '马尔可夫平稳 精确',
    '谐振子哈密顿 30/30', '能量守恒 240/240', '辛结构 1920/1920',
    '拉格朗日 30/30', 'Legendre 225/225', '作用量 510/510', '变分 180/180',
    'Rydberg 有理式 δE=1/n²−1/m²', '牛顿极限(精度递推减半)', '光速 c=λf(内部c=1)',
  ],
  '经验区间(对齐,约10行,已夹逼2.5e-24)': [
    '热力学熵 S=−Σp ln p(atanh级数夹逼)', '配分函数(ln区间)', 'Shannon/KL/互信息(log2夹逼)',
    '色散(32模式,数值)', '驻波谱(2.6e-15)', 'Kuramoto R(数值,exact版有理区间)',
    '图灵斑图(定性)', '三色觉(定性)', '雷诺数(定性)', 'Born统计(TV 0.0025)',
  ],
  'open(不声称,1行)': ['Navier-Stokes 正则性(Millennium,外部也 open)'],
}
def main():
    for layer, items in THREE_LAYERS.items():
        print('[%s] %d 件' % (layer, len(items)))
        for it in items:
            print('  - %s' % it)
        print()

if __name__ == '__main__':
    main()
