# Source notes for 0.1.0

This catalog describes the source revisions below. It does not contain any installation's live configuration. Later releases of a host may expose different APIs.

## HomeGenie Server and YoT

The [enhanced cron](knowledge/automation/enhanced-crontab.md) and [Scheduler actions](knowledge/automation/scheduler-actions.md) topics follow the [Scheduler guide](https://homegenie.it/server/automation/scheduler/), Server's SchedulerService, SchedulerScriptingEngine and Automation handler, and the YoT wizard and preset actions. Use weekdays 0–6 for portability. The Server tests exercise slot boundaries, named schedules, offsets, filters and multi-day previews.

The baseline is [HomeGenie fd354752](https://github.com/genielabs/HomeGenie/tree/fd354752591d7af34836effd7ab8348503269799/assets/build/all/data/ai/skills). The shared concepts and runtime profiles consolidate the core, Genie and orchestration skills, the widget guides and the scheduling reference. The [programming guide](knowledge/api/automation.md) adapts the Server automation reference. The chat action contract and the compact text protocol remain host responsibilities.

The six topic files linked from the [API index](knowledge/api/api-index.md) are snapshots of the generated Doxygen references in `homegenie-core/references/`. The upstream generator is [generate-ai-api-reference.py](https://github.com/genielabs/HomeGenie/blob/fd354752591d7af34836effd7ab8348503269799/assets/deploy/linux/Doxy/generate-ai-api-reference.py). Refresh them together from a reviewed Server revision, normalize trailing whitespace only and preserve their generated content, update the revision here and review signature changes. The index and programming guide are maintained separately.

## HomeGenie Panel

The Panel baseline is 2.0.12, revision `7109f21811c641bd0542448479cf0223361a06c9`. References include `creator/widget-environment.md`, `WidgetCreatorModel.java`, `WidgetEnvironmentGuide.java`, `GenieDeviceCommands.java`, the preview frame setup and the trial orientation example. The device profile follows the direct command validator where the older thermostat prompt lists additional setpoint types.

## Verification scope

Catalog checks cover paths, headings, links, dependency resolution, target compatibility and packaging. Code fragments illustrate API usage. Their behavior in the live hosts belongs to the Server and Panel integration milestones. Keep generated or inferred examples clearly separate from observations of an installation.
