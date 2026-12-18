# Program lifecycle and companion interfaces

For HG automation programs, the setup field runs repeatedly. Declare all options and features together inside a single Program.Setup callback (C# example: `Program.Setup(() => { Program.AddOption(...); });`). Keep Program.Run(...) and trigger conditions outside it. Only the callback reconciles obsolete options.
For a portable HG program, keep translated labels in `program.i18n.json` inside `Data.GetFolder()`. Use a UTF-8 object keyed by locale with flat string keys, for example `{"en":{"Title":"News","Description":"Daily news","ConfigureOptions.Feed":"News feed"}}`. Match option names exactly. Keep usable defaults in the program source. Never key the dictionary by numeric program address or overwrite local edits during setup. Widget ZIP export includes this file automatically if present. Keep credentials and runtime data out of it.


Choose the smallest execution model that fits the request. A manual scene runs once per invocation. A subscriber registers its handlers once and stays available. A scheduled job should finish or define how overlapping invocations are handled.

1. Resolve inputs and validate options. Separate setup that may run repeatedly from one-time initialization.
2. Establish the initial output. Expose unavailable inputs explicitly and wait for evidence before publishing a measurement.
3. Handle relevant events or scheduled invocations. Keep long operations outside time-sensitive event handlers. Avoid an output retriggering its own producer.
4. On stop, release subscriptions and resources. Limit retries and waits. A restart should neither replay an old command nor multiply active handlers.

For a companion widget, define a small contract. For example, an automation counting active lamps might expose an integer property called `Overview.LightsOn`. Publish it after the initial count and after relevant changes. Bind the display to the installed program module. A missing reading is different from a count of zero.

Use the host's lifecycle and language reference for the implementation. A program running on a server can feed a dashboard rendered on a different device.
