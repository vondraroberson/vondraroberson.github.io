// Two-column cover letter (gray side column with name, title and contact; red headings), matching the resume.
// Usage: node tools/cover-letter.js OUT.docx [letter.json]
// letter.json (all optional): {date, manager, company, city, title, greeting, paras:[...], intro, bullets:[...], after:[...]}
// Without a JSON file it writes the general letter with yellow [placeholders].
const fs=require('fs');const L=process.argv[3]?JSON.parse(fs.readFileSync(process.argv[3])):null;
const {Document,Packer,Paragraph,TextRun,BorderStyle,AlignmentType,LevelFormat,Table,TableRow,TableCell,WidthType,ShadingType,HeightRule}=require('docx');
const RED='9B1C1C',F='Calibri',SZ=21,SS=20;
const R=(t,o={})=>new TextRun({text:t,font:F,size:o.size??SZ,bold:o.bold,color:o.color,highlight:o.hl?'yellow':undefined});
const p=(parts,o={})=>new Paragraph({spacing:{after:o.after??170,line:o.line??264},children:parts.map(x=>typeof x==='string'?R(x,o):x)});
const ph=t=>R(t,{hl:true});
const H=(t,first)=>new Paragraph({keepNext:true,spacing:{before:first?0:220,after:80},border:{bottom:{style:BorderStyle.SINGLE,size:8,color:RED,space:1}},children:[new TextRun({text:t.toUpperCase(),bold:true,size:20,color:RED,font:F,characterSpacing:20})]});
const B=(t,ref,size)=>new Paragraph({numbering:{reference:ref,level:0},spacing:{after:size===SS?20:70,line:252},children:[R(t,{size})]});
const edu=e=>new Paragraph({spacing:{after:100,line:252},children:e.split('\n').flatMap((l,i)=>{const b=l.includes('<b>');return [new TextRun({text:l.replace(/<\/?b>/g,''),bold:b,font:F,size:SS,break:i?1:0})]})});
const side=[
 new Paragraph({spacing:{after:60,line:300},children:[new TextRun({text:'Vondra Roberson',size:42,font:'Cambria',bold:true})]}),
 p([(L&&L.title)||'Payroll and Human Resources Manager'],{size:22,after:0}),
 H("Contact"),...['713-870-5701','vpolk76@yahoo.com','linkedin.com/in/vondra-roberson','vondra-roberson.com','Houston area, Texas'].map(t=>p([t],{size:SS,after:30})),
];
const general=[
 p([ph('[Date]')],{after:220}),
 p([ph('[Hiring Manager Name]')],{after:0}),p([ph('[Company Name]')],{after:0}),p([ph('[City, State]')],{after:220}),
 p(['Dear ',ph('[Hiring Manager Name]'),',']),
 p(['I’m excited to apply for the ',ph('[Job Title]'),' position at ',ph('[Company Name]'),'. I’m a payroll and HR leader with over 25 years of experience in full-cycle payroll, human resources and finance, paying 2,500+ employees across the U.S. and Canada. I make payroll accurate, compliant and on time, and I support employees and managers with care.']),
 p(['Most recently, as Payroll Manager at TNT Crane & Rigging, I ran weekly payroll for 1,500+ employees across 7 U.S. entities, always on time, and led a payroll team of three. I managed certified payroll and prevailing wage compliance for 25+ federal and state projects at a time and administered union payroll. Before that, at Maviro, I led HR, benefits and payroll for U.S. and Canadian employees, from recruiting and employee relations to open enrollment, leave and Canadian year-end.']),
 p(['A few results I’m proud of:'],{after:90}),
 B('Led payroll through Department of Labor, FLSA, workers’ compensation and 401(k) audits with no findings or penalties.','cdot'),
 B('Helped cut turnover by more than 25% through better hiring and onboarding, competitive pay and action on exit interview feedback.','cdot'),
 B('Led the ADP Workforce Now conversion for 300+ employees in one month, cutting processing time and vendor fees.','cdot'),
 new Paragraph({spacing:{after:100},children:[]}),
 p(['I document processes that teams can follow and auditors can trust, and I’m comfortable in ADP Workforce Now, Paycom, Workday, Paylocity, Dayforce and UKG, as well as advanced Excel and AI tools.']),
 p(['I’d welcome the chance to talk about how I can help ',ph('[Company Name]'),'. You can see my full resume at vondra-roberson.com, and I can be reached at 713-870-5701. Thank you for your time and consideration.']),
 p(['Sincerely,'],{after:420}),p(['Vondra Roberson'],{after:0})];
const custom=()=>[
 p([L.date||ph('[Date]')],{after:220}),
 ...[L.manager,L.company,L.city].filter(Boolean).map((t,i,a)=>p([t],{after:i===a.length-1?220:0})),
 p([L.greeting||('Dear '+(L.manager||'Hiring Manager')+',')]),
 ...(L.paras||[]).map(t=>p([t])),
 ...(L.bullets&&L.bullets.length?[p([L.intro||'A few results I’m proud of:'],{after:90}),...L.bullets.map(t=>B(t,'cdot')),new Paragraph({spacing:{after:100},children:[]})]:[]),
 ...(L.after||[]).map(t=>p([t])),
 p(['Sincerely,'],{after:420}),p(['Vondra Roberson'],{after:0})];
const main=L?custom():general;
const W=11088,LW=3600,RW=W-LW,PAD=220,none={style:BorderStyle.NONE,size:0,color:'FFFFFF'};
const doc=new Document({creator:'Vondra Roberson',title:'Vondra Roberson Cover Letter',styles:{default:{document:{run:{font:F,size:SZ}}}},
 numbering:{config:[{reference:'cdot',levels:[{level:0,format:LevelFormat.BULLET,text:'•',alignment:AlignmentType.LEFT,style:{run:{color:RED},paragraph:{indent:{left:220,hanging:180}}}}]}]},
 sections:[{properties:{page:{size:{width:12240,height:15840},margin:{top:576,bottom:500,left:576,right:576}}},children:[
  new Table({width:{size:W,type:WidthType.DXA},columnWidths:[LW,RW],borders:{top:none,bottom:none,left:none,right:none,insideHorizontal:none,insideVertical:none},
   rows:[new TableRow({height:{value:14300,rule:HeightRule.ATLEAST},cantSplit:true,children:[
    new TableCell({width:{size:LW,type:WidthType.DXA},shading:{type:ShadingType.CLEAR,color:'auto',fill:'E6E6E6'},margins:{top:PAD+80,bottom:PAD,left:PAD+40,right:PAD},children:side}),
    new TableCell({width:{size:RW,type:WidthType.DXA},margins:{top:PAD+300,bottom:PAD,left:PAD+120,right:PAD},children:main})]})]}),
  new Paragraph({spacing:{before:0,after:0,line:20,lineRule:'exact'},children:[new TextRun({text:'',size:2})]})]}]});
Packer.toBuffer(doc).then(x=>fs.writeFileSync(process.argv[2],x));
