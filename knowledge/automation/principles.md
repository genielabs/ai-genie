# Designing an automation

First identify the trigger, input values, decision and desired effect. Check whether an existing program or schedule already handles the task. Reuse it if appropriate and preserve its configuration.

Prefer a state change event for “when” and a schedule for “at.” Use periodic reads when the source or requested sampling behavior calls for them. Choose an interval appropriate to the task. Consider CPU, memory and network cost on small hosts such as Raspberry Pi.

Keep bookkeeping local or update a property silently when the runtime supports it. Publish an event when a consumer needs it. For a live display, supply an initial value and publish meaningful changes or requested samples. Preserve repeated events that represent distinct actions, such as two button presses.

Avoid triggering a program recursively through its own output. Release listeners, timers and other owned resources when stopped. Verify that restarting the program does not double its subscriptions.

For a program with a companion interface, agree on property names, units, initial availability and supported actions. Bind to the actual instance supplied by the host. Avoid assumptions about program IDs assigned during installation.
