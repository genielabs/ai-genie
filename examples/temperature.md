# Example — a room temperature card

Use this read-only component with a selectable temperature source. The controller reads the first value explicitly. The host manages subscriptions registered through `this.subscribe`.

```html
<span #temperature aria-live="polite">—</span><span #unit hidden></span>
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
    const unit = this.field('unit').get();
    const sensor = this.getBoundModule('room');
    const field = sensor?.field('Sensor.Temperature');
    if (!field) return;
    const render = () => {
      const raw = field.value;
      const available = raw != null && String(raw).trim() !== '' &&
        Number.isFinite(field.decimalValue);
      output.textContent = available ? utils.format.fieldValue(field) : '—';
      const scale = utils.preferences.units.temperature || 'C';
      unit.textContent = available ? (scale === 'K' ? ' K' : ' °' + scale) : '';
      unit.hidden = !available;
    };
    render();
    this.subscribe(field, render);
  }
  onDispose() {}
}
```

This card uses the standard Celsius input and follows the user's display preference. The formatter already converts the reading. Keep zero valid and hide the unit when no reading is available.

If the user explicitly requests °C, display the raw Celsius number and °C even when the preference is F. For a fixed °F display from Celsius, use `field.decimalValue * 9 / 5 + 32` and °F instead of the formatter. If the device declares a different source unit, account for it before displaying the value. Localize the role label.
