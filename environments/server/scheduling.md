# HomeGenie scheduling

Where the active Server action contract supports one-time scheduling, append `/once-in/SECONDS` or `/once-at/YYYY-MM-DDTHH:mm` to a supported command route. The calendar form uses Server local time. The scheduler evaluates at minute boundaries.

Supported one-time requests include `Control.On`, `Control.Off`, `Control.Toggle` and `Programs.Run`. For example, a five-minute delay adds `/once-in/300` to the resolved route. Keep identical actions for different targets adjacent and use the exact same time expression so the host can group them.

Provide one localized action description per command in order when the adapter requests descriptions. Use the same short verb for grouped actions, omit targets and times, and leave the entry empty for immediate actions. Preserve the time returned by the host.

Use Scheduler for recurrence. Consult [Events and scheduler](../../knowledge/api/api-events.md) for the installed scripting surface. Checking whether a time matches an expression does not save a schedule. Avoid implementing a second repeating timer for an existing schedule.

## Recurring events

For a recurring request, read `automation.enhanced-crontab` for times and `automation.scheduler-actions` for bindings, presets and JavaScript. Resolve existing schedules and target modules before suggesting changes. Reuse an exact event name only for an intended update. Check that the selected host offers the required tools and permissions. If saving is unavailable, give the expression, bindings and action as a proposal for the Scheduler wizard. Never send a scheduling API as a device command or substitute a one-time action for a recurring request.

## Preview and persistence

A Server API client can call `HomeAutomation.HomeGenie/Automation/Scheduling.ListOccurrences/{hours}/{start}/{expression}`. Use a positive number of hours and server-local start such as `2026-12-20 00:00:00`. Encode each path segment once for HTTP, including slashes in cron steps and literal plus signs in offsets. Supply the expression to preview it without saving. Omitting it lists scheduled events in the window. Convert Occurrences from Unix milliseconds to server time. For compatibility with older hosts, preview slots one local calendar day at a time. Check both sides of midnight and days with daylight saving changes.

For an edit, read Scheduling.Get first. Preserve the existing Name, bindings, action, enabled state and unrelated wizard fields. Scheduling.Add and Scheduling.Update both upsert by Name. Data is serialized wizard JSON. Keep it consistent with CronExpression and Script. The wizard uses itemType 1 for standard, 2 for date range, 3 for enhanced cron and 4 for one-time, with action.type none, template or script. A one-time event also needs its full date in Data. Use the host's supported save operation and check its result. A preview only checks times. Report a saved change only after confirmation, and distinguish the next occurrence from an action already executed.
