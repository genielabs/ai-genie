# HomeGenie Server

HomeGenie Server runs automation programs and exposes modules, events, schedules and APIs. Its web interface may render in YoT and another client such as Panel may use the same server. Choose the rendering profile separately.

In Server chat, shared information and allowed actions are independent. If the host exposes context lookup, request only the required program or widget sources, module metadata or parameter values. Check the current host contract for response formats, limits and supported actions.

Server programs have Setup, Main and Context sections. Setup can be evaluated repeatedly. Put one-time configuration inside `Program.Setup`. For a persistent event listener, register handlers in Main and use `Program.GoBackground()`. For a persistent loop, check `Program.IsRunning` and use interruptible `Pause` calls.

In C#, assign a string to `Program.Parameter("name").Value` or `m.Parameter("name").Value` on a module helper for a silent update. A parameter lookup may create a missing property. Check `m.HasParameter(name)` before reading optional module fields. Use `Program.Emit` or the module helper's `Emit` to notify listeners.

Consult the installed scripting reference for signatures and language conventions. Compilation confirms syntax and types. Check runtime output separately before reporting that data is available.
