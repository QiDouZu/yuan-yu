#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scan_redrill_tickets.py — 重蒸馏票据扫描器（TICKET/1，只提案、不改状态）

规则 R1「自述已有反例」：status ∈ {blocked, open} 的契约，在 claim / statement /
blocker.detail / scope.domain 里出现「反例 / 已证伪 / 被证伪 / 已撤回」（排除「无反例」「找…反例」这类证伪条件措辞）
→ 出一张候选票：建议人审后走 PLAN §3.E 重蒸馏（收窄声称 / 降级 / 改判 falsified）。
票据只读派生：auto_apply=false, needs_human=true。输出 audit/contract/redrill_tickets.json。
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
DATE = '2026-12-18'
PAT = re.compile(r'反例|已证伪|被证伪|已撤回')

def main():
    data = json.load(open(os.path.join(HERE, 'contracts.json'), encoding='utf-8'))
    tickets = []
    n_open = 0
    for c in data['contracts']:
        if c['status'] not in ('blocked', 'open'): continue
        n_open += 1
        if c.get('ticket_resolution'): continue  # 已由重蒸馏处置（记录在 ticket_resolution）不再出票
        fields = {'claim': c.get('claim', ''), 'statement': c.get('theorem_annotation', {}).get('statement', ''),
                  'blocker.detail': c.get('blocker', {}).get('detail', ''), 'scope.domain': c.get('scope', {}).get('domain', '')}
        hits = []
        for k, v in fields.items():
            for m in PAT.finditer(v):
                pre = v[max(0, m.start() - 6):m.start()]
                if pre.endswith('无') or '找' in pre: continue
                hits.append({'field': k, 'quote': v[max(0, m.start() - 24): m.start() + 20]})
        if hits:
            tickets.append({'ticket_id': 'RT-%s-%02d' % (DATE.replace('-', ''), len(tickets) + 1), 'contract': c['id'],
                            'current_status': c['status'], 'kind': c['kind'], 'rule': 'R1_self_text_has_counterexample',
                            'signal': hits[:4], 'suggested_action': 'HUMAN_REVIEW: 读 self_text 的反例，判断走 重蒸馏（收窄 claim / 降级 / 改判 falsified）',
                            'auto_apply': False, 'needs_human': True})
    out = {'schema': 'TICKET/1', 'date': DATE,
           'note': '重蒸馏票据扫描（只提案，不改 contracts.json）：R1=blocked/open 契约自述里已有反例/已证伪措辞 → 出票待人审。',
           'scanned_non_proven': n_open, 'tickets': tickets, 'count': len(tickets),
           'rules': ['R1_self_text_has_counterexample']}
    with open(os.path.join(HERE, 'redrill_tickets.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(out, f, ensure_ascii=False, indent=1); f.write('\n')
    print('tickets=%d scanned=%d' % (len(tickets), n_open))
    for t in tickets:
        print(' ', t['ticket_id'], t['contract'], t['current_status'], '| quote:', t['signal'][0]['quote'][:90])
    return 0

if __name__ == '__main__':
    sys.exit(main())
