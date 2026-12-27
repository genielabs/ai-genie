# Bindings and real data

Use `this.boundModule` for the primary module where applicable. For independently selectable devices, declare stable role names in `settings.boundModules` and resolve them with `this.getBoundModule(role)`. Supply useful labels and filters that match the required device type or field.

Use the resolved module for reads and commands. In onCreate(), pass a Module or ModuleField object to this.subscribe(source, callback). Never pass a field name or call module.subscribe(). Render once before subscribing. Disable controls for missing bindings.

In YoT, when the user chose a module or tools verified a unique target for a role, set its `defaultModule` in `settings.boundModules` ('Domain:Address' from 'Domain/Address'). Keep the role configurable. Never guess between candidates.

Keep the resolved Module in scope for the render callback. Use its `name` (e.g. `lamp.name`) for the device label. A YoT ModuleField has `field.key`, raw `field.value`, numeric `field.decimalValue` and `field.timestamp` (Unix milliseconds). Check for missing values before formatting and validate numbers with `Number.isFinite(field.decimalValue)`. Use `new Date(field.timestamp)` for the last reading. The ISO 8601 `updateTime` in tool results and moduleParameters is not a ModuleField property.

ModuleField has no `field.module` or `field.unit`. Use documented units (e.g. % for relative humidity). Ask only for genuinely ambiguous scales. Keep the unit separate from the number and hide it for missing readings.

For Sensor.Temperature, use the Celsius default above unless the device supplies another scale. For standard Celsius readings, display utils.format.fieldValue(field) with utils.preferences.units.temperature (default C). Convert once. An explicit display request overrides the preference, never the source scale. Use the global `utils`, not `this.utils.ui`. Show °C, °F or K. For a fixed display unit or a non-Celsius source, convert the raw number from the known source to the target once, bypassing the automatic formatter. Never just relabel the number.

Dimmer example (lamp role, #pct text, #slider range 0–100). Read Status.Level (0–1). Send Control.Level (0–100) only on user input.

```javascript
const lamp = this.getBoundModule('lamp');
const level = lamp?.field('Status.Level');
this.declare({
  power: () => { if (Number.isFinite(level?.decimalValue)) lamp.control(level.decimalValue > 0 ? 'Control.Off' : 'Control.On'); },
  dim: e => { if (level) lamp.control('Control.Level', Number(e.target.value)); }
});
const slider = this.field('slider').get();
const render = f => {
  const valid = Number.isFinite(f?.decimalValue);
  const pct = valid ? Math.round(f.decimalValue * 100) : 0;
  this.model().pct = valid ? pct + '%' : '--';
  if (slider) { slider.disabled = !valid; slider.value = String(pct); }
};
render(level);
if (level) this.subscribe(level, render);
```

Wire (click)="power()" and (change)="dim(event)". Use event for inline handlers. State follows device readings.

Keep simulated preview data separate from live readings. Preserve existing roles and references when editing. A screenshot can establish a layout, but a number visible in it is not a live input.
