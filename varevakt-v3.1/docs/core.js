(function(root){
const refs=typeof module!=='undefined'?require('./data.js'):REF;
const fields=['id','name','gtin','ref','g','min','max','units'];
const n=v=>/^[+-]?(?:\d+(?:\.\d+)?|\.\d+)$/.test(String(v??'').trim())?Number(v):NaN;
const fmt=v=>Number.isFinite(v)?v.toLocaleString('nb-NO',{maximumFractionDigits:3}):'–';
const validGTIN=s=>/^\d{8}$|^\d{12,14}$/.test(s)&&s.split('').reverse().reduce((a,x,i)=>a+Number(x)*(i%2?3:1),0)%10===0;
function code(i){let s='020000000'+String(i).padStart(3,'0');return s+(10-s.split('').reverse().reduce((a,x,j)=>a+Number(x)*(j%2?1:3),0)%10)%10;}
function fixture(){return [
 ['R01','Ananas 200g',code(1),'A200',2000,0,8,1200],
 ['R02','Ananas 400 g',code(2),'A400',400,0,4,650],
 ['R03','Melonmiks 200 g',code(3),'M200',200,0,4,800],
 ['R04','Melonmiks 400 g',code(4),'M400',400,0,6,500],
 ['R05','Vannmelon 200 g',code(5),'V200',200,0,4,720],
 ['R06','Vannmelon 370 g',code(6),'V370',370,0,4,300],
 ['R07','Melon miks 200g',code(3),'',200,0,4,0],
 ['R08','Fruktmix ny',code(8),'',250,0,4,400]
 ].map(a=>({...Object.fromEntries(fields.map((f,i)=>[f,String(a[i])])),held:false}));}
const norm=s=>String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]/g,'');
function distance(a,b){let row=Array.from({length:b.length+1},(_,i)=>i);for(let i=1;i<=a.length;i++){let next=[i];for(let j=1;j<=b.length;j++)next[j]=Math.min(next[j-1]+1,row[j]+1,row[j-1]+(a[i-1]!==b[j-1]));row=next;}return row[b.length];}
function candidates(row){return refs.map(ref=>{let a=norm(row.name),b=norm(ref.name);let name=a?1-distance(a,b)/Math.max(a.length,b.length):0;let weight=n(row.g)===ref.g?1:0;return {ref,name,weight,score:0.85*name+0.15*weight};}).sort((a,b)=>b.score-a.score||a.ref.id.localeCompare(b.ref.id));}
function inspect(row,rows){const issues=[];const ref=refs.find(r=>r.id===row.ref);const push=(id,text)=>issues.push({id,text});
 if(!row.name.trim())push('name','Varenavn mangler');
 if(!validGTIN(row.gtin))push('gtin','GTIN har ugyldig format eller kontrollsiffer');
 if(rows.some(r=>r!==row&&!r.held&&validGTIN(r.gtin)&&validGTIN(row.gtin)&&r.gtin.padStart(14,'0')===row.gtin.padStart(14,'0')))push('collision','GTIN finnes på flere aktive rader');
 if(!ref)push('ref','Ingen bekreftet referansekobling');
 else {if(norm(row.name)!==norm(ref.name))push('nameRef','Varenavn avviker fra valgt referanse');if(rows.some(r=>r!==row&&!r.held&&r.ref===row.ref))push('refCollision','Flere aktive rader med samme referanse');}
 const g=n(row.g),min=n(row.min),max=n(row.max),units=n(row.units);
 if(!Number.isFinite(g)||g<=0||g>100000)push('mass','Nettovekt må være 0–100 000 g, større enn null');else if(ref&&g!==ref.g)push('massRef','Nettovekt avviker fra publisert pakning');
 if(!Number.isFinite(min)||!Number.isFinite(max)||min>max||min< -50||max>100)push('temp','Temperaturintervall mangler eller er ugyldig');else if(ref&&(min!==ref.min||max!==ref.max))push('tempRef','Lagringsintervall avviker fra publisert spesifikasjon');
 if(!Number.isSafeInteger(units)||units<0||units>1e7)push('units','Antall må være et heltall fra 0 til 10 000 000');
 return {ref,issues,status:row.held?'held':issues.length?'blocked':'ready',delta:ref&&g>0&&g<=100000&&Number.isSafeInteger(units)&&units>=0&&units<=1e7?(g-ref.g)*units/1000:null};}
function summarize(rows){let entries=rows.map(row=>({row,...inspect(row,rows)}));return {entries,ready:entries.filter(x=>x.status==='ready').length,blocked:entries.filter(x=>x.status==='blocked').length,held:entries.filter(x=>x.status==='held').length,delta:entries.reduce((a,x)=>a+(x.status==='held'?0:Math.abs(x.delta??0)),0),unknown:entries.filter(x=>x.status!=='held'&&x.delta===null).length};}
function correct(row,refId){const r=refs.find(r=>r.id===refId);if(!r)throw Error('Velg en gyldig referanse');return {...row,ref:r.id,name:r.name,g:String(r.g),min:String(r.min),max:String(r.max)};}
// RFC-style quoted comma/semicolon CSV. Strict columns, unique row ID; reject malformed rows atomically.
function parseCSV(text){text=text.replace(/^\uFEFF/,'');const sep=text.split(/\r?\n/,1)[0].includes(';')?';':',';let rows=[],row=[],cell='',quoted=false,closed=false;for(let i=0;i<text.length;i++){let ch=text[i];if(quoted){if(ch==='"'){if(text[i+1]==='"'){cell+='"';i++;}else{quoted=false;closed=true;}}else cell+=ch;}else if(ch===sep){row.push(cell);cell='';closed=false;}else if(ch==='\n'||ch==='\r'){if(ch==='\r'&&text[i+1]==='\n')i++;row.push(cell);if(row.some(v=>v!==''))rows.push(row);row=[];cell='';closed=false;}else if(ch==='"'&&cell===''&&!closed){quoted=true;}else{if(closed||ch==='"')throw Error('Ugyldig CSV-sitering');cell+=ch;}}if(quoted)throw Error('Uavsluttet CSV-sitering');row.push(cell);if(row.some(v=>v!==''))rows.push(row);if(!rows.length||rows.shift().join(',')!==fields.join(','))throw Error('Bruk kolonnene '+fields.join(', '));if(!rows.length||rows.length>500)throw Error('CSV må ha 1–500 datarader');const seen=new Set();return rows.map((a,i)=>{if(a.length!==fields.length)throw Error('Feil kolonneantall på rad '+(i+2));const r=Object.fromEntries(fields.map((f,j)=>[f,a[j].trim()]));if(!r.id||seen.has(r.id))throw Error('Manglende eller duplisert rad-ID: '+r.id);if(r.id.length>80||r.name.length>200)throw Error('For langt felt');seen.add(r.id);return {...r,held:false};});}
const safe=v=>/^[=+\-@\t\r]/.test(String(v))?"'"+v:String(v);
function csv(rows,protect=true){return [fields.join(','),...rows.map(r=>fields.map(f=>'"'+(protect?safe(r[f]??''):String(r[f]??'')).replace(/"/g,'""')+'"').join(','))].join('\r\n');}
const api={refs,fields,n,fmt,validGTIN,code,fixture,norm,distance,candidates,inspect,summarize,correct,parseCSV,csv};if(typeof module!=='undefined')module.exports=api;else root.Core=api;
})(globalThis);
