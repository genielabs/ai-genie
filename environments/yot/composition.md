# Composing YoT dashboards

Use the installed widget path and its registered custom element. YoT loads a saved widget module from the Server root. For example, when the corresponding component exists, `/widgets/cyberpunk/lighting.module.js` registers `<cyberpunk-lighting>`. Keep the leading slash for this route. Bundled frontend libraries instead resolve against the frontend base.

A child with no module override can inherit its enclosing module. Set the intended module explicitly when the child's role differs. Use a confirmed program module address for a companion automation. Avoid coupling a shared dashboard to an installation-specific numeric ID.

Use the frontend controller's `this.apiCall(path, payload)` observable for documented host APIs and inspect the response wrapper. The backend scripting object `Api` is separate. When available, `refresh:active` and `refresh:inactive` are host activation signals. Combine activation with document visibility and viewport intersection.

A saved widget can exist without being placed on a dashboard. Confirm placement separately and use the exact destination returned by the host.
