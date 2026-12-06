# Builds the full (combined) resume as a black, white and gray PDF, reading content from index.html.
# Usage: python3 tools/build-full-pdf.py OUTDIR && node tools/pdf.js OUTDIR full
import re, sys, html as H
out = sys.argv[1]
COLOR = len(sys.argv) > 2 and sys.argv[2] == 'color'
ACCENT = len(sys.argv) > 2 and sys.argv[2] == 'accent'  # gray column, red headings, no photo
import os
NOPHOTO = os.environ.get('NOPHOTO') == '1'  # set NOPHOTO=1 for color versions without the photo
PHOTO = open('index.html').read().split('src="data:image/jpeg;base64,')[1].split('"')[0]
src = open('index.html').read()

def grab(pat, s=src, flags=re.S):
    return re.findall(pat, s, flags)

def lis(block):
    return grab(r'<li>(.*?)</li>', block)

core = lis(re.search(r'<ul class="core">(.*?)</ul>', src, re.S).group(1))
# Grouped by hand to fit the side column; keep in step with the Systems list in index.html.
systems = ['ADP Workforce Now, Paycom, Workday','Paylocity, Dayforce, UKG, Paychex','Oracle, SAP, PeopleSoft, SAP Concur','Adobe Acrobat, DocuSign and Zoom','Indeed and LinkedIn Recruiter','Microsoft 365 (Excel advanced, Teams, SharePoint)','Google Workspace','AI tools: ChatGPT, Claude, Copilot','HRIS administration and configuration']
summary = re.search(r'<p class="summary">(.*?)</p>', src, re.S).group(1)
goal = re.search(r'<p class="goal">(.*?)</p>', src, re.S).group(1)
edu = grab(r'<p class="edu"[^>]*>(.*?)</p>')
jobs = grab(r'<li><p class="when">(.*?)</p><div><h3>(.*?)</h3><p class="co">(.*?)</p><ul>(.*?)</ul></div></li>')
earlier = grab(r'<tr><td>(.*?)</td><td><b>(.*?)</b><br>(.*?)(?:<br><span class="ex">(.*?)</span>)?</td></tr>')
skills = grab(r'<div class="skg"><h3>(.*?)</h3><ul>(.*?)</ul></div>')

CSS = """
@page{size:letter;margin:0}
*{box-sizing:border-box}
body{margin:0;font:10.4pt/1.34 "Source Sans 3",Calibri,Arial,sans-serif;color:#000}
.s1,.s2{display:grid;grid-template-columns:2.8in 1fr;height:11in;overflow:hidden}.s2{height:auto;min-height:11in;overflow:visible}.s1{break-after:page}
#a2 h3{font:700 9.4pt 'Source Sans 3',Arial,sans-serif;margin:12px 0 2px}#a2 p{line-height:1.38}#a2 ul{list-style:disc;padding-left:11px}#a2 li::marker{font-size:7pt}
aside{background:#e6e6e6;padding:.45in .26in .3in .34in}
#m{padding:.42in .5in .45in .3in}
h1{font:600 21pt/1.02 "Source Serif 4",Georgia,serif;margin:0}
.title{font:400 11.5pt/1.2 "Source Serif 4",Georgia,serif;margin-top:5px}
h2{font:700 10pt "Source Sans 3",Arial,sans-serif;text-transform:uppercase;letter-spacing:1.1px;border-bottom:1.5px solid #000;padding-bottom:2px;margin:13px 0 5px;break-after:avoid}
main h2:first-child{margin-top:0}
aside ul{list-style:none;padding:0;margin:0}aside li{margin:2px 0;font-size:8.8pt}
aside ul.dots{list-style:disc;padding-left:11px}aside ul.dots li::marker{font-size:7pt}
aside p{margin:2px 0;font-size:8.8pt}
p{margin:0}
.row{display:flex;justify-content:space-between;align-items:baseline;margin-top:7px;gap:8px;break-after:avoid}
main>.job:first-child>.row,main>.job:first-child{margin-top:0}
.row b{font-size:10.6pt}.row span{font-size:9pt;white-space:nowrap}
.co{font-style:italic}
main ul{margin:2px 0 0;padding-left:15px}main li{margin:1px 0;break-inside:avoid}
.goal{margin-top:4px;font-style:italic}
table{border-collapse:collapse;width:100%;font-size:9.6pt;margin-top:4px}td{padding:1px 0;vertical-align:top}td:first-child{width:1in;white-space:nowrap}
.sk p{margin:3px 0}
ul.key{columns:2;column-gap:.3in;margin-top:4px}ul.key li{break-inside:avoid}
#m2{padding:.45in .5in .3in .3in}
"""

SPLIT = """<script>
document.fonts.ready.then(()=>{
 const m=document.getElementById('m');let i=0;
 const sel='h2,.row,li,.summary,.goal,tr,.sk p';
 const units=[...m.querySelectorAll(sel)];units.forEach(u=>u.dataset.i=i++);
 const limit=m.getBoundingClientRect().top+11*96-0.45*96;
 let k=units.findIndex(u=>u.getBoundingClientRect().bottom>limit);
 if(k<0){window.splitDone=true;document.querySelector('.s1').style.breakAfter='auto';return}
 while(k>0&&units[k-1].matches('h2,.row'))k--;
 const m2=m.cloneNode(true);m2.id='m2';
 m.querySelectorAll('[data-i]').forEach(u=>{if(+u.dataset.i>=k)u.remove()});
 m2.querySelectorAll('[data-i]').forEach(u=>{if(+u.dataset.i<k)u.remove()});
 for(const r of [m,m2]){for(const sel of ['ul','tbody','table','.sk','.job']){r.querySelectorAll(sel).forEach(e=>{if(!e.querySelector('[data-i]'))e.remove()})}}
 const a2=document.getElementById('a2');a2.hidden=false;const s2=document.createElement('div');s2.className='s2';s2.append(a2,m2);document.body.appendChild(s2);window.splitDone=true;
});
</script>"""

h = ['<!DOCTYPE html><html><head><meta charset="utf-8">',
     '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Serif+4:wght@400;600&family=Source+Sans+3:wght@400;700&display=swap">',
     f'<style>{CSS}' + ('h2{color:#9b1c1c;border-color:#9b1c1c}ul.dots li::marker{color:#9b1c1c}' if ACCENT else '') + (':root{--side:#8a1818;--c:#9b1c1c}' + 'aside{background:var(--side)!important;color:#fff}aside h2{color:#fff!important;border-color:#ffffff99!important}aside ul.dots li::marker{color:#fff!important}aside .title{color:#fff}.photo{display:block;width:1.3in;height:1.3in;border-radius:50%;object-fit:cover;border:3px solid #ffffff66;margin:0 0 10px}main h2{color:var(--c);border-color:var(--c)}' if COLOR else '') + '</style></head><body><div class="s1"><aside>' + (f'<img class="photo" src="data:image/jpeg;base64,{PHOTO}" alt="">' if COLOR and not NOPHOTO else ''),
     '<h1>Vondra Roberson</h1><div class="title">Payroll and Human Resources Manager</div>',
     '<h2>Contact</h2><p>713-870-5701</p><p>vpolk76@yahoo.com</p><p>linkedin.com/in/vondra-roberson</p><p>vondra-roberson.com</p><p>Houston area, Texas</p>',
     '<h2>Core strengths</h2><ul class="dots">' + ''.join(f'<li>{x}</li>' for x in core) + '</ul>',
     '<h2>Systems</h2><ul class="dots">' + ''.join(f'<li>{x}</li>' for x in systems) + '</ul>',
     '<h2>Education and certification</h2>' + ''.join(f'<p style="margin-bottom:6px">{e}</p>' for e in edu),
     '</aside><main id="m">',
     '<h2>Summary</h2>', f'<p class="summary">{summary}</p>', f'<p class="goal">{goal}</p>',
     '<h2>Experience</h2>']
for when, title, co, items in jobs:
    h.append(f'<div class="job"><div class="row"><div><b>{title}</b>, <span class="co">{co}</span></div><span>{when}</span></div><ul>')
    h += [f'<li>{i}</li>' for i in lis(items)]
    h.append('</ul></div>')
KEY = ['Multi-state and Canadian payroll','Certified payroll and prevailing wage','Payroll tax filings (941, SUI, W-2)','Union payroll and fringe reporting','GL reconciliations and accruals','Audits and internal controls','FLSA, ACA and SOX compliance','Employee relations and investigations','Talent acquisition and onboarding','Benefits, leave, ADA and COBRA','Policy development and handbooks','Compensation and pay ranges','HR metrics and KPIs','Advanced Excel (pivot tables, XLOOKUP)','Team leadership and training']

h.append('<h2>Earlier experience</h2><p class="summary"><b>Roles:</b> Payroll Manager, Payroll Accountant, Payroll Analyst, Payroll Processing Analyst, Payroll Coordinator, Payroll Specialist, Personnel Specialist and Revenue Accountant</p><p class="summary" style="margin-top:3px"><b>Companies:</b> Rowan Companies, Amcap Mortgage, Legacy Community Health (led a payroll system conversion), Total Safety, Hewitt Associates, Quanta Services, Atlas Comfort Systems USA and Nabors Corporate Services</p>')
h.append('</main></div>')
h.append('<aside id="a2" hidden><h2 style="margin-top:0">Key skills</h2><ul class="dots">' + ''.join(f'<li>{x}</li>' for x in KEY) + '</ul></aside>')
h.append(SPLIT + '</body></html>')
open(f'{out}/full' + ('-color' if COLOR else '-accent' if ACCENT else '') + '.html', 'w').write('\n'.join(h))
