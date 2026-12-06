// Usage: node tools/pdf.js OUTDIR [full|ats|onecol|color|accent]  (renders hr.html and payroll.html, or full.html)
const {chromium}=require('playwright');
const jobs=process.argv[3]==='full'?[['full','Vondra-Roberson-Resume.pdf']]:process.argv[3]==='ats'?[['ats','Vondra-Roberson-Resume-One-Column.pdf']]:process.argv[3]==='accent'?[['full-accent','Vondra-Roberson-Resume.pdf']]:process.argv[3]==='color'?[['full-color','Vondra-Roberson-Resume-Color.pdf'],['hr-color','Vondra-Roberson-HR-Manager-Resume-Color.pdf'],['payroll-color','Vondra-Roberson-Payroll-Manager-Resume-Color.pdf']]:process.argv[3]==='onecol'?[['hr-onecol','Vondra-Roberson-HR-Manager-Resume-One-Column.pdf'],['payroll-onecol','Vondra-Roberson-Payroll-Manager-Resume-One-Column.pdf']]:[['hr','Vondra-Roberson-HR-Manager-Resume.pdf'],['payroll','Vondra-Roberson-Payroll-Manager-Resume.pdf']];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:816,height:1056}});await p.emulateMedia({media:'print'});
for(const [h,o] of jobs){
await p.goto('file://'+process.argv[2]+'/'+h+'.html',{waitUntil:'networkidle'});await p.waitForFunction(()=>!document.getElementById('m')||window.splitDone);await p.pdf({path:process.argv[2]+'/'+o,preferCSSPageSize:true,printBackground:true});}
await b.close()})()
