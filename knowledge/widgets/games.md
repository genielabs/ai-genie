# Interactive games

Use the format requested by the user. For an unspecified format, follow the target's default. Keep the existing format and language when revising unrelated behavior.

Define an understandable goal, input, feedback, ending and restart. Keep play possible without connected devices. Provide touch controls when tilt is unavailable. Map input to the measured play area after resizing.

Separate game state from rendering. Keep score, elapsed play time and progress when the viewport changes. Pause timers, animation frames and sensor listeners while hidden. Reset the frame time on resume to avoid a large jump. Closing a view must release its resources.

If a real device is part of the requested experience, bind it explicitly. Trigger the requested effect once on the relevant state transition. Opening a preview, re-rendering a score or restoring saved state should never repeat a physical action.
