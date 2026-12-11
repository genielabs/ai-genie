# Bindings and real data

Use `this.boundModule` for the primary module where applicable. For independently selectable devices, declare stable role names in `settings.boundModules` and resolve them with `this.getBoundModule(role)`. Supply useful labels and filters that match the required device type or field.

Read the current field with `module.field(key)`. Render the initial reading explicitly, then observe changes with `this.subscribe(field, handler)`. Check for missing modules and fields before using them. Show unavailable values clearly and disable controls that have no valid target.

A resolved role is the device handle. Use the same handle to read and control it; separate domain and address properties are not required. For a dimmer role, read `dimmer.field('Status.Level')?.value` (0–1). In a user input handler, send a percentage (0–100) through that module's adapter:

```javascript
const dimmer = this.getBoundModule('dimmer');
if (!dimmer) return;
dimmer.control('Control.Level', '30');
```

For example, a room card might bind a temperature sensor and a lamp separately. Replacing the lamp should leave the sensor binding intact. The button requests a change on the lamp. The displayed lamp state follows its reported level.

Keep simulated preview data separate from live readings. Preserve existing roles and references when editing. A screenshot can establish a layout, but a number visible in it is not a live input.
