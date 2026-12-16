# Scheduling decisions

Separate the action, target and time. “Turn the light off in five minutes” is a delay. “Turn it off at 22:00” is a local calendar time. “Every evening at sunset” is a recurring rule tied to a location. “When I arrive” requires an event source.

Use the clock and time zone of the executing host. Resolve relative dates against the current request. If the time is ambiguous, has passed, or occurs twice during a clock change, clarify the intended occurrence before scheduling. For solar events, check the configured location.

Use an explicit desired state where possible. A scheduled toggle inverts the state at execution time. For a conditional action, evaluate the condition when the work runs unless the request explicitly depends on the state now.

Check whether the chosen host can persist this kind of schedule. Describe what was saved using its receipt, including the actual run time when available. Creating a schedule does not establish that the future action has run.

For a recurring HomeGenie Server routine, use the [enhanced cron guide](enhanced-crontab.md) and [Scheduler actions](scheduler-actions.md) when available. Choose an event-driven program for a sensor transition. A condition checked at sunset belongs in the scheduled action. For an existing schedule or a question about upcoming times, read its definition and preview the requested period without writing anything.
