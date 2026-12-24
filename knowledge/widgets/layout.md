# Layout and graphics

Use the host's size presets for cards. Fixed presets: fill the available height. Use height:100% on :host and the root card, box-sizing:border-box on the card. Adapt controls and gaps to the smallest supported height. For a full dashboard component, use `defaultSize: 'dashboard'` and an empty `sizeOptions` array in its instance settings. Preserve an explicitly requested format.

Measure the component's actual content area. A chart, canvas or scene may occupy only a small portion of the window. Recompute drawing dimensions and input coordinates when its container changes. Keep application state separate from drawing dimensions so resizing does not reset a session.

Use a dedicated container for charts. Label units and plot real samples in timestamp order. In animated scenes, pause unnecessary rendering while hidden, avoid multiple animation loops and release graphics resources when disposed. Provide touch interaction where relevant and a usable fallback when optional sensors are unavailable.

Consult the target profile for available stylesheets, bundled libraries, sensor hooks and scrolling behavior.
