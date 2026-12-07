import html, sys
# Builds the one-page HR and Payroll resumes.
# Usage: python3 tools/build-resume-pdfs.py OUTDIR && node tools/pdf.js OUTDIR
out = sys.argv[1]

CSS = """
@page{size:letter;margin:0}
*{box-sizing:border-box}
body{margin:0;font:9pt/1.32 "Source Sans 3",Calibri,Arial,sans-serif;color:#000}
.pg{display:grid;grid-template-columns:2.8in 1fr;height:11in}
aside{background:#e6e6e6;padding:.45in .26in .4in .34in}
main{padding:.42in .45in .35in .3in;font-size:10.6pt}main h2{margin-top:13px}
h1{font:600 20pt/1.02 "Source Serif 4",Georgia,serif;margin:0}
.title{font:400 11.5pt/1.2 "Source Serif 4",Georgia,serif;margin-top:5px}
h2{font:700 10pt "Source Sans 3",Arial,sans-serif;text-transform:uppercase;letter-spacing:1.1px;color:var(--c);border-bottom:1.5px solid var(--c);padding-bottom:2px;margin:11px 0 4px}
main h2:first-child{margin-top:0}
aside ul{list-style:none;padding:0;margin:0}aside ul.dots{list-style:disc;padding-left:11px}aside ul.dots li::marker{font-size:7pt;color:var(--c)}aside li{margin:2px 0;font-size:8.6pt}
aside p{margin:2px 0;font-size:8.6pt;overflow-wrap:anywhere}
p{margin:0}
.row{display:flex;justify-content:space-between;align-items:baseline;margin-top:5px;gap:8px}
.row b{font-size:9.8pt}.row span{font-size:8.6pt;white-space:nowrap}
.co{font-style:italic}
main ul{margin:2px 0 0;padding-left:14px}main li{margin:1px 0}
"""

import os
NOPHOTO = os.environ.get('NOPHOTO') == '1'  # set NOPHOTO=1 for color versions without the photo
PHOTO = open('index.html').read().split('src="data:image/jpeg;base64,')[1].split('"')[0]
COLOR_CSS = 'aside{background:var(--side)!important;color:#fff}aside h2{color:#fff!important;border-color:#ffffff99!important}aside ul.dots li::marker{color:#fff!important}aside .title{color:#fff}.photo{display:block;width:1.3in;height:1.3in;border-radius:50%;object-fit:cover;border:3px solid #ffffff66;margin:0 0 10px}main h2{color:var(--c);border-color:var(--c)}'

def page(d, color=False):
    h = ['<!DOCTYPE html><html><head><meta charset="utf-8">',
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Serif+4:wght@400;600&family=Source+Sans+3:wght@400;700&display=swap">',
         f'<style>{CSS}:root{{--c:{d["color"]};--side:{d["side"]}}}' + (COLOR_CSS if color else '') + '</style></head><body><div class="pg"><aside>',
         (f'<img class="photo" src="data:image/jpeg;base64,{PHOTO}" alt="">' if color and not NOPHOTO else '') + '<h1>Vondra Roberson</h1>', f'<div class="title">{d["title"]}</div>',
         '<h2>Contact</h2>', '<p>713-870-5701</p><p>vpolk76@yahoo.com</p><p>linkedin.com/in/vondra-roberson</p>', f'<p>{d["site"]}</p><p>Houston area, Texas</p>',
         '<h2>Core strengths</h2><ul class="dots">' + ''.join(f'<li>{x}</li>' for x in d['core']) + '</ul>',
         '<h2>Systems</h2><ul>' + ''.join(f'<li>{x}</li>' for x in d['systems']) + '</ul>',
         '<h2>Education and certification</h2>' + ''.join(f'<p style="margin-bottom:5px">{e}</p>' for e in d['edu']),
         '</aside><main>', '<h2>Summary</h2>', f'<p>{d["summary"]}</p>', '<h2>Experience</h2>']
    for t, co, when, items in d['jobs']:
        h.append(f'<div class="row"><div><b>{t}</b>, <span class="co">{co}</span></div><span>{when}</span></div><ul>')
        h += [f'<li>{i}</li>' for i in items]
        h.append('</ul>')
    h.append(f'<p style="margin-top:6px"><b>Earlier roles, 1999 to 2018:</b> {d["earlier"]}</p>')
    h.append('<h2>Skills</h2>')
    h += [f'<p style="margin:2px 0"><b>{k}:</b> {v}</p>' for k, v in d['skills'] if k != 'Systems']
    h.append('</main></div></body></html>')
    return '\n'.join(h)

SYS = 'ADP Workforce Now, Paycom, Workday, Paylocity, Dayforce, UKG, Paychex, Oracle, SAP, PeopleSoft'

payroll = dict(
    color='#1d6b3a', side='#1d6b3a', title='Payroll and HRIS Manager', site='vondra-roberson.com/payroll',
    summary='Payroll and HRIS manager with over 25 years in multi-state and Canadian payroll, union payroll, payroll tax and audits, paying 2,500+ employees across 10 entities. HRIS system owner for Paycom, Fleet Cost &amp; Care (FCC), ADP Workforce Now and benefit and retirement platforms, and a hands-on leader who hires, trains and develops payroll staff. Known for on-time, accurate payroll, strong internal controls and clean audits.',
    core=['HRIS system ownership','Payroll team leadership','Union contract administration','Multi-state and Canadian payroll','Certified payroll (Davis-Bacon, WH-347)','Union payroll and fringe reporting','Payroll tax filings (quarterly 941 and SUI, W-2)','FLSA, ACA and SOX compliance','Audits and internal controls','GL reconciliations and accruals','Payroll and HRIS conversions','Garnishments, direct deposit and paycards'],
    systems=['Paylocity, ADP Workforce Now, Paycom, Workday','Fleet Cost &amp; Care (FCC), BenAdmin, Employee Navigator, Manulife John Hancock Retirement','Dayforce, UKG, Paychex','Oracle, SAP, PeopleSoft, SAP Concur','Microsoft 365 (advanced Excel: pivot tables, XLOOKUP) and Google Workspace','AI tools: ChatGPT, Claude, Copilot'],
    skills=[
        ('Payroll', 'Full-cycle multi-state and Canadian payroll; union payroll and fringe reporting; benefit and 401(k) deductions; garnishments; off-cycle and final checks'),
        ('Compliance', 'Certified payroll and prevailing wage (Davis-Bacon, WH-347); payroll tax filings (941, state unemployment, W-2); FLSA; ACA (1094-C, 1095-C); SOX; audits'),
        ('Accounting', 'GL reconciliations, journal entries and accruals; labor budgets, KPIs and leadership reports; advanced Excel (pivot tables, VLOOKUP, XLOOKUP)'),
        ('Systems', SYS + '; SAP Concur; Microsoft 365; Google Workspace; AI tools (ChatGPT, Claude, Copilot)'),
    ],
    jobs=[
        ('Payroll Manager', 'TNT Crane &amp; Rigging', 'Oct 2025 to Dec 2026', [
            'Ran weekly full-cycle payroll for 1,500+ employees across 7 U.S. entities, always on time, and managed a payroll team of three, including hiring, training and performance reviews.',
            'Owned the HRIS as system owner for Paycom and Fleet Cost &amp; Care (FCC): managed user access and permissions, troubleshot and supported users, tested system updates, and kept payroll and HR data accurate for 1,500+ employees.',
            'Managed certified payroll and prevailing wage compliance for 25+ federal and state projects at a time (Davis-Bacon, CHIPS Act, Inflation Reduction Act), and certified WH-347 reports.',
            'Processed numerous union payrolls under multiple bargaining agreements, applying contract wage and fringe terms and filing monthly employer fringe contribution reports.',
            'Led payroll through Department of Labor, FLSA, benefit, workers’ compensation and 401(k) audits with no findings or penalties, and put in controls that cut payroll errors.',
            'Opened state withholding (SITW) and unemployment (SUI) tax accounts in 10+ new states, updated tax rates in all systems each year, and resolved 10+ federal and state tax notices without penalties.',
            'Reconciled payroll to the general ledger each close and reported labor cost and overtime trends, cutting overtime costs.',
        ]),
        ('HR, Benefits and Payroll Manager', 'Maviro, Inc.', 'Nov 2018 to Sep 2025', [
            'Ran weekly, bi-weekly, semi-monthly and monthly payroll for multiple states and Canada, including Canadian year-end (T4s, ROEs, CPP and EI), and managed one employee.',
            'Owned the HRIS and connected platforms as system owner: ADP Workforce Now (payroll and HR), the BenAdmin and Employee Navigator benefit portals (including the move to Employee Navigator), and Manulife John Hancock Retirement (retirement plan); built custom reports and queries, including monthly headcount census reports.',
            'Set up garnishments and direct deposit; reviewed rejected deposit reason codes (closed account, invalid routing or account number), worked with employees and banks to resolve them, and assigned ADP paycards to employees without bank accounts.',
            'Audited benefit deductions against payroll reports and monthly carrier invoices every cycle, so there were no differences.',
            'Answered employment verifications (VOEs), interrogatories and employee payroll questions, keeping sensitive data confidential.',
            'Processed numerous union payrolls; tracked each bargaining agreement to make sure every contract was received, and updated all payroll, HRIS and benefit systems once each renewal was signed off.',
            'Led the ADP Workforce Now HRIS and payroll conversion for 300+ employees in one month, cutting payroll processing time and vendor fees.',
            'Produced ACA forms (1094-C and 1095-C) and resolved state and federal tax notices.',
            'Prepared journal entries, accruals and GL reconciliations, and built labor budgets and leadership reports.',
        ]),
        ('Senior Payroll Analyst (contractor)', 'Mattress Firm', 'Apr 2018 to Nov 2018', [
            'Ran end-to-end Workday payroll on three pay schedules in line with SOX, and wrote test scripts and user training for Workday upgrades.',
        ]),
    ],
    earlier='Payroll Analyst, Rowan Companies; Payroll Specialist / Payroll Manager, Amcap Mortgage; Payroll Accountant, Legacy Community Health (led a payroll system conversion); Payroll Coordinator, Total Safety; Payroll Processing Analyst, Hewitt Associates; Payroll Specialist II at Quanta Services, Atlas Comfort Systems USA and Nabors Corporate Services; Accounts Payable Specialist, Accenture / British Petroleum / Arco.',
    edu=['<b>Certified Payroll Professional (CPP)</b><br>In progress',
         '<b>University of Houston Downtown</b><br>Business Administration coursework, 2018 to 2020'],
)

hr = dict(
    color='#1b4a8a', side='#1b4a8a', title='Human Resources Manager', site='vondra-roberson.com/hr',
    summary='HR and benefits manager who has led recruiting, employee relations, benefits, leave and HR policy for multi-state U.S. and Canadian workforces, supporting 2,500+ employees across 10 entities. Helped cut turnover by more than 25%.',
    core=['Employee relations and investigations','Talent acquisition and onboarding','Retention, engagement and HR metrics','Performance management and succession','Benefits, leave, ADA and COBRA','Policy development and handbooks','Compensation and pay ranges','FLSA, EEO-1, Title VII and EEOC','OSHA recordkeeping and audits'],
    systems=['HRIS: ADP Workforce Now, Paycom, Workday, Paylocity, Dayforce, UKG','Indeed and LinkedIn Recruiter','Microsoft 365 and Google Workspace','DocuSign and Adobe Acrobat','AI tools: ChatGPT, Claude, Copilot'],
    skills=[
        ('Employee relations', 'Conflict resolution, confidential investigations, performance management, discipline and terminations, labor relations, manager coaching'),
        ('Talent', 'Talent acquisition and onboarding, retention and engagement, succession planning, training and development, HR metrics and KPIs'),
        ('Benefits and leave', 'Open enrollment, carriers and brokers, FMLA and state leave, ADA accommodations, COBRA, disability and workers’ compensation'),
        ('Policy and compliance', 'Handbooks and policy development, pay ranges, job descriptions; FLSA, ACA, I-9 and E-Verify, EEO-1, Title VII and EEOC charges, OSHA recordkeeping'),
        ('Systems', 'HRIS: ' + SYS + '; Indeed and LinkedIn Recruiter; Microsoft 365; Google Workspace; DocuSign; AI tools (ChatGPT, Claude, Copilot)'),
    ],
    jobs=[
        ('Payroll Manager', 'TNT Crane &amp; Rigging', 'Oct 2025 to Dec 2026', [
            'Served as the contact for benefits carriers and brokers, and handled leave, ADA accommodation and COBRA cases across states.',
            'Integrated employees from acquired businesses, refreshing HR policies, pay ranges and job descriptions to match.',
            'Applied bargaining agreement terms for union employees and worked through labor relations issues.',
            'Owned ACA filings, and worked Department of Labor, FLSA, workers’ compensation and 401(k) audits with no findings or penalties.',
        ]),
        ('HR, Benefits and Payroll Manager', 'Maviro, Inc.', 'Nov 2018 to Sep 2025', [
            'Led recruiting, employee relations, talent management, training and benefits, helping cut turnover by more than 25% through better hiring and onboarding, competitive pay and action on exit interview feedback.',
            'Managed sourcing and onboarding, hiring 25+ employees a year, and served as the main contact for candidates.',
            'Handled performance plans, discipline, terminations, claims and investigations, and conducted exit interviews.',
            'Wrote the employee handbook and HR policies, and built pay ranges from market salary data along with job descriptions.',
            'Ran open enrollment for 150+ employees, reconciled carrier invoices, and worked with brokers to hold down premium increases.',
            'Administered FMLA and state leave, ADA accommodations (10+ cases a year), COBRA, disability and workers’ compensation claims.',
        ]),
        ('Senior Payroll Analyst (contractor)', 'Mattress Firm', 'Apr 2018 to Nov 2018', [
            'Supported leave, ADA and COBRA administration, and wrote user training for Workday upgrades.',
        ]),
    ],
    earlier='Payroll and personnel roles at Rowan Companies, Amcap Mortgage (administered leave and COBRA), Legacy Community Health, Total Safety, Hewitt Associates, Quanta Services, Atlas Comfort Systems USA, Nabors Corporate Services and Accenture / British Petroleum / Arco.',
    edu=['<b>SHRM-CP</b><br>In progress',
         '<b>Rice University</b><br>Certificate of Achievement, HR Management (SHRM)',
         '<b>University of Houston Downtown</b><br>Business Administration coursework, 2018 to 2020'],
)

open(f'{out}/payroll.html', 'w').write(page(payroll))
open(f'{out}/hr.html', 'w').write(page(hr))
open(f'{out}/payroll-color.html', 'w').write(page(payroll, True))
open(f'{out}/hr-color.html', 'w').write(page(hr, True))
