# Server scripting API index

These are Server scripting references. For browser or Android controllers use the widget topics. For real device addresses and supported operations consult the installation.

Read the [programming guide](automation.md) with the selected topic. Each topic in the catalog lists its dependencies. A Markdown link alone does not supply the linked text to the model.

- [Module selection and values](api-modules.md) — `api.modules`. Module selectors, properties, commands, statistics and readings.
- [Program lifecycle and configuration](api-programs.md) — `api.programs`. Program options, features, state and actions.
- [Events and scheduler](api-events.md) — `api.events`. Event handlers, schedules and solar times.
- [Data, settings and store](api-storage.md) — `api.storage`. Persistence, options and stored data.
- [HTTP and local API calls](api-network.md) — `api.network`. Web requests and host services.
- [MQTT, KNX, TCP, UDP and serial](api-protocols.md) — `api.protocols`. Communication helpers and protocol clients.

Signatures are sourced from HomeGenie's Doxygen export. The installed version governs availability. Check overloads and actual return types before using a method. If behavior is undocumented, ask for more evidence rather than inventing semantics.
