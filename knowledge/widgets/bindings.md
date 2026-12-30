# Bindings and real data

Use `this.boundModule` for the primary module where applicable. For independently selectable devices, declare stable role names in `settings.boundModules` and resolve them with `this.getBoundModule(role)`. Supply useful labels and filters that match the required device type or field.

Declare settings.boundModules as an object keyed by role. Example:
```js
boundModules: {
  powerMeter: {label:'Power meter',fieldFilter:'EnergyMonitor.WattLoad,Meter.Watts'},
  temperature: {label:'Temperature',fieldFilter:'Sensor.Temperature'},
  humidity: {label:'Humidity',fieldFilter:'Sensor.Humidity'},
  light1: {label:'Light 1',typeFilter:'Light,Dimmer,Color',fieldFilter:'Status.Level'},
  light2: {label:'Light 2',typeFilter:'Light,Dimmer,Color',fieldFilter:'Status.Level'}
}
```
Filters are CSV strings. Keys filter and type are ignored. Resolve each role separately with this.getBoundModule('light1') etc. Use Sensor.Humidity for standard humidity. A power meter need not report climate.

Keep the resolved role in scope for every callback. this.boundModule is not a fallback for this.getBoundModule('lamp'). Read Status.Level (0–1). On a user action send Control.On, Control.Off or Control.Level (0–100) to the same module. See widgets.controls for a complete example.
For power history call Statistics.Field.GetData on the meter at startup. See widgets.history for {x,y}[] and live updates.
ModuleField has no field.unit property. For Sensor.Temperature use utils.format.fieldValue(field) with utils.preferences.units.temperature. An explicit display request overrides the preference. See widgets.units.

Use the resolved module for reads and commands. In onCreate(), pass a Module or ModuleField object to this.subscribe(source, callback). Never pass a field name or call module.subscribe(). Render once before subscribing. Disable controls for missing bindings.

In YoT, when the user chose a module or tools verified a unique target for a role, set its `defaultModule` in `settings.boundModules` ('Domain:Address' from 'Domain/Address'). Keep the role configurable. Never guess between candidates.

Keep the resolved Module in scope for the render callback. Use its `name` (e.g. `lamp.name`) for the device label. A YoT ModuleField has `field.key`, raw `field.value`, numeric `field.decimalValue` and `field.timestamp` (Unix milliseconds). Check for missing values before formatting and validate numbers with `Number.isFinite(field.decimalValue)`. Use `new Date(field.timestamp)` for the last reading. The ISO 8601 `updateTime` in tool results and moduleParameters is not a ModuleField property.

Keep simulated preview data separate from live readings. Preserve existing roles and references when editing. A screenshot can establish a layout, but a number visible in it is not a live input.
