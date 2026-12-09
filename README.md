# AI Genie

Shared knowledge base and core instructions for AI Genie across HomeGenie Server, YoT and Panel, independent of the underlying language model.

This first draft contains English reference material for hosts and model adapters to use. It has no runtime dependencies. HomeGenie Server and Panel still use their own bundled prompts.

## Reading the catalog

[manifest.json](manifest.json) lists stable topic IDs, relative UTF-8 Markdown paths and summaries. The ordered `core` list names the common starting documents. Load additional topics according to the task and execution environment. Topic IDs describe knowledge and confer no permissions.

A host supplies the actual capabilities, user preferences, current data, access checks, tool definitions and response format. Keep installation data, credentials and chat history outside this repository. A model provider can change without changing the domain knowledge.

## Topics

### Core instructions

- [AI Genie](core/identity.md) — Role, language and host boundaries.
- [Working with the user](core/behavior.md) — Intent, evidence, execution and feedback.

### HomeGenie concepts

- [HomeGenie concepts](knowledge/homegenie/concepts.md) — Modules, properties, events, programs, schedules and widgets.
- [Resolving modules and reading state](knowledge/homegenie/modules.md) — Names, connections, exact IDs, units and missing values.
- [Device commands](knowledge/homegenie/commands.md) — Common operations, ranges and confirmation semantics.

### Automation

- [Designing an automation](knowledge/automation/principles.md) — Triggers, efficient state updates, events and lifecycle.

### Widgets

- [Widget fundamentals](knowledge/widgets/fundamentals.md) — Shared zUIx component structure and lifecycle for YoT and Panel.
- [Bindings and real data](knowledge/widgets/bindings.md) — Selectable roles, initial readings, subscriptions and interactions.
- [Layout and graphics](knowledge/widgets/layout.md) — Widget sizes, dashboards, charts, interactive scenes and animation.

### Environment profiles

- [HomeGenie Server](environments/server.md) — Server automation, execution, context and program properties.
- [YoT](environments/yot.md) — Browser widgets, presentation mode, local assets and previews.
- [HomeGenie Panel](environments/panel.md) — Android connectors, local previews, editing and game lifecycle.

## Choosing references

Start each example with the two core documents.

| Request | Additional topics | Expected result |
| --- | --- | --- |
| “How would I turn off the kitchen lights?” | `homegenie.commands` | Explain the operation without dispatching a command. |
| “Turn off Desk” with two matching connections | `homegenie.modules`, `homegenie.commands`, `environment.panel` | Ask which connection or room identifies the target. |
| “Show temperature on my Android dashboard” | `widgets.fundamentals`, `widgets.bindings`, `widgets.layout`, `environment.panel` | Bind an available sensor and show missing readings honestly. |
| “Build a Server automation with a browser control” | `automation.principles`, `environment.server`, `widgets.fundamentals`, `widgets.bindings`, `environment.yot` | Align the program output and the browser binding. |
| “Why did my lamp turn on?” | `homegenie.modules`, `automation.principles` | Use available evidence and state what remains unknown. |

## Editing guidelines

Keep shared concepts in one place. Add platform-specific details only to the appropriate profile. Keep topic IDs stable across revisions and update the catalog when a topic changes. Use examples that work without real installation identifiers.

This draft covers the first shared topics. The complete scripting API catalog, asset inventories, provider-specific protocols, packaging and integration are outside this first edition.
