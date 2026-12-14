# Panel widget bindings

## Roles and subscriptions

- Declare a class extending `ControllerInstance`. In `onCreate()`, resolve HTML fields such as `<button #action>` via `this.field('action').get()`. Use `onDispose()` for timers, animation frames, subscriptions outside the controller and third-party objects. An asynchronous import may finish after the user leaves the widget.
- The host provides `this.boundModule`. Declare additional device roles in `settings.boundModules` with a label, a `typeFilter` or `fieldFilter` and an optional demo `defaultModule`. Resolve each role with `this.getBoundModule(role)`. Preserve role identifiers on revisions and handle an absent binding. Explicit references can be resolved with `this.getModule(reference)`.
- Example role: `meter: {label:'Power meter', fieldFilter:'Meter.Watts', defaultModule:'HomeGenie.Local.Trial:power'}`. For climate, the local `HomeGenie.Local.Trial:climate` exposes `Sensor.Temperature` and `Sensor.Humidity`.
- Read `module.field(key)` initially. Observe changes with `this.subscribe(field, render)`. Field updates expose `value`, `decimalValue` and `timestamp`. Controller subscriptions are cleaned up on disposal. Render changes from other clients as well as local touches.

## Device controls and live data

```js
// Example role: light1:{label:'Light 1',typeFilter:'Light,Dimmer,Color',defaultModule:'HomeGenie.Local.Trial:light1'}
const light = this.getBoundModule('light1'), button = this.field('toggle').get();
button.disabled = !light;
if (light) {
  const level = light.field('Status.Level');
  const render = f => button.setAttribute('aria-pressed', String(f.decimalValue > 0));
  render(level);
  this.subscribe(level, render);
  button.onclick = () => light.control(level.decimalValue > 0 ? 'Control.Off' : 'Control.On').subscribe({
    error: err => this.showCommandError(err)
  });
}
```

Implement the command error handler in the component. Use controller subscriptions for field events and control-result subscriptions for command acknowledgments. A field itself has no subscribe method.

- Module objects expose `id`, `name`, `domain`, `address`, `type`, `isOnline` and `fields`. Inspect the bound module for optional capabilities before exposing a control. Use a field's original value to distinguish an absent reading from zero before formatting it.
- Call `module.control(command).subscribe({next, error})` from a user action. For instance a bound switch accepts `Control.On` and `Control.Off`. A command result and a new device reading are different events. Available commands and fields depend on the module and connector.
- A historical series uses `meter.control('Statistics.Field.GetData', {field:'Meter.Watts', rangeStart, rangeEnd, chartWidth}).subscribe(...)`. Use epoch milliseconds and a positive integer width. The result contains `{x,y}` samples. For a filtered series the supported data API is `DataProcessing.Filters/Series`. Distinguish a missing series from a measured zero.
- For display in the preferred temperature unit, use `utils.format.fieldValue(field)` and `utils.preferences.units.temperature`. Apply conversion once. Standard role labels can be resolved with the controller's `translate(...).subscribe(...)`.
- For an explicit conversion, `converter.temperature(20).from('C').to('F').value` yields 68.
- The host also exposes `getBoundDashboard(role)` for declared `settings.boundDashboards`, `openDashboard(name)`, `runProgram(module)`, `canShowSettings()` and `showSettings()`. Navigation, settings and program execution depend on the active host. A preview tests layout and mock data; it cannot establish that a physical action occurred.
- `apiCall(path, data, {responseType})` uses the host API bridge where available, with `json`, `text` or `blob` response types. The standalone preview has no general Server API. For widgets that should work offline, use module controls with documented trial behavior. For example, `Events.List` returns an empty demo list.
- A parent dashboard can mount child components with `zx-widget` when their component sources are available. An isolated draft has access to its registered component sources and bundled public assets. Keep a generated dashboard self-contained unless its children are known to be available in every target host.
