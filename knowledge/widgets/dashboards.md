# Dashboards and composite views

Decide whether the request concerns a card on an existing dashboard, a full dashboard component, or a program with a companion view. Preserve that choice when revising an existing object.

A full surface uses a controller instance field such as `settings = { defaultSize: 'dashboard', sizeOptions: [] };`. Include named roles in the same settings object. Keep role keys stable when translating labels. Two separately configurable lights need two roles, even when both accept the same device types.

For a room view, let the sensor and switch resolve independently. Render the sensor if present even when the switch is unbound. Disable the unavailable control and keep the layout usable. A reference image supplies composition and styling, never the room's current state.

For standalone games follow widgets.games. Keep the scene as large as the dashboard and fit gameplay and controls within it without page scrolling.

Size an embedded component from its parent slot. Use a single owner for scrolling and test narrow portrait, landscape and a short viewport. Avoid stealing page gestures outside interactive regions. Retain the current game or chart state across resizing.

Saving a reusable component and placing it on a dashboard are separate actions. Report only completed steps, including the actual destination when known.
