import importlib.util, sys, json, re, html, base64
from PIL import Image, ImageDraw
# Usage: python3 tools/word/export.py OUTDIR && node tools/word/make.js OUTDIR  (Word files land in OUTDIR/out)
D=sys.argv[1]
sys.argv=['x',D]
def load(n,p):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
one=load('one','tools/build-resume-pdfs.py'); full=load('full','tools/build-full-pdf.py'); oc=load('oc','tools/build-onecol-pdfs.py')
def c(s): return html.unescape(re.sub(r'<(?!/?b>)[^>]+>','',s.replace('<br>','\n')))
out={}
for k,d in [('hr',one.hr),('payroll',one.payroll)]:
    out[k]=dict(color=d['color'],title=d['title'],site=d['site'],summary=c(d['summary']),core=[c(x) for x in d['core']],systems=[c(x) for x in d['systems']],
      edu=[c(e) for e in d['edu']],jobs=[[c(t),c(co),c(w),[c(i) for i in it]] for t,co,w,it in d['jobs']],earlier=c(d['earlier']),
      skills=[[k2,c(v)] for k2,v in d['skills'] if k2!='Systems'],key=[c(x) for x in d['core']])
out['full']=dict(color='#9b1c1c',side='#8a1818',title='Payroll and Human Resources Manager',site='vondra-roberson.com',summary=c(full.summary),goal=c(full.goal),
  core=[c(x) for x in full.core],systems=full.systems,edu=[c(e) for e in full.edu],key=full.KEY,
  jobs=[[c(t),c(co),c(w),[c(i) for i in full.lis(it)]] for w,t,co,it in full.jobs])
out['hr']['side']=one.hr['side'];out['payroll']['side']=one.payroll['side']
out['roles']=oc.ROLES;out['cos']=oc.COS
open(D+'/data.json','w').write(json.dumps(out,indent=1))
open(D+'/photo.jpg','wb').write(base64.b64decode(full.PHOTO))
im=Image.open(D+'/photo.jpg').convert('RGB');w,h=im.size;s=min(w,h);im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((400,400))
m=Image.new('L',(400,400),0);ImageDraw.Draw(m).ellipse((0,0,399,399),fill=255);im.putalpha(m);im.save(D+'/photo.png')
