# Widget fundamentals

YoT/Panel zuix.js: HTML, scoped CSS, JS extending ControllerInstance. Local queries and assets only: this.resource('audio/01.wav') (widgets.composition). Render user strings as text.
- Preserve settings, type, role IDs, bindings and size. Verify targets. Never auto-operate devices during creation or preview.
- Controller: this.view() wraps root, this.view('.lamp') selects a class, this.field('lamp') requires #lamp. All return ZxQuery. Check .get() for DOM access. module.field(key) returns ModuleField.
- HTML: this is the element, $this wraps it. ComponentContext: context.view() returns the DOM root, context.view(value) replaces it.
- Guard late callbacks. Release timers, listeners, observers, frames and subscriptions on disposal.
