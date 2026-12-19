# Instructions for Claude

This is Vondra Roberson's personal resume website (GitHub Pages, served from `main`).

## Publishing changes

When I ask for a change, make it live on the site right away. Don't wait for me to
approve a pull request:

1. Make the change on your working branch and preview it.
2. Push the branch, open a pull request into `main`, and merge it yourself.
3. Tell me in plain language what changed. Don't ask me to review or merge anything.

## Saving tokens

I want to keep token use low:

- Keep replies short and in plain language.
- Don't make PDFs or Word documents unless I ask. When I'm done with changes, I'll tell you.
- For small text changes, skip screenshots and previews. Only check how the page looks after layout or design changes.
- Batch related changes into one publish.
- My phone number is on the website behind a "Show phone" button (not written plainly in the page, to limit spam), and it also goes in PDFs and Word files.

## Where we left off (December 2026)

- The website (index.html) is complete and up to date. It is the source of truth for resume content.
- Two focused versions also exist: payroll/index.html (Payroll Manager, green) and hr/index.html (HR Manager, blue). The main page is red. They are separate copies of index.html with selected content.
- Full 2-page PDF (gray side column, red headings) is on the main page behind a Download resume button: Vondra-Roberson-Resume.pdf (built by tools/build-full-pdf.py OUTDIR accent, then node tools/pdf.js OUTDIR accent).
- One-page PDFs are on the HR and Payroll pages behind a Download resume button: hr/Vondra-Roberson-HR-Manager-Resume.pdf (side-column layout, blue) and payroll/Vondra-Roberson-Payroll-Manager-Resume.pdf (per Vondra in December 2026, this is the full 2-page one-column black-and-white resume, title "Payroll Manager": build with TITLE="Payroll Manager" python3 tools/build-full-ats.py OUTDIR, then node tools/pdf.js OUTDIR ats, and copy Vondra-Roberson-Resume-One-Column.pdf there). The Payroll page title is "Payroll Manager" (the main-page button stays "Payroll Manager"); its content was set back to the version before the HRIS changes, then (per Vondra, December 2026) HRIS system ownership was added back on all three pages: Paycom and Fleet Cost & Care (FCC) at TNT; ADP Workforce Now, BenAdmin and Employee Navigator, and Manulife John Hancock Retirement at Maviro. Other earlier HRIS-version items (hiring staff, union contract administration, direct deposit and paycards) stay off. The Payroll page also prints in black and white without the photo. Their content lives in tools/build-resume-pdfs.py (run it, then node tools/pdf.js on the output folder). When resume content changes, update that script and rebuild both PDFs so they match the pages.
- Whenever I ask for any update (content, wording, layout or style), make it on all three pages, unless I say it is for one page only. Keep each page's own color and focus. If a change only fits one focus (HR or payroll), use judgment and tell me how it was handled.
- Resume files (PDF and Word) were all made in December 2026. Make new ones only when I ask, and use the phone number from the website's Show phone button. All versions exist for Full, HR and Payroll: two-column color with photo, two-column color without photo, two-column gray (colored headings), and one-column black and white. Full is 2 pages; HR and Payroll are 1 page each.
  - PDFs: tools/build-resume-pdfs.py (HR, Payroll), tools/build-full-pdf.py (full; modes color or accent; NOPHOTO=1 drops the photo), tools/build-onecol-pdfs.py and tools/build-full-ats.py (one column), then node tools/pdf.js OUTDIR [mode].
  - Word: python3 tools/word/export.py OUTDIR && node tools/word/make.js OUTDIR (all 12 Word files land in OUTDIR/out).
- LinkedIn: a checklist doc of LinkedIn changes to match the website was made in December 2026 (Claude Docs, "LinkedIn Updates to Match My Resume Website").
- Cover letters (job applications): when I ask for help writing a cover letter and haven't pasted them yet, remind me to copy and paste both the job description and the company information (for example, the company's About page) before you write anything. Once I paste them, also: (1) recommend which resume to send (full, HR or Payroll; color, gray or one-column; PDF or Word) and why, and ask me to confirm; (2) compare the job description to my resume, and ask me about any skills or keywords it asks for that my resume is missing, so we can decide together whether to tailor the resume for that job. Never add anything I haven't confirmed is true. Also ask me where I found the job and how I'll apply (for example LinkedIn Easy Apply, Indeed, a company careers site such as Workday, iCIMS, Taleo or Greenhouse, a recruiter, email, or in person), and use that to advise which format to send: one-column black and white for online applications and applicant tracking systems (they read one column most reliably); two-column color without photo for recruiters, email or networking; color with photo only when a person will see it directly and a photo is fitting (in person or a direct contact), never for online applications. Explain the reason in plain words. The approved template is tools/cover-letter.js (Word, one page, two columns: gray side column with only name, title and contact; red headings; 10pt side text). `node tools/cover-letter.js OUT.docx` writes the general letter with yellow placeholders. When I paste a job description and company information, write a letter specific to that job and company using facts from index.html only, put it in a JSON file (date, manager, company, city, paras, bullets, after), run `node tools/cover-letter.js OUT.docx letter.json`, check it stays one page, and send me the Word file. Name it Vondra-Roberson-Cover-Letter-[Company].docx.
  - When I answer yes to a skill or experience question because of a job description (only yes answers count), add it to the cover letter and the resume I send for that job. Then ask me whether to also add it to the website. Only if I say yes: add it to all three pages (where it fits each focus) and tools/build-resume-pdfs.py, rebuild the PDFs on the site, and publish. If I say no, make a one-time resume copy for that job only and leave the website alone.
  - Order of questions when I find a job: 1) paste the job description, 2) paste the company information, 3) where I found the job and how I'll apply, 4) the hiring manager's name (else "Dear Hiring Manager"), 5) questions about any skills or keywords the job asks for that my resume doesn't show. Then: recommend a resume and format with the reason, ask whether to tailor the resume, and write the cover letter as a one-page Word file.
- Optional ideas I haven't decided on: a domain email address.
