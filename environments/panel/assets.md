# Panel widget assets

## Loading local resources

Import bundled ES modules inside controller methods with `await import(new URL(path, document.baseURI).href)`.

Preloaded: zuix, HG controller, `window.utils` and `window.converter`. The chat Markdown renderer is private.

| Path relative to the app base | Export and use | Example in Panel |
| --- | --- | --- |
| `assets/js/chartjs/chart.module.js` | default `Chart` for canvas charts | Home Metrics, Energy |
| `assets/js/animejs/anime.esm.min.js` | named `animate` for DOM animation | Serra |
| `assets/js/widgets/power-history.js` | named `PowerHistory` for a live power trend | Radio Casa |
| `assets/js/three/three.module.js` | namespace `THREE` for 3D, requires WebGL 2 | Pole Racing |

Named exports at `assets/js/three/addons/modules/<name>.js`: OrbitControls, GLTFLoader (uncompressed glTF/GLB), EffectComposer, RenderPass, UnrealBloomPass, OutputPass. Prefer bundled materials to hand-written shaders.

## 3D scene

- `OrbitControls` attaches drag and zoom to the renderer canvas. Update the controls after changing the camera, redraw on change, then dispose the controls.
- `GLTFLoader` reads uncompressed glTF 2.0 or GLB. An embedded GLB can be passed as an ArrayBuffer to `parseAsync(bytes, '')`. A generated widget consists of three source fields and has no separate model upload. A URL is usable only if the model and its dependencies are actually served there.
- `EffectComposer`, `RenderPass`, `UnrealBloomPass`, and `OutputPass` compose local rendering passes. Set an appropriate canvas size, render through the composer and dispose passes and render targets. Bloom also depends on the GPU's render-target support.

```js
const fromApp = path => new URL('assets/js/' + path, document.baseURI).href;
const THREE = await import(fromApp('three/three.module.js'));
const {OrbitControls} = await import(fromApp('three/addons/modules/OrbitControls.js'));
```

Draco, KTX2/Basis and meshopt decoding are outside the current Panel catalog. The HG Server gesture-helper and view-pager files are legacy zuix controllers with a different loading convention. For portable touch input use Pointer Events on the control or canvas. Reserve scrolling elsewhere in the widget.

Draw the first frame after initialization and redraw when controls change. For a transparent widget, use an alpha-enabled canvas, clear it with zero alpha, and keep the scene and enclosing HTML backgrounds transparent. When a custom shader is required, use multiline GLSL, check COMPILE_STATUS and LINK_STATUS and preserve the compiler or linker log. Report a missing WebGL context only if context creation actually fails.

## Animation

Use `const {animate} = await import(new URL('assets/js/animejs/anime.esm.min.js', document.baseURI).href)`. For a moving marker, save `animate(this.field('marker').get(), {x:[0,75], alternate:true, loop:true, duration:800})` and call its `cancel()` method on disposal.

## Styles, icons and local images

- The host loads `hg-widget.css`, including the Material Symbols Outlined, Rounded and Sharp fonts and Material Icons Regular and Outlined. For example, `<span class="material-symbols-outlined" aria-hidden="true">light_mode</span>` uses an icon ligature. Give an icon-only button an accessible name.
- Shared stylesheets are available at `assets/styles/widget-ui.css` and `assets/styles/flex-layout-attribute.min.css`. Resolve them against the app base when the component needs these styles.
- Local weather icons use `assets/widgets/weather/images/line/<code>.svg`. Codes 01, 02, 03, 04, 09, 10, 11, 13 and 50 each have day and night variants, for example `01d.svg` and `10n.svg`.
- Read a camera through its bound module with `control('Camera.GetPicture')`. The Security widget demonstrates the command. The local trial connector supplies two static demo frames. A real camera supplies its own response.

## Portable component files

For confirmed files shipped with a widget use this.resource('images/cover.svg') in a mounted controller. The path is relative to that component's same-name directory. This is separate from application modules above. Check widgets.composition for native children. Include every owned file in the catalog files list. Do not rely on external URLs, the original server or an unconfirmed file in a new draft.
