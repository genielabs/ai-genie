# Widget fundamentals

A HomeGenie component combines an HTML fragment, scoped CSS and a JavaScript controller extending `ControllerInstance`. Follow the host's output format. Keep styles and queries local to the component so several instances can coexist.

- Define settings on the controller instance. Preserve the existing component type, role IDs and sizing when making an unrelated edit.
- Initialize the view in `onCreate()`. An HTML field such as `#temperature` is addressed through `this.field('temperature')`. Call `.get()` for the underlying DOM element. An ordinary HTML id alone does not declare a zUIx field.
- For a declarative click binding, expose its matching function with `this.declare()`. Resolve the current target before acting. Creating or previewing a component should never operate a real device by itself.
- Release owned timers, observers, animation frames, external listeners and manually created subscriptions in `onDispose()`. Guard asynchronous callbacks against disposal.

Keep user-provided strings as text. Use documented local resources available on the target. An installed library on one host may be absent from another.
