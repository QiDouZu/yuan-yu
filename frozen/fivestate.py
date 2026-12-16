# -*- coding: utf-8 -*-
"""FIVE-STATE/1 — 底层重建的单一实现：五态记录 = 唯一构造原语（σ/R_s/A/θ/φ + K1 + payload）。
口径来源：五态桥_20261216/canonical_five_state.json（唯一）。所有 runtime 都应对齐它。"""
import json, hashlib

SIGMA = ('primitive','rule','weight_delta','relation','falsifier','enzyme','record')
THETA = {0:'吸收', 1:'整理', 2:'规则', 3:'原理'}
NS = 'learn'

def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',',':'))

def k1_of(sigma, payload, ns=NS, k=1, ver=1):
    if sigma not in SIGMA: raise ValueError('sigma_not_in_7classes: %r' % (sigma,))
    body = canonical({'ns':ns,'kind':sigma,'payload':payload,'k':k,'ver':ver})
    return 'K1:%s:%s:%s' % (ns, sigma, hashlib.blake2b(body.encode('utf-8'), digest_size=16).hexdigest())

def make(sigma, proposition, falsify, evidence=None, theta=2, phi='', A=0, status='candidate', extra=None, ns=NS):
    """造一条五态记录。falsify 必填（DNA 双链=命题+证伪）；evidence=refs 列表（sha256:…/K1:…）→R_s。"""
    if sigma not in SIGMA: raise ValueError('sigma_not_in_7classes')
    if not proposition or not isinstance(proposition,str): raise ValueError('proposition_required')
    if not falsify: raise ValueError('falsify_required')
    payload = {'proposition': proposition, 'falsify': falsify if isinstance(falsify,list) else [falsify], 'status': status}
    if extra: payload.update(extra)
    k1 = k1_of(sigma, payload, ns=ns)
    rs = [{'src': str(r), 'dst': k1} for r in (evidence or [])]
    return {'k1':k1,'sigma':sigma,'R_s':rs,'A':int(A),'theta':int(theta),'phi':str(phi),'payload':payload}

def validate(rec):
    errs=[]
    if not isinstance(rec,dict): return ['not_dict']
    if rec.get('sigma') not in SIGMA: errs.append('sigma')
    rs=rec.get('R_s');
    if not isinstance(rs,list) or len(rs)<1: errs.append('R_s_empty')
    else:
        for e in rs:
            if not isinstance(e,dict) or not e.get('src') or not e.get('dst'): errs.append('R_s_bad'); break
    if not isinstance(rec.get('A'),int) or rec.get('A',0)<0: errs.append('A')
    if rec.get('theta') not in THETA: errs.append('theta')
    if not isinstance(rec.get('phi'),str): errs.append('phi')
    p=rec.get('payload') or {}
    if not p.get('proposition'): errs.append('proposition')
    if not p.get('falsify'): errs.append('falsify')
    try:
        if k1_of(rec['sigma'],p) != rec.get('k1'): errs.append('k1_mismatch')
    except Exception: errs.append('k1_error')
    return errs

def selftest():
    payload={'proposition':'五态桥命题','falsify':['若两遍不同则错'],'gate':{'name':'g','ok':True,'evidence':'selftest','negative_control':'bad'},'status':'candidate'}
    got=k1_of('rule',payload)
    want='K1:learn:rule:e1b9e55228f7d8b62b1ae3593cec1e74'
    assert got==want, (got,want)
    r=make('rule','五态桥命题',['若两遍不同则错'],evidence=['sha256:'+'a'*64],theta=2,phi='selftest')
    r['payload']['gate']={'name':'g','ok':True,'evidence':'selftest','negative_control':'bad'}
    # note: gate 加入会改变 k1 → 用重算验证 validate 要求 k1 一致
    r['k1']=k1_of('rule',r['payload']); r['R_s']=[{'src':'sha256:'+'a'*64,'dst':r['k1']}]
    e=validate(r)
    assert e==[], e
    print('FIVE-STATE/1 selftest OK; golden', got[:30])
    return got

if __name__=='__main__': selftest()