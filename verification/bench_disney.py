#!/usr/bin/env python3
import json, os, shutil, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from bench_common import run_timed, summarize, tree_stats, write_json
EV=Path('/data/evidence/disney/bench'); EV.mkdir(parents=True,exist_ok=True)
UP=Path('/data/work/disney-os'); NF=Path('/data/work/disney-faithful'); NA=Path('/data/work/disney-agent')
def clean_up():
    shutil.rmtree(UP/'.next',ignore_errors=True); shutil.rmtree(UP/'out',ignore_errors=True)
def clean_nf():
    for p in [NF/'generated', NF/'.nift']:
        if p.exists():
            for x in p.iterdir():
                if x.name in ('config.json','tracked.json'): continue
                if x.is_dir(): shutil.rmtree(x)
                else: x.unlink()
    for nm in ('index.html','policies.html'):
        q=NF/'content'/nm
        if q.exists(): q.unlink()
    for p in (NF/'public').glob('*.html'): p.unlink()
    for p in (NF/'public'/'assets').glob('*'):
        if p.name in ('app.js','app.css'): p.unlink()
    shutil.rmtree(NF/'public'/'data',ignore_errors=True); shutil.rmtree(NF/'public'/'images',ignore_errors=True)
def clean_na():
    for p in [NA/'generated', NA/'.nift']:
        if p.exists():
            for x in p.iterdir():
                if x.name in ('config.json','tracked.json'): continue
                if x.is_dir(): shutil.rmtree(x)
                else: x.unlink()
    for p in (NA/'public').glob('*.html'): p.unlink()
    shutil.rmtree(NA/'public'/'data',ignore_errors=True); shutil.rmtree(NA/'public'/'images',ignore_errors=True)
res={'project':'disney','host':'g6-dedicated-4 4vCPU/8GiB us-sea','date':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())}
# upstream cold and warm builds (frozen data, next build directly)
up_cold=[]; up_warm=[]
for i in range(3):
    clean_up(); r=run_timed('npx next build',UP); up_cold.append(r['seconds'])
    r=run_timed('npx next build',UP); up_warm.append(r['seconds'])
res['upstream']={'cold':summarize(up_cold),'warm_nochange':summarize(up_warm),'output':tree_stats(UP/'out')}
# upstream policy edit cold-ish (touch source + next build) and metadata edit
pol=UP/'app/policies/page.tsx'; orig=pol.read_text()
edit=[]
for i in range(3):
    pol.write_text(orig+'\n// benchmark edit\n'); r=run_timed('npx next build',UP); edit.append(r['seconds'])
pol.write_text(orig)
res['upstream']['policy_edit']=summarize(edit)
# faithful
nf_cold=[]; nf_warm=[]; nf_edit=[]; nf_tpl=[]; nf_meta=[]; nf_target=[]
# warm existing? do cold first
for i in range(5):
    clean_nf(); r=run_timed('npm run build',NF); nf_cold.append(r['seconds'])
    r=run_timed('npm run build',NF); nf_warm.append(r['seconds'])
res['faithful']={'cold':summarize(nf_cold),'warm_nochange':summarize(nf_warm),'output':tree_stats(NF/'public')}
# Nift-only timings warm
nift_no=[]; nift_target=[]
for i in range(5):
    nift_no.append(run_timed('/root/bin/nift build --all',NF)['seconds'])
res['faithful']['nift_nochange']=summarize(nift_no)
# policy edit complete + Nift only
pol=NF/'content/policies.html'
# content is generated from SSR; edit src to be genuine
srcpol=NF/'src/Policies.tsx'; orig=srcpol.read_text()
for i in range(2):
    srcpol.write_text(orig.replace('Open Source Policies','Open Source Policies (benchmark edit)'))
    nf_edit.append(run_timed('npm run build',NF)['seconds'])
srcpol.write_text(orig)
# template edit
tpl=NF/'templates/template.html'; origt=tpl.read_text()
for i in range(3):
    tpl.write_text(origt+'\n<!-- benchmark -->'); nf_tpl.append(run_timed('npm run build',NF)['seconds'])
tpl.write_text(origt)
# metadata edit
md=NF/'data/repositories.json'; d=json.loads(md.read_text()); origd=json.dumps(d)
for i in range(2):
    d[0]['description']=(d[0].get('description') or '')+' benchmark'; md.write_text(json.dumps(d,indent=2)); nf_meta.append(run_timed('npm run build',NF)['seconds']); d=json.loads(origd)
md.write_text(origd)
res['faithful']['policy_edit']=summarize(nf_edit); res['faithful']['template_edit']=summarize(nf_tpl); res['faithful']['metadata_edit']=summarize(nf_meta)
# targeted nift page
for i in range(5):
    nf_target.append(run_timed('/root/bin/nift build policies',NF)['seconds'])
res['faithful']['targeted_policies']=summarize(nf_target)
# agent
na_cold=[]; na_warm=[]; na_edit=[]; na_tpl=[]; na_meta=[]; na_target=[]; na_nav=[]
for i in range(5):
    clean_na(); r=run_timed('npm run build',NA); na_cold.append(r['seconds'])
    r=run_timed('npm run build',NA); na_warm.append(r['seconds'])
res['agent']={'cold':summarize(na_cold),'warm_nochange':summarize(na_warm),'output':tree_stats(NA/'public')}
pol=NA/'content/policies.html'; orig=pol.read_text()
for i in range(5):
    pol.write_text(orig+'\n<!-- benchmark edit -->'); na_edit.append(run_timed('npm run build',NA)['seconds'])
pol.write_text(orig)
tpl=NA/'templates/template.html'; origt=tpl.read_text()
for i in range(5):
    tpl.write_text(origt+'\n<!-- benchmark -->'); na_tpl.append(run_timed('npm run build',NA)['seconds'])
tpl.write_text(origt)
nav=NA/'templates/header.html'; orign=nav.read_text()
for i in range(5):
    nav.write_text(orign.replace('>Home<','>Home <small>bench</small><'))
    na_nav.append(run_timed('npm run build',NA)['seconds'])
nav.write_text(orign)
md=NA/'data/repositories.json'; d=json.loads(md.read_text()); origd=json.dumps(d)
for i in range(5):
    d[0]['description']=(d[0].get('description') or '')+' benchmark'; md.write_text(json.dumps(d,indent=2)); na_meta.append(run_timed('npm run build',NA)['seconds']); d=json.loads(origd)
md.write_text(origd)
for i in range(5):
    na_target.append(run_timed('/root/bin/nift build policies',NA)['seconds'])
res['agent'].update({'policy_edit':summarize(na_edit),'template_edit':summarize(na_tpl),'navigation_edit':summarize(na_nav),'metadata_edit':summarize(na_meta),'targeted_policies':summarize(na_target)})
# initial-route JS
def initial_js(root, page):
    p=root/page; s=p.read_text(errors='replace')
    import re
    srcs=re.findall(r'<script[^>]+src="([^"]+)"',s)
    total=0; details=[]
    for src in srcs:
        if src.startswith(('http:','https:')): continue
        q=root/src.lstrip('/') if src.startswith('/') else (p.parent/src).resolve()
        if q.exists(): total+=q.stat().st_size; details.append([src,q.stat().st_size])
    return {'initial_js_bytes':total,'scripts':details}
res['upstream']['initial_js']=initial_js(UP/'out','index.html')
res['faithful']['initial_js']=initial_js(NF/'public','index.html')
res['agent']['initial_js']=initial_js(NA/'public','index.html')
# restore clean built outputs after benchmark edits
for d in (NF,NA):
    run_timed('npm run build',d)
write_json(EV/'results.json',res)
print(json.dumps({k:{kk:vv for kk,vv in v.items() if kk in ('cold','warm_nochange','policy_edit','template_edit','metadata_edit','navigation_edit','targeted_policies','nift_nochange','initial_js','output')} for k,v in res.items() if isinstance(v,dict) and k not in ('host','date','project')},indent=1))
