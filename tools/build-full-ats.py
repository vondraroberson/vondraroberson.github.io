# Builds a one-column, black-and-white full resume for online applications (ATS friendly).
# Usage: python3 tools/build-full-ats.py OUTDIR && node tools/pdf.js OUTDIR ats
import re, sys, os, importlib.util
out = sys.argv[1]
spec = importlib.util.spec_from_file_location('full', 'tools/build-full-pdf.py')
# Reuse the content parsed from index.html by the two-column builder (it writes full.html as a side effect).
sys.argv = [sys.argv[0], out]
full = importlib.util.module_from_spec(spec); spec.loader.exec_module(full)

CSS = """
@page{size:letter;margin:.5in .6in}
body{margin:0;font:10.4pt/1.35 Calibri,"Source Sans 3",Arial,sans-serif;color:#000}
h1{font:700 20pt Georgia,"Source Serif 4",serif;margin:0}
.title{font-size:12pt;margin-top:2px}
.contact{margin-top:3px;font-size:9.8pt}
h2{font:700 10.5pt Calibri,Arial,sans-serif;text-transform:uppercase;letter-spacing:1px;border-bottom:1px solid #000;padding-bottom:1px;margin:12px 0 4px;break-after:avoid}
p{margin:0}
.row{display:flex;justify-content:space-between;margin-top:7px;break-after:avoid}
.row span{white-space:nowrap}
ul{margin:2px 0 0;padding-left:16px}li{margin:1px 0;break-inside:avoid}
ul.cols{columns:3;column-gap:.25in}
"""
h = [f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>',
     '<h1>Vondra Roberson</h1><div class="title">' + os.environ.get("TITLE", "Payroll and Human Resources Manager") + '</div>',
     '<div class="contact">Houston area, Texas | 713-870-5701 | vpolk76@yahoo.com | linkedin.com/in/vondra-roberson | vondra-roberson.com</div>',
     '<h2>Summary</h2>', f'<p>{full.summary} {full.goal}</p>',
     '<h2>Key skills</h2><ul class="cols">' + ''.join(f'<li>{x}</li>' for x in full.KEY) + '</ul>',
     '<h2>Experience</h2>']
for when, title, co, items in full.jobs:
    h.append(f'<div class="row"><div><b>{title}</b>, {co}</div><span>{when}</span></div><ul>')
    h += [f'<li>{i}</li>' for i in full.lis(items)]
    h.append('</ul>')
h.append('<h2>Earlier experience</h2><p><b>Roles:</b> Payroll Manager, Payroll Accountant, Payroll Analyst, Payroll Processing Analyst, Payroll Coordinator, Payroll Specialist, Personnel Specialist and Revenue Accountant</p>'
         '<p style="margin-top:3px"><b>Companies:</b> Rowan Companies, Amcap Mortgage, Legacy Community Health (led a payroll system conversion), Total Safety, Hewitt Associates, Quanta Services, Atlas Comfort Systems USA and Nabors Corporate Services</p>')
h.append('<h2>Systems</h2><p>' + '; '.join(full.systems) + '</p>')
h.append('<h2>Education and certification</h2><ul>' + ''.join('<li>' + re.sub(r'<br>', ', ', e) + '</li>' for e in full.edu) + '</ul>')
h.append('</body></html>')
open(f'{out}/ats.html', 'w').write('\n'.join(h))
