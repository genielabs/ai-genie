# Device commands

Choose a supported operation for the resolved device. The host supplies the exact address format, argument encoding and permitted command set. This table describes common meanings.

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
