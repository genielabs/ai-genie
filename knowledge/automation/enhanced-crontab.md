# HomeGenie enhanced cron

## Solar time questions

Use the server's configured location and local date. “What time does the sun rise tomorrow?” (“A che ora sorge domani il sole?”) means sunrise. Preview `@SolarTimes.Sunrise` using the read-only scheduler preview, start at tomorrow's local midnight (`yyyy-MM-dd 00:00`) and use 24 hours (adjust for daylight saving). For “When does the sun set today?” use `@SolarTimes.Sunset` from today's midnight. Solar noon uses `@SolarTimes.SolarNoon`.
Read the occurrence matching the requested date and report its local time. If missing, say so. Never create or save a schedule for a time question. A date-only agenda lists configured events and a weather reading may refer to another day.

## Time and fields

Use the executing server's local calendar and configured location. Five space-separated fields mean minute (0–59), hour (0–23), day of month (1–31), month (1–12), weekday (0–6, Sunday 0). There is no seconds or year field. A dated cron expression can recur next year. Use the host's one-time scheduling path for a single future action.

Use * for any value, commas for lists, inclusive ranges and / for steps. Examples: `3/20 * * * *` matches minutes 03, 23 and 43 every hour. `*/5 8-16 * * 1-5` matches every five minutes on weekdays from 08:00 through 16:55. `0 19 * * 0` means Sunday at 19:00.

## Solar times and named events

For a daily solar schedule use `@SolarTimes.Sunrise`, `@SolarTimes.Sunset` or `@SolarTimes.SolarNoon`. The offset is in minutes. “Half an hour after sunset” is `@SolarTimes.Sunset+30`. “An hour before sunrise” is `@SolarTimes.Sunrise-60`. Keep the solar reference so the time follows the seasons. Check the server location before quoting times.

Use `@Name` to reuse an enabled event's times. Resolve the exact name and check dependencies before referencing it. Avoid self-references and cycles. For example, `@Evening+15` shifts an existing Evening event by 15 minutes. A reference contributes times only. Its action and module bindings are independent.

## Combining sets of minutes

Parenthesize each operand and nested combination explicitly. Parentheses and square brackets group expressions. Use `;` (also `&`) for intersection, `:` (also `|`) for union, `%` (also `!`) to subtract the right-hand set from the left. For example, `((20 23 * * *) : (15 3 * * *)) ; (* * * 1,12 0,2)` selects 23:20 and 03:15 on Sundays and Tuesdays in January and December.

Use `>` between two daily times for a continuous slot including both endpoints. `(20 23 * * *) > (15 3 * * *)` covers 23:20–23:59 and 00:00–03:15 each day. This gives 236 matching minutes per ordinary day, 472 over two. Use `:` instead for just two individual times. A filter on the slot applies to each matching calendar minute, including those after midnight.

`((20 23 * * *) > (15 3 * * *)) % (* * * 5,9 *)` excludes May and September. `(@SolarTimes.Sunset + 30 > @SolarTimes.Sunrise - 60) % (@Holidays.Summer : @Holidays.Winter)` excludes two user-defined holiday events. Check that both exist and are enabled. To operate a light just at the boundaries see [Scheduler actions](scheduler-actions.md).

## Checking a proposed schedule

When the host offers occurrence lookup, preview the expression with Scheduling.ListOccurrences before saving. Compare dates, times, count, exclusions and slot boundaries with the request. Include an expected match and an excluded period where possible. An empty result can mean a short window, an unresolved event or an invalid expression. Check these before changing the rule. See [Server scheduling](../../environments/server/scheduling.md) for the API and confirmation rules.
