// Node.js 18+; synthetic demonstration inputs only.
import { readFile } from 'node:fs/promises';
const origin = 'https://dataforge-ml-1zk4.onrender.com';
const sample = JSON.parse(await readFile(new URL('./maintenance.json', import.meta.url), 'utf8'));
async function request(path, body) {
  const options = {signal: AbortSignal.timeout(90000), redirect: 'error'};
  if (body !== undefined) Object.assign(options, {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(body)});
  const res = await fetch(origin + path, options);
  if (!res.ok) throw new Error(`API returned HTTP ${res.status}`);
  return res.json();
}
try {
  console.log('Readiness:', await request('/ready'));
  console.log('Models:', await request('/models'));
  console.log('Single:', await request('/models/maintenance/predict', {features: sample}));
  console.log('Batch:', await request('/models/maintenance/predict/batch', {rows: [{features: sample}, {features: {...sample, tool_wear: 150}}]}));
} catch (err) {
  console.error('Request failed; free hosting may need to wake:', err.message);
  process.exitCode = 1;
}
