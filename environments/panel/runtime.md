# Panel rendering and sensors

Use `settings.defaultSize` and `sizeOptions`. Named presets have a fixed size budget including padding and controls. In chat, nominal content boxes are 312 × 168 CSS px for small, 312 × 316 for medium and 492 × 316 for large, shrinking on narrow screens. Native card heights are 74sp for mini, 158sp for small and 328sp for medium and large. Use the available box rather than assuming CSS pixels and Android sp are interchangeable.

Use `defaultSize:'free'` for content-driven height (up to 560sp in the native card). Use `defaultSize:'dashboard'` for a full dashboard. Panel scrolls regular dashboard content. Standalone games fill the dashboard container at 100% width and height, without page scrolling. The WebView already accounts for host chrome. Inset only the controls. Keep bottom gameplay buttons and their hit areas at least 56 CSS px from the bottom and both sides, or farther for larger system safe areas. Preserve these margins in portrait and short landscape. Reflow controls on narrow screens. Scope CSS and selectors to the component. Opening or rendering a component must not send device commands.

Panel's creator preview allows accelerometer and gyroscope access for the draft frame. Availability still depends on the device and platform permissions. For orientation input, check for `DeviceOrientationEvent`, request permission from a user gesture where needed and listen for `deviceorientation` only during active play. Ignore invalid samples, recalibrate for a changed orientation and keep a touch alternative.

Signal active gameplay with `this.setGameActive(true)` on play or resume. Send `false` on pause, exit, hiding and disposal. Send transitions once. Respect the user's screen preference outside play.
