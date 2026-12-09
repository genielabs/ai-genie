# Panel rendering and sensors

In Panel chat the nominal small, medium and big content boxes are 312 × 168, 312 × 316 and 492 × 316 CSS pixels. They can shrink. Measure the rendered container. Native card dimensions use a different coordinate system. Leave room for host controls.

The host provides local icon fonts and styles. Resolve `assets/styles/widget-ui.css` and `assets/styles/flex-layout-attribute.min.css` against the app base when required. For history on a supported bound meter, `Statistics.Field.GetData` takes a field, start and end in epoch milliseconds and a positive chart width. Inspect the returned samples before plotting.

Panel's creator preview allows accelerometer and gyroscope access for the draft frame. Availability still depends on the device and platform permissions. For orientation input, check for `DeviceOrientationEvent`, request permission from a user gesture where needed and listen for `deviceorientation` only during active play. Ignore invalid samples, recalibrate for a changed orientation and keep a touch alternative.

Signal active gameplay with `this.setGameActive(true)` on play or resume. Send `false` on pause, exit, hiding and disposal. Send transitions once. Respect the user's screen preference outside play.
