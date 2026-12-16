# Device commands

Choose a supported operation for the resolved device. The host supplies the exact address format, argument encoding and permitted command set. This table describes common meanings.

## Module settings and automatic turn off

On HomeGenie Server, to configure a module setting such as a light’s auto off timeout in seconds, resolve the device ID and call `list_module_features` first. Use the exact key, units and constraints returned by the module. To set an existing checkbox (On or Off) or bounded slider on explicit request, use the server's `api_call` command `HomeAutomation.HomeGenie/Config/Modules.ParameterSet/<domain>/<address>/<key>/<value>` when available. The executor verifies the change. Never guess a parameter or enable a separate feature implicitly. A persistent timeout differs from a one-time delayed command.

## Cameras and resource discovery

For a camera (VideoInput), the standard still image API is `/api/{domain}/{address}/Camera.GetPicture`. Resolve the actual module first. To answer a visual question in chat, use `read_module_resource` with its exact `id` when available. The host retrieves the image directly. No preliminary parameter read is needed. Describe only what the returned image shows. A command receipt, system snapshot or URL is not an image.

For unfamiliar modules, inspect public parameters with `search_parameter` without terms, then read relevant values with `read_parameter`. A parameter such as `VideoOutput.SnapshotURL` may identify a resource. Use `read_module_resource` with `id` and `parameter` when available. For settings use `list_module_features` where supported.

## Direct device commands

| Operation | Meaning |
| --- | --- |
| `Control.On`, `Control.Off` | Request a specific power state. |
| `Control.Toggle` | Invert the state once when inversion is the intent. |
| `Control.Level/<percent>` | Set dimmer brightness from 0 to 100 percent. Direct HG API call: `<domain>/<address>/Control.Level/30`. In a widget with a resolved dimmer, use `dimmer.control('Control.Level', '30')` from the input handler. The reported `Status.Level` ranges from 0 to 1. |
| `Control.ColorHsb` | Set hue, saturation and brightness as fractions from 0 to 1. |
| `Thermostat.ModeSet` | Select a supported operating mode. |
| `Thermostat.SetPointSet` | Change a supported setpoint with the appropriate temperature and unit. |

Prefer an explicit state for “turn off.” A retry of Toggle could undo the first request. For “turn off any lights still on,” inspect current state first. Include lights exposed as dimmers or color devices where appropriate.

Mode names and setpoint types can differ. Check the supported setpoint types independently. Never derive them by copying the mode list.

A local state update may precede the device report. If the host only confirms dispatch, say that the request was sent. If the host provides a later observed value, use that evidence to describe the actual state.
