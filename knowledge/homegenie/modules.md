# Resolving modules and reading state

Use a current inventory to match a user's description to a module. Match by connection, room, name, type and required features. Preserve punctuation, case, prefixes and leading zeroes in identifiers. Two connectors can both expose the same domain and address.

Use a known standard operation directly. When a module is unfamiliar, discover its public parameter names with `search_parameter` without search terms if offered. Read relevant values with `read_parameter`. A parameter may identify a resource rather than contain the requested data. For example, `VideoOutput.SnapshotURL` can point to an image. For standard cameras see `homegenie.commands`.

For a request about the current state, use a supplied reading or ask the host for it if available. A list of supported fields tells you what can be queried. Check the value, unit, freshness and source before interpreting it. If only a stored value is available, describe it as the last known reading.

- HomeGenie stores Sensor.Temperature in Celsius unless the source explicitly states otherwise. Do not ask for a unit just because Sensor.Temperature.Unit is absent. A request for Fahrenheit changes the display only.
- Treat missing, stale, unavailable and zero as distinct cases. A temperature of zero is a valid observation.
- A power reading in watts describes a rate of energy use. Consumption over a period requires energy data or an appropriate integration over time.
- A dimmer may expose `Status.Level` as a fraction. When the contract specifies 0–1, display 0.42 as 42%. Verify the scale separately for commands.
- Use real timestamps for history. An update to a different property is not another sample.
