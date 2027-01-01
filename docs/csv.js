/* Small strict CSV reader: quoted fields, escaped quotes, CRLF and UTF-8 BOM. */
(function(root){"use strict";
function parse(text){
 text=text.replace(/^\uFEFF/, "");let rows=[],row=[],field="",quoted=false,closed=false;
 const push=()=>{row.push(field);field="";closed=false;};
 const line=()=>{const explicit=row.length>0||field.trim()!==""||closed;push();if(explicit)rows.push(row);row=[];};
 for(let i=0;i<text.length;i++){
  const c=text[i];
  if(quoted){if(c==='"'){if(text[i+1]==='"'){field+='"';i++;}else{quoted=false;closed=true;}}else field+=c;continue;}
  if(c===','){push();continue;}if(c==='\n'||c==='\r'){if(c==='\r'&&text[i+1]==='\n')i++;line();continue;}
  if(closed)throw Error('Unexpected character after a quoted field');
  if(c==='"'){if(field!=='')throw Error('Unexpected quote in CSV field');quoted=true;}else field+=c;
 }
 if(quoted)throw Error('Unclosed quoted CSV field');if(field!==''||row.length||closed)line();return rows;
}
function records(text,schema){
 const rows=parse(text);if(rows.length<2||rows.length>101)throw Error('CSV must contain a header and 1–100 data rows');
 const headers=rows.shift().map(x=>x.trim()), keys=Object.keys(schema);
 if(headers.length!==keys.length||new Set(headers).size!==keys.length||keys.some(k=>!headers.includes(k)))throw Error('CSV headers must match the downloaded template exactly');
 return rows.map((row,i)=>{if(row.length!==headers.length)throw Error(`Row ${i+2}: incorrect column count`);const result={};headers.forEach((k,j)=>{const v=row[j].trim();if(schema[k].kind==='number'&&v!==''){const n=Number(v);if(!/^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+-]?\d+)?$/i.test(v)||!Number.isFinite(n))throw Error(`Row ${i+2}: ${k} must be a finite number`);result[k]=n;}else result[k]=v===''?null:v;});return result;});
}
function encode(rows){return rows.map(row=>row.map(v=>'"'+String(v??'').replace(/"/g,'""')+'"').join(',')).join('\r\n')+'\r\n';}
const api={parse,records,encode};if(typeof module!=='undefined'&&module.exports)module.exports=api;else root.DataForgeCSV=api;
})(typeof window==='undefined'?globalThis:window);
