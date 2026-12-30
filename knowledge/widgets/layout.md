# Layout and graphics

Choose by content and the user's request. Use small for a single sensor or switch, medium for a thermostat or dimmer, large for a detailed weather station. Prefer free for a panorama, greeting card, animated scene, countdown or wide chart. For immersive games use dashboard. Offer only sizes the design supports.
For full chat width use settings={defaultSize:'free',sizeOptions:['free','large'],fillWidth:true}. Free uses intrinsic content height. Set width:100% and a matching aspect-ratio or content-driven height. Size typography to the container, keep years on one line and check narrow widths. Avoid viewport units and clipping labels. Fixed cards need height:100% on :host and root with border-box sizing. Dashboard only: defaultSize:'dashboard', sizeOptions:[]. Hybrid: card default plus dashboard:true (widgets.dashboards).

For a fixed-height card (e.g. a dimmer), use three direct children: header, body, footer. Let the body fill the space between the header and footer. Center the bulb, percentage and power icon inside that body. For a clickable row, put the click handler on the body.
```css
:host { display:block; height:100% }
.card { box-sizing:border-box; height:100%; display:flex; flex-direction:column; padding:12px; gap:8px }
.header, .footer { flex:0 0 auto; display:flex; align-items:center; justify-content:space-between }
.body { flex:1 1 0; min-height:0; display:flex; align-items:center; justify-content:center; gap:12px }
```
Keep vertical gaps equal. Avoid margin-top:auto on the footer and fixed vertical padding to fake centering. If content cannot fit, choose a larger size.

For an absolute scene in free mode, establish height before drawing. Example for a landscape reference:
```css
:host { display:block; width:100%; height:auto }
.scene { position:relative; width:100%; height:auto; aspect-ratio:16/9; overflow:hidden }
.scene > canvas { position:absolute; inset:0; width:100%; height:100% }
```
Match the reference aspect ratio when known. Absolute layers supply no intrinsic height. Never rely on percentage height alone in free mode. Observe the scene with ResizeObserver and size the canvas after a positive measurement.

Measure the container, not the window. Resize drawing and input together without resetting state. Pause hidden scenes, resume once, dispose resources. Provide touch fallback. Check target assets and sensors. Charts need a dedicated container, units and timestamp-ordered real samples.
