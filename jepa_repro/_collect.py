import json,glob,os,sys
sys.stdout.reconfigure(encoding='utf-8')
os.chdir(r'D:\大肥鱼工作区\元语\jepa_repro')
for fn in sorted(glob.glob('run_*.json')):
    d=json.load(open(fn,encoding='utf-8'))
    a=d['args']; m=d['model']
    r=d['results']
    print(fn, 'mode',a.get('mode','?'),'emb',a['emb_dim'],'w',a['w_scale'],'steps',a['steps'],'lam',a['lam_tok'],a['lam_pool'],'use_cls',a.get('use_cls'),'keep',a.get('keep'))
    print('  params', m['total_trainable'], 'train_s %.1f'%d['train_seconds'], 'total_s %.1f'%d['total_seconds'])
    for k,v in r.items(): print('   %-16s MSE %.4f R2 %.4f'%(k,v['mse'],v['r2']))
    dg=d.get('diagnostics',{})
    if dg: print('   effrank meanpool %.2f concat %.2f | std meanpool %.3f'%(dg['jepa_meanpool']['effective_rank'],dg['jepa_concat']['effective_rank'],dg['jepa_meanpool']['mean_std']))
