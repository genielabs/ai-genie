# Scheduler actions

## Bindings and templates

On HomeGenie Server, an event may define reusable times without any action. BoundDevices lists eligible device types. BoundModules holds the selected Domain and Address pairs. Resolve the requested targets before binding. An empty selection does not mean all devices. For a fixed operation choose a preset when possible. For example, the Turn on preset generates `$$.boundModules.on();`. Use explicit on/off for desired states.

Preset sequences can switch devices, change level or color, control thermostats, run programs, speak, pause, make HTTP requests or invoke Genie Command. Preserve command order and configured arguments. For “turn on the porch light every day half an hour after sunset”, bind the resolved light, use `@SolarTimes.Sunset+30` and Turn on under Every occurrence. The resulting routine needs no model at execution time.

## Isolated times and continuous slots

A slot matches every minute. YoT's preset template runs Time slot start on the first minute and Time slot end on the final matching minute. Every occurrence covers isolated times and interior minutes. An isolated time has neither a previous nor a next match. For a slot such as 23:20–03:15, put Turn on at the start and Turn off at the end. Midnight inside a continuous slot causes no extra switch.

In a custom Scheduler action, test adjacent minutes with `$$.onPrevious()` and `$$.onNext()`. This example handles only the two slot boundaries.

~~~js
const previous = $$.onPrevious();
const next = $$.onNext();
if (!previous && next) {
    $$.boundModules.on();
} else if (previous && !next) {
    $$.boundModules.off();
}
~~~

## Server JavaScript helpers

Scheduler actions use the server's `$$` host. `$$.boundModules` addresses the selected modules. `$$.modules` provides general module access. Evaluate conditions at execution time using current readings. Use `$$.program.run(name, options)` to run a program, `$$.program.say(message)` for speech, `$$.pause(seconds)` to pause a sequence and `$$.api.call(command, data)` for a supported API. Check the installed helper documentation for arguments.

`$$.data(key, value)` writes event-local working data and `$$.data(key)` reads it. It is held in memory. A registered `$$.onUpdate(handler)` can receive module updates outside scheduled minutes. Other available helpers include `$$.scheduler`, `$$.settings`, `$$.net`, `$$.serial`, `$$.tcp`, `$$.udp`, `$$.mqtt` and `$$.knx`. See [Events and scheduler](../api/api-events.md).

## Genie Command

Use the Genie Command preset when a task needs model judgment each time it runs. Select a configured background-capable provider or Default to resolve it at execution time. Name the intended devices in the request. Bindings neither grant permissions nor restrict model access. The selected Genie's saved context and capabilities apply. Allow for latency and provider usage.

The preset calls `System.Utility/AiGenie/Request.Execute` in the background and waits up to 600 seconds. A failed, cancelled or incomplete result interrupts the sequence. Check for partial effects before retrying. A request to create a routine and the future execution of that routine are separate operations.
