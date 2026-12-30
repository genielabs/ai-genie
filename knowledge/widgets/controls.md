# Light and dimmer controls

Use the same resolved module in every handler. For two lights use separate roles light1 and light2. Status.Level is a reading (0–1). Commands are Control.On, Control.Off and Control.Level (0–100). Send commands only from a user event. Disable controls until a valid reading exists.
```html
<button #powerButton (click)="power()">Power</button>
<span #pct>--</span>
<input #slider type="range" min="0" max="100" (input)="preview(event)" (change)="dim(event)">
```
```js
class Lamp extends ControllerInstance {
  settings = {boundModules:{lamp:{label:'Lamp',typeFilter:'Dimmer,Color',fieldFilter:'Status.Level'}}};
  onCreate() {
    const lamp = this.getBoundModule('lamp');
    const level = lamp?.field('Status.Level');
    const button = this.field('powerButton').get();
    const slider = this.field('slider').get();
    this.declare({
      power: () => { if (Number.isFinite(level?.decimalValue)) lamp.control(level.decimalValue > 0 ? 'Control.Off' : 'Control.On'); },
      preview: e => { this.model().pct = e.target.value + '%'; },
      dim: e => { if (level) lamp.control('Control.Level', Number(e.target.value)); }
    });
    const render = f => {
      const valid = Number.isFinite(f?.decimalValue);
      const pct = valid ? Math.round(f.decimalValue * 100) : 0;
      this.model().pct = valid ? pct + '%' : '--';
      button.disabled = slider.disabled = !valid;
      slider.value = String(pct);
    };
    render(level);
    if (level) this.subscribe(level, render);
  }
}
```
