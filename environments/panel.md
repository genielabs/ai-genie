# HomeGenie Panel

Panel can work without a HomeGenie Server. Preserve the connector ID alongside domain and address for device actions. Check the connector and device capabilities before selecting a command. A room name is a hint, not a unique identifier.

Panel's creator can preview a component with disposable demo modules. A saved component can bind to configured connections. In an edit session, preserve existing binding IDs, dashboard references, translations and local assets. Keep edits separate from direct device operations.

For generated components, use documented bundled assets and dynamic imports relative to `document.baseURI` within controller methods. Avoid external dependencies and native bridge calls. Respect the card frame, wallpaper and available content area.

For new games in Panel, default to a dashboard unless the user asks for a different format. Keep the existing format during revisions. See [Panel rendering and sensors](panel/runtime.md) for activity signals and [connections](panel/devices.md) for device commands.

For widget examples see [bindings](panel/bindings.md), [charts and power history](panel/history.md) and [bundled assets](panel/assets.md).
