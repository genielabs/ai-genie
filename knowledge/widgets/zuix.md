# zuix.js widget recipes

Choose one writer per field. For a live label use the model. For high frequency drawing cache a native element during onCreate. A device field is a separate data source.

```html
<span #score>0</span>
<button (click)="start()" @hide-if="playing()">Start</button>
<input #slider type="range" (change)="changeLevel(event)">
```

```js
// Inside onCreate, before any early return:
this.declare({
  start: () => { this.running = true; this.model().score = 0; },
  playing: () => !!this.running,
  changeLevel: e => { this.level = Number(e.target.value); }
});
const input = this.field('slider').get();
if (input) {
  input.value = String(this.level ?? 0);
  input.disabled = !!this.locked;
  input.classList.toggle('locked', input.disabled);
}
```

For direct text instead of model binding, use a plain leaf:
```js
const el = this.field('score').get();
if (el) el.textContent = String(this.score);
```

Use #score in markup and this.field('score') in the controller. Style by class. this.view('.item') returns a ZxQuery. Use .get() to obtain a DOM element. Avoid jQuery methods .text(), .prop(), .set() and .toggleClass(). Keep extension and library calls on their own objects.

Declare every function referenced by the view. @if executes @then or @else. Use @hide-if for visibility. For a canvas use widgets.games. For module.field('Status.Level') and this.subscribe use widgets.bindings.

Use distinct names for fields and declared functions. For example #score and a declared score() collide. Use #scoreText and updateScore() instead. A method on the controller alone is not a view handler. Export the exact names used by (click), (input), (change) and visibility expressions via this.declare(). Use @show-if or @hide-if with a declared predicate. Set disabled and classes on the native element.
