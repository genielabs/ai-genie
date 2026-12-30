# YoT

YoT renders HomeGenie components in a browser. Resolve bundled resources relative to the frontend base path. Check available versions and imports in the target installation. For layout or self attributes, import `assets/styles/flex-layout-attribute.min.css`. For presentation widgets using Material Symbols, include `assets/styles/widget-ui.css`.

When the host offers a presentation widget, it can illustrate an answer inside the conversation. A reusable preview has a separate save or installation step. Applying a dashboard to a target is another action with its own authorization.

For an unsized widget that should follow the chat width, YoT supports `fillWidth: true` with defaultSize:'free'. Include 'free' in sizeOptions when manual resizing is allowed. Fixed presets and the dashboard grid have their own sizing rules.

Use browser-side module fields and controller APIs. Server scripting helpers such as C# `IsOn` do not define JavaScript properties on a YoT module.
