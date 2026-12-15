# Interactive games

Use the format requested by the user. For an unspecified format, follow the target's default. Keep the existing format and language when revising unrelated behavior.

## Standalone dashboard layout

Fill the measured host box, even in a bounded preview. Keep the outer scene edge to edge. Avoid reserved toolbar space, viewport fractions, height caps, minimum pixel heights, card margins and rounded outer corners. Do not request browser fullscreen. Embedded games retain the requested widget size.

Example for a host with a definite height and an HTML root named .game containing a .stage and an overlaid .controls row:

```css
:host { display: block; width: 100%; height: 100%; }
.game { position: relative; width: 100%; height: 100%;
        box-sizing: border-box; overflow: hidden; }
.stage { position: absolute; inset: 0; }
.controls { position: absolute; display: flex; justify-content: space-between;
            left: max(56px, env(safe-area-inset-left, 0px));
            right: max(56px, env(safe-area-inset-right, 0px));
            bottom: max(56px, env(safe-area-inset-bottom, 0px)); pointer-events: none; }
.controls button { pointer-events: auto; touch-action: none; }
.stage canvas { position: absolute; inset: 0; display: block; width: 100%; height: 100%; }
```

Inset only the controls. Keep bottom gameplay buttons and their hit areas at least 56 CSS px from the bottom and both sides, or farther for larger system safe areas. Preserve these margins in portrait and short landscape. Reflow controls on narrow screens. Fit square boards inside the stage without stretching them. Extend scenery through spare space. Compact the HUD or move controls beside the board on short screens. Keep play and controls visible without page scrolling.

Observe the stage with ResizeObserver. On positive sizes update canvas resolution, camera projection, renderer, postprocessing and pointer mapping together. Check portrait, short landscape and rotation.

## Gameplay

Define an understandable goal, input, feedback, ending and restart. Keep play possible without connected devices. Provide touch controls when tilt is unavailable. Map input to the measured play area after resizing.

Separate game state from rendering. Keep score, elapsed play time and progress when the viewport changes. Pause timers, animation frames and sensor listeners while hidden. Reset the frame time on resume to avoid a large jump. Closing a view must release its resources.

If a real device is part of the requested experience, bind it explicitly. Trigger the requested effect once on the relevant state transition. Opening a preview, re-rendering a score or restoring saved state should never repeat a physical action.
