# HomeGenie scheduling

Where the active Server action contract supports one-time scheduling, append `/once-in/SECONDS` or `/once-at/YYYY-MM-DDTHH:mm` to a supported command route. The calendar form uses Server local time. The scheduler evaluates at minute boundaries.

Supported one-time requests include `Control.On`, `Control.Off`, `Control.Toggle` and `Programs.Run`. For example, a five-minute delay adds `/once-in/300` to the resolved route. Keep identical actions for different targets adjacent and use the exact same time expression so the host can group them.

Provide one localized action description per command in order when the adapter requests descriptions. Use the same short verb for grouped actions, omit targets and times, and leave the entry empty for immediate actions. Preserve the time returned by the host.

Use Scheduler for recurrence. Consult [Events and scheduler](../../knowledge/api/api-events.md) for the installed scripting surface. Checking whether a time matches an expression does not save a schedule. Avoid implementing a second repeating timer for an existing schedule.
