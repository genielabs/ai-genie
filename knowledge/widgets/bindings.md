# Bindings and real data

Use `this.boundModule` for the primary module where applicable. For independently selectable devices, declare stable role names in `settings.boundModules` and resolve them with `this.getBoundModule(role)`. Supply useful labels and filters that match the required device type or field.

Use the resolved module for reads and commands. In onCreate(), pass a Module or ModuleField object to this.subscribe(source, callback). Never pass a field name or call module.subscribe(). Render once before subscribing. Disable controls for missing bindings.

Dimmer example (lamp role, #pct text, #slider range 0–100). Read Status.Level (0–1). Send Control.Level (0–100) only on user input.

```javascript
const lamp = this.getBoundModule('lamp');
const level = lamp?.field('Status.Level');
if (!level) return;
const render = f => {
  const pct = Math.round(f.decimalValue * 100);
  this.field('pct').get().textContent = pct + '%';
  this.field('slider').get().value = pct;
};
render(level);
this.subscribe(level, render);
this.declare({
  power: () => lamp.control(level.decimalValue > 0 ? 'Control.Off' : 'Control.On'),
  dim: e => lamp.control('Control.Level', e.target.value)
});
```

Wire (click)="power()" and (change)="dim(event)". Use event for inline handlers. State follows device readings.

Keep simulated preview data separate from live readings. Preserve existing roles and references when editing. A screenshot can establish a layout, but a number visible in it is not a live input.
