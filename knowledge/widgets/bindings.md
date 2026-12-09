# Bindings and real data

Use `this.boundModule` for the primary module where applicable. For independently selectable devices, declare stable role names in `settings.boundModules` and resolve them with `this.getBoundModule(role)`. Supply useful labels and filters that match the required device type or field.

Read the current field with `module.field(key)`. Render the initial reading explicitly, then observe changes with `this.subscribe(field, handler)`. Check for missing modules and fields before using them. Show unavailable values clearly and disable controls that have no valid target.

For example, a room card might bind a temperature sensor and a lamp separately. Replacing the lamp should leave the sensor binding intact. The button requests a change on the lamp. The displayed lamp state follows its reported level.

Keep simulated preview data separate from live readings. Preserve existing roles and references when editing. A screenshot can establish a layout, but a number visible in it is not a live input.
