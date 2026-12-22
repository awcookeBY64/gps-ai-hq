'use strict';
// Board AI Video Series companion tool generator (gps-ai-boardai-tool-creator).
// Copy this file into the working folder, edit TOOL_CONFIG and buildSection4()
// for the tool, then run:  node generate-tool.js [output-folder]
// The output folder defaults to the current folder. Needs `npm install docx` (v9).
// Contact details come from gps-ai-contact-and-cta-standards at build time; set
// GPSAI_CONTACT_SKILL to that skill's SKILL.md if it is not found automatically.
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
  Header, Footer, AlignmentType, LevelFormat, BorderStyle, WidthType,
  ShadingType, VerticalAlign
} = require('docx');
const fs = require('fs'), path = require('path'), os = require('os');

// -- TOOL CONFIG - change these for every tool -----------------
const TOOL_CONFIG = {
  toolName:    '[TOOL NAME]',           // amber, 16pt, header centre
  videoNum:    'Video XX',              // e.g. 'Video 13'
  versionDate: null,                    // null = today's date at build time (D Month YYYY)
  toolNumLog:  'XX',                    // e.g. '13' for version log
  // Section 2
  purposeS1: 'This tool is a [form describing the tool].',
  purposeS2: 'Completing this tool enables [specific governance outcome].',
  // Section 3
  when:     '[Specific trigger condition - max 20 words]',
  who:      '[Governance role - not job title - max 20 words]',
  whatNext: '[Action after completion and destination - max 20 words]',
  // Section 6
  boardPrompt: 'Use this [tool type] to open a conversation about [topic] at your next board meeting. Ask the board: [one sharp governance question.]',
  // Output filename
  outFile: 'GPS-AI_BoardAI_VXX_[ToolNameSlug]_v1.0.docx',
};

// -- CONTACT DETAILS from gps-ai-contact-and-cta-standards -----
function findContactSkill() {
  const rel = path.join('gps-ai-contact-and-cta-standards', 'SKILL.md');
  const roots = [];
  const synced = path.join(os.homedir(), '.claude/skills/synced');
  if (fs.existsSync(synced)) fs.readdirSync(synced).forEach(d => roots.push(path.join(synced, d)));
  roots.push(path.join(os.homedir(), '.claude/skills'));
  if (fs.existsSync('/mnt/skills')) fs.readdirSync('/mnt/skills').forEach(d => roots.push(path.join('/mnt/skills', d)));
  const found = [process.env.GPSAI_CONTACT_SKILL, ...roots.map(r => path.join(r, rel))]
    .find(p => p && fs.existsSync(p));
  if (!found) throw new Error('gps-ai-contact-and-cta-standards SKILL.md not found: set GPSAI_CONTACT_SKILL to its path');
  return found;
}
function loadContact() {
  const md = fs.readFileSync(findContactSkill(), 'utf8');
  const cell = label => {
    const m = md.match(new RegExp('^\\|\\s*' + label + '\\s*\\|\\s*([^|]+?)\\s*\\|', 'm'));
    if (!m) throw new Error('Contact skill has no "' + label + '" row in Section 1');
    return m[1];
  };
  const tick = s => (s.match(/`([^`]+)`/) || [null, s])[1];
  return {
    name:    cell('Name').replace(/\s*\(.*$/, ''),   // "Andrew Cooke (no middle name...)" -> "Andrew Cooke"
    title:   cell('Title, long'),                    // "Founder & Managing Director, GPS-AI"
    email:   tick(cell('Email')),
    website: tick(cell('Website')),
  };
}
let CONTACT;
try { CONTACT = loadContact(); }
catch (e) {
  console.error('Could not read the footer contact details from gps-ai-contact-and-cta-standards: ' + e.message);
  console.error('Check that skill is installed, or ask Andrew; do not type the details in by hand.');
  process.exit(1);
}
const YEAR = new Date().getFullYear();
const today = () => new Date().toLocaleDateString('en-GB', { day:'numeric', month:'long', year:'numeric' });

// -- BRAND + CONSTANTS (shipped Board AI look; do not change) ---
const C = { navy:'1F3864', teal:'007C8A', amber:'F5A623', body:'2D3748', light:'F4F6F9', white:'FFFFFF', muted:'64748B', rule:'DDE3EC' };
const F = 'Calibri', CW = 9072;
const bNo = { style:BorderStyle.NONE, size:0, color:'FFFFFF' };
const bTh = { style:BorderStyle.SINGLE, size:4, color:'DDE3EC' };
const bNo4 = { top:bNo,bottom:bNo,left:bNo,right:bNo,insideH:bNo,insideV:bNo };
const bTh4 = { top:bTh,bottom:bTh,left:bTh,right:bTh };

const numbering = { config:[
  { reference:'bullets', levels:[{ level:0, format:LevelFormat.BULLET, text:'\u2022', alignment:AlignmentType.LEFT, style:{paragraph:{indent:{left:720,hanging:360}}}}]},
  { reference:'numbered', levels:[{ level:0, format:LevelFormat.DECIMAL, text:'%1.', alignment:AlignmentType.LEFT, style:{paragraph:{indent:{left:720,hanging:360}}}}]},
]};

// -- ELEMENT HELPERS -------------------------------------------
const run = (text, {color=C.body,bold=false,size=21,italic=false}={}) =>
  new TextRun({text,color,bold,size,font:F,italic});

function para(children, {align=AlignmentType.LEFT,fill=null,before=80,after=80}={}) {
  const ch=Array.isArray(children)?children:[children];
  const o={alignment:align,spacing:{before,after},children:ch};
  if(fill) o.shading={fill,type:ShadingType.CLEAR};
  return new Paragraph(o);
}
const sp = (n=80) => new Paragraph({spacing:{before:n,after:0},children:[]});
const lbl = t => para([run(t,{color:C.teal,bold:true,size:22})],{before:220,after:80});
const body = t => para([run(t)],{before:60,after:60});
const muted = t => para([run(t,{color:C.muted,size:18,italic:true})],{before:40,after:40});
const bullet = ch => new Paragraph({numbering:{reference:'bullets',level:0},spacing:{before:80,after:80},children:Array.isArray(ch)?ch:[ch]});

function tc(children, {fill=null,width,valign=VerticalAlign.CENTER,borders=bTh4,pad={top:80,bottom:80,left:120,right:120}}={}) {
  const ch=Array.isArray(children)?children:[children];
  const o={children:ch,verticalAlign:valign,margins:pad,borders,width:{size:width,type:WidthType.DXA}};
  if(fill) o.shading={fill,type:ShadingType.CLEAR};
  return new TableCell(o);
}
const tbl = (rows,widths,borders=bTh4) => new Table({
  width:{size:widths.reduce((a,b)=>a+b,0),type:WidthType.DXA},
  columnWidths:widths, borders, rows,
});

// -- FIXED ELEMENTS (identical across all 19 tools) ------------
// Header pattern: three navy cells - "GPS-AI" over "Board AI Video Series" (teal),
// tool name centred in amber, video number and version date on the right.
function makeHeader(toolName, vInfo) {
  const cw=[2268,4536,2268];
  return new Header({ children:[tbl([new TableRow({children:[
    tc([para([run('GPS-AI',{color:C.white,bold:true,size:28})],{fill:C.navy,before:120,after:20}),
        para([run('Board AI Video Series',{color:C.teal,size:20})],{fill:C.navy,before:0,after:120})],
       {fill:C.navy,width:cw[0],borders:bNo4,pad:{top:0,bottom:0,left:180,right:80},valign:VerticalAlign.CENTER}),
    tc([para([run(toolName,{color:C.amber,bold:true,size:32})],{fill:C.navy,align:AlignmentType.CENTER,before:140,after:140})],
       {fill:C.navy,width:cw[1],borders:bNo4,pad:{top:0,bottom:0,left:80,right:80},valign:VerticalAlign.CENTER}),
    tc([para([run(vInfo,{color:C.white,size:18})],{fill:C.navy,align:AlignmentType.RIGHT,before:140,after:140})],
       {fill:C.navy,width:cw[2],borders:bNo4,pad:{top:0,bottom:0,left:80,right:180},valign:VerticalAlign.CENTER}),
  ]})],cw,bNo4)]});
}

// Footer: three centred white lines on navy. Values from the contact skill; year computed.
const makeFooter = () => new Footer({children:[
  para([run(`${CONTACT.name} | ${CONTACT.title}`,{color:C.white,size:17})],{fill:C.navy,align:AlignmentType.CENTER,before:120,after:40}),
  para([run(`${CONTACT.email} | ${CONTACT.website}`,{color:C.white,size:17})],{fill:C.navy,align:AlignmentType.CENTER,before:0,after:40}),
  para([run(`\u00A9 GPS-AI ${YEAR}. All rights reserved.`,{color:C.white,size:17})],{fill:C.navy,align:AlignmentType.CENTER,before:0,after:120}),
]});

const boardBand = text => [
  sp(100),
  para([run('Table at Your Next Board Meeting',{color:C.white,bold:true,size:20})],{fill:C.teal,align:AlignmentType.CENTER,before:120,after:40}),
  para([run(text,{color:C.white,size:17})],{fill:C.teal,align:AlignmentType.CENTER,before:0,after:120}),
  sp(40),
];

function versionLog(num,name,date) {
  const cw=[1815,1815,1814,1814,1814];
  const hc=(t,w)=>tc([para([run(t,{color:C.white,bold:true,size:18})],{before:60,after:60})],{fill:C.navy,width:w,borders:bNo4,pad:{top:60,bottom:60,left:100,right:100}});
  const dc=(t,w)=>tc([para([run(t,{size:18})],{before:60,after:60})],{fill:C.white,width:w,borders:bTh4,pad:{top:60,bottom:60,left:100,right:100}});
  return [sp(100), muted('INTERNAL USE ONLY - Version and Usage Log (not for distribution)'),
    tbl([new TableRow({children:[hc('Tool Number',cw[0]),hc('Tool Name',cw[1]),hc('Version Date',cw[2]),hc('Built By',cw[3]),hc('Last Reviewed',cw[4])]}),
         new TableRow({children:[dc(num,cw[0]),dc(name,cw[1]),dc(date,cw[2]),dc('GPS-AI',cw[3]),dc('',cw[4])]})],cw)];
}

// -- SECTION 4 - ADAPT THIS FOR EACH TOOL ----------------------
// Replace the content below with tool-specific content.
// Format rules by tool type are in SKILL.md Section 5. Common patterns:
// CHECKLIST: two-column table, checkbox col (360 DXA) + item col (8712 DXA)
// SCORECARD: four-column table - Criterion | 1-2 | 3-4 | 5
// TEMPLATE:  multiple bordered tables, one per section/dimension
// REGISTER:  3-4 column mapping table

function buildSection4() {
  // -- REPLACE THIS FUNCTION WITH TOOL-SPECIFIC CONTENT -------
  // Example: checklist with two category groups
  const cw = [360, 8712];
  const chkHdr = (text) => new TableRow({children:[
    tc([para([run('',{color:C.white,bold:true,size:21})],{before:60,after:60})],{fill:C.navy,width:cw[0],borders:bNo4}),
    tc([para([run(text,{color:C.white,bold:true,size:21})],{before:60,after:60})],{fill:C.navy,width:cw[1],borders:bNo4}),
  ]});
  const chkRow = (text, alt) => new TableRow({children:[
    tc([para([run('[ ]',{color:C.body,size:21})],{before:60,after:60,align:AlignmentType.CENTER})],{fill:alt?C.light:C.white,width:cw[0],borders:bTh4}),
    tc([para([run(text,{color:C.body,size:21})],{before:60,after:60})],{fill:alt?C.light:C.white,width:cw[1],borders:bTh4}),
  ]});
  return [
    lbl('[Tool Content Section Label]'),
    tbl([
      chkHdr('[Category 1 - from source PDF]'),
      chkRow('[Checklist item from source PDF]', false),
      chkRow('[Checklist item from source PDF]', true),
      chkRow('[Checklist item from source PDF]', false),
      chkHdr('[Category 2 - from source PDF]'),
      chkRow('[Checklist item from source PDF]', false),
      chkRow('[Checklist item from source PDF]', true),
    ], cw),
  ];
}

// -- MAIN ------------------------------------------------------
async function main() {
  const T = TOOL_CONFIG;
  const versionDate = T.versionDate || today();
  const vInfo = `${T.videoNum} | Version: ${versionDate}`;
  const children = [
    lbl('About This Tool'),
    body(T.purposeS1 + ' ' + T.purposeS2),
    sp(80),
    lbl('How to Use This Tool'),
    bullet([run('WHEN: ',{color:C.body,bold:true,size:21}), run(T.when,{size:21})]),
    bullet([run('WHO: ',{color:C.body,bold:true,size:21}), run(T.who,{size:21})]),
    bullet([run('WHAT NEXT: ',{color:C.body,bold:true,size:21}), run(T.whatNext,{size:21})]),
    sp(80),
    ...buildSection4(),
    ...boardBand(T.boardPrompt),
    ...versionLog(T.toolNumLog, T.toolName, versionDate),
  ];
  const doc = new Document({
    numbering,
    sections:[{
      properties:{page:{size:{width:11906,height:16838},margin:{top:1134,bottom:1134,left:1417,right:1417,header:400,footer:400}}},
      headers:{default:makeHeader(T.toolName, vInfo)},
      footers:{default:makeFooter()},
      children,
    }]
  });
  const buf = await Packer.toBuffer(doc);
  const outDir = path.resolve(process.argv[2] || '.');
  if(!fs.existsSync(outDir)) fs.mkdirSync(outDir,{recursive:true});
  const outPath = path.join(outDir, T.outFile);
  fs.writeFileSync(outPath, buf);
  console.log('Written:', outPath, '|', Math.round(buf.length/1024)+'KB');
}
main().catch(e => { console.error(e.message); process.exit(1); });
