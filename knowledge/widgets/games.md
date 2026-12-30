# Interactive games

Preserve format. Fit embedded cards. Dashboards fill the measured host even in preview. No fullscreen, toolbar offsets, viewport sizing or scroll. Inset controls only: bottom and sides ≥56 CSS px and safe areas. Fit portrait and short landscape. ResizeObserver: sync resolution, projection and pointer mapping without resetting play.

Show goal, score, end and restart. Update this.model().score on change. Declare playing for @hide-if="playing()".

```js
syncLoop() {
  if (!this.running || !this.viewActive || document.hidden || this.disposed) {
    if (this.frame != null) cancelAnimationFrame(this.frame);
    this.frame = this.last = null;
  } else if (this.frame == null) {
    this.frame = requestAnimationFrame(t => {
      this.frame = null;
      if (!this.running || !this.viewActive || document.hidden || this.disposed) return;
      this.step(Math.min((t-(this.last ?? t))/1000,.05));
      this.last = t;
      this.draw();
      this.syncLoop();
    });
  }
}
```
Call syncLoop after start, pause, visibility, refresh and disposal changes. Implement step(dt) in seconds. Capture only focused game keys. Clear input on blur, pointerup, pointercancel and lostpointercapture. Use pointerdown and touch-action:none. Provide touch fallback. Real devices optional: trigger only on requested transitions.

Initialize arrays, player position, score and flags in onCreate before the first draw, resize or visibility callback. A resize may run before Start. Define step and draw on the controller. Use distinct names for fields and declared handlers. Only one overlay should be visible for the current state.
