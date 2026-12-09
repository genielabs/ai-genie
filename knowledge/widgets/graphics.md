# Graphics, charts and animation

Check the target asset inventory before importing a library. The current YoT and Panel references document the following local modules. Resolve paths against `document.baseURI` from a controller method.

| Purpose | Relative path | Export |
| --- | --- | --- |
| Charts | `assets/js/chartjs/chart.module.js` | default Chart |
| Animation | `assets/js/animejs/anime.esm.min.js` | named animate |
| 3D | `assets/js/three/three.module.js` | module namespace |

After an asynchronous import, check that the view is still active before creating resources. Show a useful fallback on failure. Keep selectors scoped to the current view.

- Give each chart a measured parent with a defined height. Show units, preserve timestamp order and leave gaps for unavailable data. Destroy the chart on disposal.
- Use the actual DOM node from `this.field(name).get()` for animation in a component. Save the animation handle and stop it when hidden or disposed.
- Check WebGL 2 availability for Three.js. Resize the renderer and camera projection together. Dispose controls, textures, materials, geometry and the renderer. Avoid continuous rendering for a static scene.
- Track visibility and intersection separately. Resume at most one loop when active again. Honor manual pause and reduced-motion preferences.
