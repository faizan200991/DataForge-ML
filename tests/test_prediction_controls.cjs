const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const controls = require('../docs/form-controls.js');

const models = ['phishing', 'shoppers', 'maintenance', 'credit'];
const schemas = Object.fromEntries(models.map(model => [
  model,
  JSON.parse(fs.readFileSync(`docs/benchmarks/${model}/schema.json`, 'utf8')),
]));

class Element {
  constructor(tag = 'div') {
    this.tagName = tag;
    this.children = [];
    this._value = '';
    this.files = [];
    this.disabled = false;
    this.listeners = {};
    this.attributes = {};
    this.classList = {add() {}, remove() {}};
    this.text = '';
  }
  set value(value) { this._value = String(value); }
  get value() { return this._value; }
  set textContent(value) { this.text = String(value); this.children = []; }
  get textContent() { return this.text + this.children.map(child => child.textContent).join(''); }
  get options() { return this.children.filter(child => child.tagName === 'option'); }
  append(...children) {
    for (const child of children) {
      this.children.push(child);
      if (this.tagName === 'select' && this.value === '') this.value = child.value;
    }
  }
  replaceChildren(...children) { this.children = []; this.text = ''; this.append(...children); }
  querySelectorAll(selector) {
    const tags = selector.split(',');
    const found = [];
    const walk = element => {
      for (const child of element.children) {
        if (tags.includes(child.tagName)) found.push(child);
        walk(child);
      }
    };
    walk(this);
    return found;
  }
  addEventListener(name, listener) { this.listeners[name] = listener; }
  setAttribute(name, value) { this.attributes[name] = value; }
  dispatch(name, event = {}) { return this.listeners[name]?.({preventDefault() {}, ...event}); }
  click() { return this.listeners.click?.({}); }
}

function deferred() {
  let resolve, reject;
  const promise = new Promise((yes, no) => { resolve = yes; reject = no; });
  return {promise, resolve, reject};
}

function response(data) { return {ok: true, json: async () => data}; }
const tick = () => new Promise(resolve => setImmediate(resolve));
async function until(predicate) {
  for (let i = 0; i < 30; i++) {
    if (predicate()) return;
    await tick();
  }
  assert.fail('Timed out waiting for UI update');
}

function makeApp() {
  const ids = [
    'dataset', 'fields', 'submit', 'example', 'reset', 'output', 'status',
    'batch-run', 'csv-file', 'download', 'template', 'form', 'single-tab',
    'batch-tab', 'batch-panel', 'file-info', 'model-note', 'api-tools', 'hosted-link',
  ];
  const elements = Object.fromEntries(ids.map(id => [id, new Element(id === 'dataset' ? 'select' : 'div')]));
  const pending = new Map();
  const requests = [];
  let pendingPrediction = null;
  const context = {
    document: {
      getElementById: id => elements[id],
      createElement: tag => new Element(tag),
      createTextNode: text => new Element(String(text)),
    },
    location: {pathname: '/studio/predict.html'},
    DataForgeFormControls: controls,
    DataForgeCSV: {encode: () => '', records: () => []},
    URL: {createObjectURL: () => '', revokeObjectURL() {}},
    Blob,
    setTimeout,
    fetch: async (path, options) => {
      requests.push({path, options});
      if (path === '/models') return response(models);
      const match = path.match(/^\/models\/([^/]+)\/schema$/);
      if (match) {
        const gate = pending.get(match[1]);
        return gate ? gate.promise : response(schemas[match[1]]);
      }
      if (options?.method === 'POST') return pendingPrediction || response({model: 'maintenance', positive_class: 'sample', score: .25, prediction: 0, threshold: .5, notice: 'Educational'});
      throw new Error(`Unexpected request ${path}`);
    },
  };
  context.window = context;
  vm.runInNewContext(fs.readFileSync('docs/predict.js', 'utf8'), context);
  return {elements, pending, requests, setPendingPrediction(gate) { pendingPrediction = gate; }};
}

for (const model of models) {
  const schema = model === 'phishing' ? {url: {kind: 'category'}} : schemas[model];
  const inputs = Object.keys(schema).map(name => ({name, value: ''}));
  controls.loadExample(inputs, model);
  assert.deepEqual(inputs.map(input => input.name), Object.keys(schema), `${model} example has every schema field`);
  for (const input of inputs) {
    assert.notEqual(input.value, '', `${model}.${input.name} example is populated`);
    if (schema[input.name].kind === 'number') assert.ok(Number.isFinite(Number(input.value)), `${model}.${input.name} is numeric`);
    input.value = 'edited';
    assert.equal(input.value, 'edited', `${model}.${input.name} remains editable`);
  }
  controls.reset(inputs);
  assert.ok(inputs.every(input => input.value === ''), `${model} reset clears every field`);
}

(async () => {
  const app = makeApp();
  const {elements: el, pending, requests} = app;
  await until(() => !el.reset.disabled);

  for (const model of models) {
    if (el.dataset.value !== model) {
      el.dataset.value = model;
      el.dataset.dispatch('change');
      await until(() => !el.reset.disabled && el.dataset.value === model);
    }
    el.example.click();
    const inputs = el.fields.querySelectorAll('input,select');
    assert.equal(inputs.length, Object.keys(model === 'phishing' ? {url: true} : schemas[model]).length);
    assert.ok(inputs.every(input => input.value !== ''), `${model} UI loads examples`);
    const edited = {phishing: 'https://example.org/', shoppers: '3', maintenance: 'M', credit: '60000'}[model];
    inputs[0].value = edited;
    assert.equal(inputs[0].value, edited, `${model} UI example values are editable`);

    const requestCount = requests.length;
    el.form.dispatch('submit');
    await until(() => el.output.textContent.includes('Predicted class'));
    const submitted = requests.slice(requestCount).find(request => request.options?.method === 'POST');
    const expectedPath = model === 'phishing' ? '/phishing/predict-url' : `/models/${model}/predict`;
    assert.ok(submitted, `${model} submits through the existing prediction API`);
    assert.equal(submitted.path, expectedPath, `${model} uses its API endpoint`);
    const payload = JSON.parse(submitted.options.body);
    if (model === 'phishing') assert.equal(payload.url, edited);
    else assert.equal(payload.features[Object.keys(schemas[model])[0]], Number(edited) || edited);

    el.reset.click();
    assert.ok(inputs.every(input => input.value === ''), `${model} UI reset clears all fields`);
    assert.equal(el.output.textContent, 'No prediction yet.');
  }

  el.dataset.value = 'shoppers';
  const oldSchema = deferred();
  pending.set('shoppers', oldSchema);
  el.dataset.dispatch('change');
  await until(() => el.dataset.disabled);
  el.dataset.value = 'credit';
  el.dataset.dispatch('change');
  await until(() => !el.dataset.disabled && el.fields.querySelectorAll('input,select').length === Object.keys(schemas.credit).length);
  oldSchema.resolve(response(schemas.shoppers));
  await tick();
  assert.equal(el.fields.querySelectorAll('input,select').length, Object.keys(schemas.credit).length, 'late model schema cannot replace the current form');
  assert.equal(el.output.textContent, 'No prediction yet.', 'switching models clears the previous prediction');

  const oldPrediction = deferred();
  app.setPendingPrediction(oldPrediction);
  el.form.dispatch('submit');
  await until(() => el.output.textContent === 'Running inference…');
  el.dataset.value = 'maintenance';
  el.dataset.dispatch('change');
  await until(() => !el.dataset.disabled && el.fields.querySelectorAll('input,select').length === Object.keys(schemas.maintenance).length);
  oldPrediction.resolve(response({model: 'credit', positive_class: 'sample', score: .9, prediction: 1, threshold: .5, notice: 'Educational'}));
  await tick();
  assert.equal(el.output.textContent, 'No prediction yet.', 'late prediction cannot appear under another model');
  console.log('Prediction form checks passed (examples, editability, reset, submissions, stale model response).');
})().catch(error => { console.error(error); process.exitCode = 1; });
