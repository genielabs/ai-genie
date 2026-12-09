# Example — a room temperature card

Use this read-only component with a selectable temperature source. The controller reads the first value explicitly. The host manages subscriptions registered through `this.subscribe`.

```html
<span #temperature aria-live="polite">—</span>
```

```css
:host { display: block; }
span { font-variant-numeric: tabular-nums; }
```

```javascript
class TemperatureCard extends ControllerInstance {
  settings = {
    defaultSize: 'small',
    sizeOptions: ['small'],
    boundModules: {
      room: { label: 'Room sensor', fieldFilter: 'Sensor.Temperature' }
    }
  };
  onCreate() {
    const output = this.field('temperature').get();
    const sensor = this.getBoundModule('room');
    const field = sensor?.field('Sensor.Temperature');
    if (!field) return;
    const render = () => {
      const raw = field.value;
      const available = raw != null && String(raw).trim() !== '';
      output.textContent = available ? String(raw) : '—';
    };
    render();
    this.subscribe(field, render);
  }
  onDispose() {}
}
```

This example displays the supplied value without assuming a temperature unit. Add the unit when the source contract confirms it. Localize the role label for the user. Test an unbound role, a reading of zero and a subsequent field change.
