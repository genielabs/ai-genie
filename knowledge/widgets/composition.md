# Composing HomeGenie widgets

HomeGenie widget sources run as zuix.js components inside a host. HG registers each saved component as a custom element. Author its controller as a class extending ControllerInstance.

Load a saved child with its confirmed absolute module path, e.g. await import('/widgets/cyberpunk/lighting.module.js'), then mount its registered element <cyberpunk-lighting></cyberpunk-lighting> in the parent. Use an existing component or save the child first. The /widgets/ prefix is a host route; a widget author does not need to know where the host stores the files.

Children can inherit the enclosing module. Set the intended binding explicitly for a child serving a different device. Read roles from settings.boundModules via this.getBoundModule(role), and handle unbound roles. Bind companion programs to the confirmed module instead of hard-coding an installation-specific ID.

From a controller, this.apiCall(path, data, options).subscribe(...) uses the host connection. Inspect the response wrapper and release subscriptions and other owned resources in onDispose(). Save reusable widgets separately from placing them in a dashboard.
