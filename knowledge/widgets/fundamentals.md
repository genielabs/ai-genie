# Widget fundamentals

YoT and Panel host zuix.js widgets. Return HTML, scoped CSS and a JavaScript class extending `ControllerInstance`. Keep queries local and user strings as text. Use documented local assets. Resolve confirmed widget files via this.resource('audio/01.wav'). See widgets.composition.

- Define settings on the instance. Preserve type, role IDs, bindings and size on unrelated edits.
- In `onCreate()` access a field marked `#temperature` via `this.field('temperature')`. Use `.get()` for its DOM element. An HTML id alone is insufficient.
- Expose click handlers via `this.declare()`. Resolve targets before acting. Creation and preview must never operate real devices automatically.
- Standalone games fill the host at 100% width and height without page scrolling or toolbar offsets.
- Release timers, observers, animation frames, external listeners and owned subscriptions in `onDispose()`. Guard late callbacks.
