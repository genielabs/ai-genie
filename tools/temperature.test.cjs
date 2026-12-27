const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const doc = fs.readFileSync(path.join(__dirname, '../examples/temperature.md'), 'utf8');
const code = doc.split('```javascript')[1].split('```')[0];

function mount(scale, value, bound = true) {
  const view = {temperature: {textContent: '—'}, unit: {hidden: true}};
  const field = {key: 'Sensor.Temperature', value, get decimalValue() {return Number(this.value)}};
  let calls = 0, update;
  const utils = {
    preferences: {units: {temperature: scale}},
    format: {fieldValue(f) {
      assert.equal(f, field);
      calls++;
      return String(scale === 'F' ? f.decimalValue * 9 / 5 + 32 : f.decimalValue);
    }}
  };
  class ControllerInstance {
    field(key) {return {get: () => view[key]}}
    getBoundModule() {return bound ? {field: key => key === field.key && field} : null}
    subscribe(f, callback) {assert.equal(f, field); update = callback}
  }
  vm.runInNewContext(code + '\nnew TemperatureCard().onCreate()', {utils, ControllerInstance});
  return {view, calls: () => calls, set(v) {field.value = v; update()}};
}

test('standard Celsius, zero, missing data and updates', () => {
  const card = mount('C', 0);
  assert.equal(card.view.temperature.textContent, '0');
  assert.equal(card.view.unit.textContent, ' °C');
  for (const v of [null, undefined, '', '  ', 'invalid', Infinity]) {
    card.set(v);
    assert.equal(card.view.temperature.textContent, '—');
    assert.equal(card.view.unit.hidden, true);
  }
  assert.equal(card.calls(), 1);
  card.set(-5);
  assert.equal(card.view.temperature.textContent, '-5');
  assert.equal(card.view.unit.hidden, false);
  assert.equal(mount('C', null, false).calls(), 0);
});

test('Fahrenheit preference converts once via the host', () => {
  const card = mount('F', '20');
  assert.equal(card.view.temperature.textContent, '68');
  assert.equal(card.view.unit.textContent, ' °F');
  assert.equal(card.calls(), 1);
  card.set(0);
  assert.equal(card.view.temperature.textContent, '32');
});

test('fixed units override display preferences without changing the source', () => {
  assert.match(doc, /explicitly requests °C.*raw Celsius.*preference is F/);
  const formula = doc.match(/fixed °F.*?`([^`]+)`/)[1];
  assert.equal(vm.runInNewContext(formula, {field: {decimalValue: 20}}), 68);
});

