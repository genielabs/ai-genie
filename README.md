# AI Genie

Shared knowledge and core instructions for AI Genie across HomeGenie Server, YoT and HomeGenie Panel.

**0.2.20** corrects the statistics API paths and explains how to check meter history before calculating energy consumption. The package contains 46 Markdown topics and a [catalog](manifest.json). It runs no programs and changes no installed prompts. Server and Panel each ship an offline copy. The hosts decide which tools and provider capabilities are available. See the [roadmap](ROADMAP.md) for integration status.

## Shared tool and prompt contracts

The [shared tool schemas and parameter notes](contracts/tools.json), [Panel Scheduler tools](contracts/panel-tools.json) and the prompt fragments in
`contracts/` are source files for Server and Panel. They are separate from the searchable KB.
The [compatibility cases](contracts/cases.json) use Server IDs. Panel prefixes the connector ID
before dispatch. Hosts retain device permissions, supported commands, module types, provider
transport and execution. Server also owns its automation and goal protocol. Panel owns its
component response format and local lifecycle rules.

Run these commands from this repository to generate a reviewable snapshot and check both checkouts.

```sh
python3 tools/contracts.py dist/contracts
python3 tools/contracts.py --check-server ../HomeGenie --check-panel ../homegenie-panel
```

To run the same read-back examples in both host test suites, set
`AI_GENIE_CONTRACT_CASES` to the absolute path of `contracts/cases.json` before running
`AiGenieKnowledgeTest` and `GenieDevicesCheck`. These checks use in-memory modules.

* Panel uses `panel/GenieContract.java` in the app's `com.glabs.homegenieplus.utility` package.
* Server uses the two defaults under `data/programs/583/`. Keep the stock 940 chat template
  in sync for first-run migration. In the 583 script context in `homegenie-base/programs.xml`,
  replace the marked block with `server/contract.cs.txt` and refresh the program checksum in
  the base and ML/AI packages when the script changes. Never overwrite an installed user's prompts.
* The exporter writes only to the staging directory. Review and commit host copies with the
  consuming code. Both hosts work offline without this checkout. The KB release ZIP is unchanged.

## Using the catalog

1. Read the UTF-8 manifest at the archive root. Check `schemaVersion` for reader compatibility and `version` for the content release. This release uses schema 1.
2. Start with `core` in order. Select other topics by stable `id`, `title` and `summary`. Treat `path` as relative to the manifest. Each topic's `environments` lists applicable targets. A topic does not grant capabilities or authorize actions.
3. For each requested topic, visit its `requires` in order before including the topic itself. Include each ID once. Reject unknown IDs, broken dependencies, cycles and incompatible targets. Markdown links are reading aids and do not load content automatically.
4. Distinguish the execution target from the client making the request. For example, a Panel user requesting a Server program and a local card needs two selections, one for `server` and one for `panel`. Keep their API scopes distinct and deduplicate the core.
5. The host supplies live context, user preferences, available tools and response formatting. Keep credentials, personal history and live device inventories out of the bundle. Enforce access checks in the host.

## Choosing references

| Request | Target and suggested topics | Expected result |
| --- | --- | --- |
| “How do I turn off the kitchen lights?” | Any, `homegenie.commands` | Explain without dispatching a command. |
| “Turn off Desk” with two matching connections | Panel, `panel.devices` | Resolve the target before acting. |
| “Show the room temperature” | Panel or YoT, `examples.temperature` | Render zero correctly and distinguish it from a missing reading. |
| “Count active lights every evening” | Server, `examples.lights` and `server.scheduling` | Separate the manual scene from its recurrence. |
| “Show a server calculation on a browser dashboard” | Server, `server.scripting` and YoT, `yot.composition` | Match property names and units across both components. |

## Topic directory

### Core

- [AI Genie](core/identity.md) — `core.identity`
- [Working with the user](core/behavior.md) — `core.behavior`

### HomeGenie

- [HomeGenie concepts](knowledge/homegenie/concepts.md) — `homegenie.concepts`
- [Resolving modules and reading state](knowledge/homegenie/modules.md) — `homegenie.modules`
- [Device commands](knowledge/homegenie/commands.md) — `homegenie.commands`
- [Properties, events and freshness](knowledge/homegenie/events.md) — `homegenie.events`

### Automation

- [Designing an automation](knowledge/automation/principles.md) — `automation.principles`
- [Program lifecycle and companion interfaces](knowledge/automation/lifecycle.md) — `automation.lifecycle`
- [Scheduling decisions](knowledge/automation/scheduling.md) — `automation.scheduling`

### Widgets

- [Widget fundamentals](knowledge/widgets/fundamentals.md) — `widgets.fundamentals`
- [Bindings and real data](knowledge/widgets/bindings.md) — `widgets.bindings`
- [Layout and graphics](knowledge/widgets/layout.md) — `widgets.layout`
- [Dashboards and composite views](knowledge/widgets/dashboards.md) — `widgets.dashboards`
- [Graphics, charts and animation](knowledge/widgets/graphics.md) — `widgets.graphics`
- [zuix.js widget recipes](knowledge/widgets/zuix.md) — `widgets.zuix`
- [Interactive games](knowledge/widgets/games.md) — `widgets.games`

### Environment profiles

- [HomeGenie Server](environments/server.md) — `environment.server`
- [YoT](environments/yot.md) — `environment.yot`
- [HomeGenie Panel](environments/panel.md) — `environment.panel`
- [HomeGenie scheduling](environments/server/scheduling.md) — `server.scheduling`
- [Coordinating programs with AI Genie](environments/server/orchestration.md) — `server.orchestration`
- [Panel connections and controls](environments/panel/devices.md) — `panel.devices`
- [Panel rendering and sensors](environments/panel/runtime.md) — `panel.runtime`
- [Panel widget assets](environments/panel/assets.md) — `panel.assets`
- [Panel charts and power history](environments/panel/history.md) — `panel.history`
- [Panel widget bindings](environments/panel/bindings.md) — `panel.bindings`
- [Composing HomeGenie widgets](knowledge/widgets/composition.md) — `widgets.composition`
- [Composing YoT dashboards](environments/yot/composition.md) — `yot.composition`
- [HomeGenie automation programming reference](knowledge/api/automation.md) — `server.scripting`

### Server API catalog

- [Server scripting API index](knowledge/api/api-index.md) — `api.index`
- [Module selection and values](knowledge/api/api-modules.md) — `api.modules`
- [Program lifecycle and configuration](knowledge/api/api-programs.md) — `api.programs`
- [Events and scheduler](knowledge/api/api-events.md) — `api.events`
- [Data, settings and store](knowledge/api/api-storage.md) — `api.storage`
- [HTTP and local API calls](knowledge/api/api-network.md) — `api.network`
- [MQTT, KNX, TCP, UDP and serial](knowledge/api/api-protocols.md) — `api.protocols`

### Examples

- [Example — a room temperature card](examples/temperature.md) — `examples.temperature`
- [Example — count active lights](examples/lights.md) — `examples.lights`

## Experimental knowledge lookup

Search the reference for one environment with English terms in any order. The helper builds a local index and returns up to two excerpts with their topic IDs and headings. An empty list means no passage met the matching threshold.

```sh
python3 tools/lookup.py --env server "parameter update without event"
python3 tools/test_lookup.py
```

## Validation and packaging

Run from the repository root with Python 3.10 or later. No third-party Python packages are needed.

```sh
python3 tools/kb.py
python3 -m unittest discover -s tools
node --test tools/temperature.test.cjs
python3 tools/kb.py --pack --tag 0.2.20
```

The last command checks the proposed tag and writes `dist/ai-genie-0.2.20.zip` and its `.zip.sha256` sidecar. Omit `--tag` for a local build. The ZIP includes only the manifest and listed topics. Verify the SHA-256 digest before extraction. A checksum checks integrity, not the identity of the publisher.

[GitHub Actions](.github/workflows/release.yml) validates pull requests and pushes to main without publishing. Pushing a tag starts the workflow. Release tags must match the tagged manifest version exactly (for example `0.2.20`, without a leading `v`). Only the validated ZIP and checksum are passed to the publishing job.

### Checking the offline copies before release

With both checkouts available, run the following from the AI Genie repository. Adjust the paths to match your workspace.

```sh
python3 tools/kb.py --pack --tag 0.2.20 --check-server ../HomeGenie
python3 tools/contracts.py --check-server ../HomeGenie --check-panel ../homegenie-panel
```

The first command verifies the Server archive. Use `--check-panel ../homegenie-panel` when Panel targets the same release. The second checks the generated prompts and tool definitions. Either host can be checked separately. Neither command changes the host checkouts.

Run the Server and Panel knowledge tests with the packaged assets and no development override. Server verifies the pinned release and digest in the Context Engine. Panel opens its versioned asset and tests the topic index, search and pagination. Keep earlier archives in the release history for rollback.

To publish an existing tag that missed its release, open **Actions → Validate and release knowledge base → Run workflow**. Select **main** for the workflow definition and enter the existing tag in **release_tag**. The build checks out that tag, even if main has advanced. This operation creates a release without moving the tag or replacing an existing release.

See [source notes](SOURCES.md) for reference versions, maintenance and verification boundaries.
