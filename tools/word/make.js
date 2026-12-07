// Word versions of all resumes. Run tools/word/export.py OUTDIR first, then: node tools/word/make.js OUTDIR
const fs=require('fs');const D=process.argv[2];const d=JSON.parse(fs.readFileSync(D+'/data.json'));
const {Document,Packer,Paragraph,TextRun,Table,TableRow,TableCell,WidthType,ShadingType,BorderStyle,ImageRun,TabStopType,LevelFormat,AlignmentType,VerticalAlign}=require('docx');
const MARK={};const PHOTO=fs.readFileSync(D+'/photo.png');const F='Calibri';
const hex=c=>c.replace('#','').toUpperCase();
function runs(t,o={}){ // t may hold <b> and \n
  const out=[];t.split('\n').forEach((line,li)=>{line.split(/(<b>.*?<\/b>)/).forEach((seg,si)=>{if(!seg)return;const b=seg.startsWith('<b>');
    out.push(new TextRun({text:seg.replace(/<\/?b>/g,''),bold:b||o.bold,italics:o.italics,size:o.size,color:o.color,font:F,break:(li>0&&out.length&&si<=1&&!out._br)?1:0}));});out._br=false;});return out;}
function build(key,mode){ // mode: color, nophoto, gray, onecol
  const x=d[key];const C=hex(x.color),S=hex(x.side||x.color);const color=mode==='color'||mode==='nophoto';
  const sideTxt=color?'FFFFFF':'000000';const sideH=color?'FFFFFF':C;const mainH=mode==='onecol'?'000000':C;
  const tight=key==='payroll'&&mode==='onecol';const SZ=key==='full'?20:(tight?18:19), SS=17; // half-points
  const W=11088,LW=3888,RW=W-LW,PAD=200;
  const H=(t,c,first,pb)=>new Paragraph({keepNext:true,pageBreakBefore:!!pb,spacing:{before:first?0:(tight?130:200),after:tight?50:80},border:{bottom:{style:BorderStyle.SINGLE,size:8,color:c,space:1}},children:[new TextRun({text:t.toUpperCase(),bold:true,size:20,color:c,font:F,characterSpacing:20})]});
  const P=(t,o={})=>new Paragraph({spacing:{after:o.after??(tight?20:30),line:o.line??(tight?240:252)},children:runs(t,o)});
  const B=(t,ref,o={})=>new Paragraph({numbering:{reference:ref,level:0},spacing:{after:o.after??(tight?10:20),line:o.line??(tight?240:252)},children:runs(t,o)});
  const jobRow=(t,co,w,tab)=>new Paragraph({keepNext:true,spacing:{before:tight?100:140,after:30},tabStops:[{type:TabStopType.RIGHT,position:tab}],children:[new TextRun({text:t,bold:true,size:SZ+1,font:F}),new TextRun({text:', ',size:SZ,font:F}),new TextRun({text:co,italics:true,size:SZ,font:F}),new TextRun({text:'\t'+w,size:SZ-1,font:F})]});
  const site=x.site, phone='713-870-5701', mail='vpolk76@yahoo.com', li='linkedin.com/in/vondra-roberson';
  const main=[];const tab=(mode==='onecol'?W:RW-2*PAD)-10;
  // main column content
  const jobs=()=>{main.push(H('Experience',mainH));x.jobs.forEach(([t,co,w,it])=>{main.push(jobRow(t,co,w,tab));it.forEach(i=>{if(key==='full'&&mode!=='onecol'&&i.startsWith('Processed weekly, bi-weekly'))main.push(MARK);main.push(B(i,'dot',{size:SZ}))});});};
  const earlierNew=()=>{main.push(H('Earlier experience',mainH));if(tight){main.push(P('Payroll Manager, Accountant, Analyst, Coordinator and Specialist roles at '+d.cos,{size:SZ}));return;}main.push(P('<b>Roles:</b> '+d.roles,{size:SZ,after:60}));main.push(P('<b>Companies:</b> '+d.cos,{size:SZ}));};
  if(mode==='onecol'){
    main.push(new Paragraph({spacing:{after:0},children:[new TextRun({text:'Vondra Roberson',size:44,font:'Cambria',bold:true})]}));
    main.push(P(x.title,{size:24}));
    main.push(new Paragraph({spacing:{after:60},children:[new TextRun({text:['Houston area, Texas',phone,mail,li,site].join('  |  '),size:SZ-1,font:F})]}));
    main.push(H('Summary',mainH,true));main.push(P(x.summary+(x.goal?' '+x.goal:''),{size:SZ}));
    main.push(H('Key skills',mainH));
    const k=x.key,n=Math.ceil(k.length/3),cw=Math.floor(W/3);
    main.push(new Table({width:{size:W,type:WidthType.DXA},columnWidths:[cw,cw,W-2*cw],borders:{top:{style:BorderStyle.NONE},bottom:{style:BorderStyle.NONE},left:{style:BorderStyle.NONE},right:{style:BorderStyle.NONE},insideHorizontal:{style:BorderStyle.NONE},insideVertical:{style:BorderStyle.NONE}},
      rows:[new TableRow({children:[0,1,2].map(i=>new TableCell({width:{size:i<2?cw:W-2*cw,type:WidthType.DXA},margins:{left:0,right:80},children:k.slice(i*n,i*n+n).map(t=>B(t,'dot',{size:SZ}))}))})]}));
    jobs();earlierNew();
    main.push(H('Systems',mainH));main.push(P(x.systems.join('; '),{size:SZ}));
    main.push(H('Education and certification',mainH));if(tight)main.push(P(x.edu.map(e=>e.replace(/\n/g,', ')).join('  |  '),{size:SZ}));else x.edu.forEach(e=>main.push(B(e.replace(/\n/g,', '),'dot',{size:SZ})));
  } else {
    main.push(H('Summary',mainH,true));main.push(P(x.summary,{size:SZ}));if(x.goal)main.push(P(x.goal,{size:SZ,italics:true}));
    jobs();
    if(key==='full')earlierNew();
    else{main.push(P('<b>Earlier roles, 1999 to 2018:</b> '+x.earlier,{size:SZ}));main.push(H('Skills',mainH));x.skills.forEach(([k,v])=>main.push(P('<b>'+k+':</b> '+v,{size:SZ,after:40})));}
  }
  let body;
  if(mode==='onecol') body=main;
  else{
    const s=[],so={size:SS,color:sideTxt},ref=color?'wdot':'cdot';
    if(mode==='color')s.push(new Paragraph({spacing:{after:120},children:[new ImageRun({type:'png',data:PHOTO,transformation:{width:120,height:120}})]}));
    s.push(new Paragraph({spacing:{after:40,line:228},children:[new TextRun({text:'Vondra Roberson',size:42,font:'Cambria',bold:true,color:sideTxt})]}));
    s.push(P(x.title,{size:22,color:sideTxt,after:0}));
    s.push(H('Contact',sideH));[phone,mail,li,site,'Houston area, Texas'].forEach(t=>s.push(P(t,so)));
    s.push(H('Core strengths',sideH));x.core.forEach(t=>s.push(B(t,ref,so)));
    s.push(H('Systems',sideH));x.systems.forEach(t=>s.push(B(t,ref,so)));
    s.push(H('Education and certification',sideH));x.edu.forEach(e=>s.push(P(e,{...so,after:100})));
    const s2=[];if(key==='full'){s2.push(H('Key skills',sideH,true));x.key.forEach(t=>s2.push(B(t,ref,so)));}
    const none={style:BorderStyle.NONE,size:0,color:'FFFFFF'};
    const tbl=(sc,mc)=>new Table({width:{size:W,type:WidthType.DXA},columnWidths:[LW,RW],borders:{top:none,bottom:none,left:none,right:none,insideHorizontal:none,insideVertical:none},
      rows:[new TableRow({children:[
        new TableCell({width:{size:LW,type:WidthType.DXA},shading:{type:ShadingType.CLEAR,color:'auto',fill:color?S:'E6E6E6'},margins:{top:PAD+60,bottom:PAD,left:PAD+40,right:PAD},children:sc}),
        new TableCell({width:{size:RW,type:WidthType.DXA},margins:{top:PAD+60,bottom:PAD,left:PAD,right:PAD},children:mc})]})]});
    if(s2.length){const cut=main.findIndex(p=>p===MARK);main.splice(cut,1);
      body=[tbl(s,main.slice(0,cut)),new Paragraph({pageBreakBefore:true,spacing:{after:0,line:20,lineRule:'exact'},children:[new TextRun({text:'',size:2})]}),tbl(s2,main.slice(cut))];}
    else body=[tbl(s,main)];
  }
  const bul=(ref,c)=>({reference:ref,levels:[{level:0,format:LevelFormat.BULLET,text:'•',alignment:AlignmentType.LEFT,style:{run:{color:c},paragraph:{indent:{left:200,hanging:170}}}}]});
  const doc=new Document({creator:'Vondra Roberson',title:'Vondra Roberson Resume',styles:{default:{document:{run:{font:F,size:SZ}}}},
    numbering:{config:[bul('dot','000000'),bul('wdot','FFFFFF'),bul('cdot',C)]},
    sections:[{properties:{page:{size:{width:12240,height:15840},margin:{top:tight?460:576,bottom:tight?460:576,left:576,right:576}}},children:body}]});
  return Packer.toBuffer(doc);
}
const names={full:'Vondra-Roberson-Resume',hr:'Vondra-Roberson-HR-Manager-Resume',payroll:'Vondra-Roberson-Payroll-Manager-Resume'};
const suf={color:'-Color',nophoto:'-Color-No-Photo',gray:'',onecol:'-One-Column'};
(async()=>{fs.mkdirSync(D+'/out',{recursive:true});for(const k in names)for(const m in suf)fs.writeFileSync(`${D}/out/${names[k]}${suf[m]}.docx`,await build(k,m));})();
