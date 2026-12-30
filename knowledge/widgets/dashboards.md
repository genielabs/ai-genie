# Dashboards and composite views

Decide whether the request concerns a card on an existing dashboard, a full dashboard component, or a program with a companion view. Preserve that choice when revising an existing object.

## Hybrid widgets

When the same component should work as a card and as an entire dashboard, declare both capabilities in a literal controller field.

```js
settings = {
  defaultSize: 'large',
  sizeOptions: ['small', 'medium', 'large'],
  dashboard: true
};
```

Keep the normal card sizes in `sizeOptions`. Use 'free' for content-driven sizing. The empty string is its legacy alias. The host offers **Add to dashboard** for a card and **Create dashboard** for a dedicated page. Only the dedicated page receives `configuration.size === 'dashboard'`. Use `this.context.options().dashboardPage` to detect the live dashboard surface. A preview can have the dashboard size without being a live page.

Reuse the same view, module bindings and subscriptions. On the full page, size the root to `var(--dashboard-page-height, 100%)` and adapt the layout to the available width and height. For example, a weather station can stack readings in portrait and place them side by side in landscape. Verify both orientations and each supported card size.

## Dashboard-only components

A dedicated dashboard uses a controller instance field such as `settings = { defaultSize: 'dashboard', sizeOptions: [] };`. Include named roles in the same settings object. Keep role keys stable when translating labels. Two separately configurable lights need two roles, even when both accept the same device types.

For a room view, let the sensor and switch resolve independently. Render the sensor if present even when the switch is unbound. Disable the unavailable control and keep the layout usable. A reference image supplies composition and styling, never the room's current state.

For standalone games follow widgets.games. Keep the scene as large as the dashboard and fit gameplay and controls within it without page scrolling.

Size an embedded component from its parent slot. Use a single owner for scrolling and test narrow portrait, landscape and a short viewport. Avoid stealing page gestures outside interactive regions. Retain the current game or chart state across resizing.

Saving a reusable component and placing it on a dashboard are separate actions. Report only completed steps, including the actual destination when known.
