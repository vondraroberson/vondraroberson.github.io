# Builds one-column, black-and-white one-page HR and Payroll resumes for online applications.
# Content comes from tools/build-resume-pdfs.py. Usage: python3 tools/build-onecol-pdfs.py OUTDIR && node tools/pdf.js OUTDIR onecol
import re, sys, importlib.util
out = sys.argv[1]
spec = importlib.util.spec_from_file_location('one', 'tools/build-resume-pdfs.py')
one = importlib.util.module_from_spec(spec); spec.loader.exec_module(one)

ROLES = 'Payroll Manager, Payroll Accountant, Payroll Analyst, Payroll Processing Analyst, Payroll Coordinator, Payroll Specialist, Personnel Specialist and Revenue Accountant'
COS = 'Rowan Companies, Amcap Mortgage, Legacy Community Health (led a payroll system conversion), Total Safety, Hewitt Associates, Quanta Services, Atlas Comfort Systems USA and Nabors Corporate Services'
CSS = """
@page{size:letter;margin:.4in .5in}
body{margin:0;font:FS/1.26 Calibri,"Source Sans 3",Arial,sans-serif;color:#000}
h1{font:700 19pt Georgia,"Source Serif 4",serif;margin:0}
.title{font-size:11.5pt;margin-top:1px}
.contact{margin-top:2px;font-size:9.4pt}
h2{font:700 10pt Calibri,Arial,sans-serif;text-transform:uppercase;letter-spacing:1px;border-bottom:1px solid #000;padding-bottom:1px;margin:7px 0 3px}
p{margin:0}
.row{display:flex;justify-content:space-between;margin-top:5px}
.row span{white-space:nowrap}
ul{margin:1px 0 0;padding-left:15px}li{margin:0}
ul.cols{columns:3;column-gap:.2in}
"""
def page(d, fs):
    h = [f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS.replace("FS", fs)}</style></head><body>',
         f'<h1>Vondra Roberson</h1><div class="title">{d["title"]}</div>',
         f'<div class="contact">Houston area, Texas | 713-870-5701 | vpolk76@yahoo.com | linkedin.com/in/vondra-roberson | {d["site"]}</div>',
         '<h2>Summary</h2>', f'<p>{d["summary"]}</p>',
         '<h2>Key skills</h2><ul class="cols">' + ''.join(f'<li>{x}</li>' for x in d['core']) + '</ul>',
         '<h2>Experience</h2>']
    for t, co, when, items in d['jobs']:
        h.append(f'<div class="row"><div><b>{t}</b>, {co}</div><span>{when}</span></div><ul>')
        h += [f'<li>{i}</li>' for i in items]
        h.append('</ul>')
    h.append('<h2>Earlier experience</h2><p>Payroll Manager, Accountant, Analyst, Coordinator and Specialist roles at Rowan Companies, Amcap Mortgage, Legacy Community Health (led a payroll system conversion), Total Safety, Hewitt Associates, Quanta Services, Atlas Comfort Systems USA and Nabors Corporate Services</p>')
    h.append('<h2>Systems</h2><p>' + '; '.join(d['systems']) + '</p>')
    h.append('<h2>Education and certification</h2><p>' + ' | '.join(re.sub(r'<br>', ', ', e) for e in d['edu']) + '</p>')
    h.append('</body></html>')
    return '\n'.join(h)

fs = sys.argv[2] if len(sys.argv) > 2 else '10.4pt'
open(f'{out}/hr-onecol.html', 'w').write(page(one.hr, fs))
open(f'{out}/payroll-onecol.html', 'w').write(page(one.payroll, fs))
