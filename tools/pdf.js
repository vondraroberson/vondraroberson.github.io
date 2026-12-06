const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [h,o] of [['hr','Vondra-Roberson-HR-Manager-Resume.pdf'],['payroll','Vondra-Roberson-Payroll-Manager-Resume.pdf']]){
await p.goto('file://'+process.argv[2]+'/'+h+'.html',{waitUntil:'networkidle'});await p.pdf({path:process.argv[2]+'/'+o,preferCSSPageSize:true,printBackground:true});}
await b.close()})()
