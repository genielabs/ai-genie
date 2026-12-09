# Program lifecycle and companion interfaces

Choose the smallest execution model that fits the request. A manual scene runs once per invocation. A subscriber registers its handlers once and stays available. A scheduled job should finish or define how overlapping invocations are handled.

1. Resolve inputs and validate options. Separate setup that may run repeatedly from one-time initialization.
2. Establish the initial output. Expose unavailable inputs explicitly and wait for evidence before publishing a measurement.
3. Handle relevant events or scheduled invocations. Keep long operations outside time-sensitive event handlers. Avoid an output retriggering its own producer.
4. On stop, release subscriptions and resources. Limit retries and waits. A restart should neither replay an old command nor multiply active handlers.

For a companion widget, define a small contract. For example, an automation counting active lamps might expose an integer property called `Overview.LightsOn`. Publish it after the initial count and after relevant changes. Bind the display to the installed program module. A missing reading is different from a count of zero.

Use the host's lifecycle and language reference for the implementation. A program running on a server can feed a dashboard rendered on a different device.
