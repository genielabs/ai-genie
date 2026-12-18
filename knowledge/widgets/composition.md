# Composing HomeGenie widgets

HomeGenie widget sources run as zuix.js components inside a host. HG registers each saved component as a custom element. Author its controller as a class extending ControllerInstance.

Load a saved child with its confirmed absolute module path, e.g. await import('/widgets/repository/neon-district/lighting.module.js'), then mount its registered element <repository-neon-district-lighting></repository-neon-district-lighting> in the parent. Use an existing component or save the child first. The /widgets/ prefix is a host route; a widget author does not need to know where the host stores the files.

Children can inherit the enclosing module. Set the intended binding explicitly for a child serving a different device. Read roles from settings.boundModules via this.getBoundModule(role), and handle unbound roles. Bind companion programs to the confirmed module instead of hard-coding an installation-specific ID.

From a controller, this.apiCall(path, data, options).subscribe(...) uses the host connection. Inspect the response wrapper and release subscriptions and other owned resources in onDispose(). Save reusable widgets separately from placing them in a dashboard.

## Portable widget assets and this.resource

Keep news.html, news.css, news.js and optional news.module.js and news.i18n.json together. The news/ directory beside them holds the widget's assets and internal components recursively. With news/audio/01.wav and news/content/edition.json, use the following inside a HomeGenie-mounted controller.

    audio.src = this.resource('audio/01.wav');
    const response = await fetch(this.resource('content/edition.json'));

this.resource(relativePath) resolves a URL only. Pass a confirmed path without a leading slash, parent traversal or repeated widget name. Check response.ok before decoding, handle missing media, start playback on user interaction, stop media and abort requests on disposal. Use a blob URL for in-memory seeking when local file handlers lack range support. Revoke it after use.

A nested player at news/player.js with its own view and styles can be loaded by its component ID this.resource('player'). A HomeGenie-mounted player resolves this.resource('icons/play.svg') within news/player/. Native zuix z-load children do not inherit HomeGenie helpers. Resolve via zuix.getResourcePath(this.context.componentId) + '/icons/play.svg' inside a native class controller, or pass the resolved URL from the parent. Do not list internal players as separate library items.

Source authoring alone cannot attach binary files. For YoT, save the parent first, then add confirmed resources using Files in its widget editor. Keep the requested paths when revising. Single-widget export includes the same-name tree. Shared components outside it and live services remain dependencies. Do not assume a server path is available on an offline Panel.

For HG widget packages, reserve the root directory `programs/` for the bundled automation programs. Keep widget UI strings in the widget dictionary. The program settings use a separate dictionary.

For a portable HG program, keep translated labels in `program.i18n.json` inside `Data.GetFolder()`. Use a UTF-8 object keyed by locale with flat string keys, for example `{"en":{"Title":"News","Description":"Daily news","ConfigureOptions.Feed":"News feed"}}`. Match option names exactly. Keep usable defaults in the program source. Never key the dictionary by numeric program address or overwrite local edits during setup. Widget ZIP export includes this file automatically if present. Keep credentials and runtime data out of it.
