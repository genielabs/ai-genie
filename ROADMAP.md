# AI Genie roadmap

This repository starts as a common reference library. Each consumer remains usable independently. Test the behavior of each integration before proceeding to the next milestone.

## 0.1.0 — Shared knowledge package

- [x] Separate core instructions, shared concepts, automation, widget guidance, runtime profiles and examples.
- [x] Import the six generated Server API references and provide a topic index.
- [x] Define stable IDs, dependencies and environment compatibility. Add local validation, archive generation and release automation.
- [x] Publish the first tagged release with a reproducible ZIP and SHA-256 digest.

## 0.2.0 — HomeGenie Server

- [x] Pin a verified package version. Support a local development directory without making a sibling checkout mandatory. Keep a working bundled copy.
- [x] Extend the Context Engine with topic selection alongside existing skill and KB directives. Preserve custom templates and the existing action contracts. Report missing topics explicitly.
- [x] Pilot the behavior rules and one widget topic with cloud providers and compact Lailama prompts. Test topic order, deduplication and prompt sizes.
- [ ] Compare live model responses under different context budgets.
- [ ] Check that an explanation executes nothing, an unavailable reading stays unknown, and an edited widget keeps its existing bindings. Retain the previous bundle for rollback.

## 0.2.8 — Shared offline release

- [x] Document standard camera snapshots, discovery of public module parameters and persistent settings through declared features.
- [x] Align the shared tool catalog and generated defaults with Server and Panel. Keep image transport, provider selection and permissions in each host.
- [x] Compare the release ZIP with both host copies and run the offline knowledge tests without a development checkout. Include reference search tests in CI.
- [ ] Verify Panel against a live Lailama server. Cover chat, tool use, cancellation and server unavailability.

## 0.2.9 — HomeGenie scheduling

- [x] Document enhanced cron, occurrence previews, bindings, JavaScript and Genie Command. Test example expressions and slot actions against the Server implementation.
- [x] Ship the verified offline archive with Server and check topic lookup and prompt budgets.
- [x] Expose native Server schedule discovery, preview and management tools.
- [ ] Verify save and edit round trips in YoT and Panel.

## 0.2.10 — Panel schedule inspection

- [x] Share enhanced cron and Scheduler actions with Panel. Read schedules and preview occurrences on enabled HomeGenie Servers using the server clock.
- [x] Support schedule inspection and verified create, edit, enable, disable and delete operations on Server and Mini from Panel.
- [x] Discover host action templates and synchronize Panel Wizard data with cron and script on save.
- [ ] Verify bidirectional edits in the running Panel and YoT UIs.

## 0.2.11 — Portable widget resources

- [ ] Teach AI Genie the HG Server Widgets helper in the automation KB and examples (Widgets.WithName in C#, $$.widgets in JavaScript, hg.Widgets in Python). Cover ListFiles, FileExists, ReadFile/ReadText, WriteFile (text and bytes), DeleteFile, widget-relative paths and publishing media before manifests/indexes. Verify against Doxygen and update KB pins on release.

- [x] Document same-name resource directories, native child controllers and host-mounted resource resolution.
- [x] Align the default authoring instructions in Server and Panel. Preserve existing file paths and avoid implying that generated source includes binary files.

## 0.2.12 — Widget bindings

- [x] Show the initial reading, field subscription and user-triggered dimmer commands together.

## 0.2.13 — Widget handlers and sizing

- [x] Use zuix event arguments and fit fixed-size cards to their container.

## 0.2.14 — Widget timestamps

- [x] Distinguish YoT ModuleField timestamps from tool response times.

## 0.2.15 — Widget device selection and readings

- [x] Preselect known modules and distinguish device names, field values and measurement units.

## 0.2.16 — Temperature display

- [x] Document the default source scale and test the temperature card with user preferences.

## 0.2.17 — Widget DOM access

- [x] Distinguish controller queries, DOM elements and module fields.

## 0.2.18 — Hybrid widgets

- [x] Document card presets, dashboard discovery and responsive layout for dual-purpose components.

## 0.2.19 — Widget controllers and games

- [x] Add zuix.js recipes for rendering, input and controller lifecycle. Refine the graphics and game guidance.

## 0.3.0 — HomeGenie Panel

- [x] Share tool schemas, parameter notes, device rules and widget binding instructions. Export host defaults and validate their compatibility.
- [x] Use the Panel tool loop across Gemini, OpenAI and Claude. Keep provider protocols and device command validation in the host.

- [x] Bundle a pinned snapshot as Android assets. The offline JVM check reads the packaged ZIP, verifies its checksum and tests Panel topic selection, paging and passage search.
- [ ] Use the same selection and dependency rules for chat, editing and voice. Keep connector identity, demo modules, sensors and action validation local.
- [ ] Compare the temperature example and ambiguous device names across hosts. Check rotation, missing sensors and language preservation. Replace duplicate instructions only after parity tests pass.

## 0.4.0 — On-demand references

- [ ] Extend existing context requests with a bounded list of topic IDs and provide an equivalent flow in Panel. Allow discovery by summary and return only relevant references.
- [ ] Enforce scope, context budgets and lookup limits. Reject paths and unsupported IDs. Verify behavior after a provider change, tool errors and repeated requests.
- [ ] Evaluate common cases across providers. Measure context size, latency and correct behavior against the baseline. Keep knowledge lookup separate from permissions to act.

## Future work — generated assets and portable creations (2026-12-16)

- [ ] G1. Specify shared logical asset references for HG and Panel. Start with images and audio. Allow later textures, video and 3D assets. Keep binary data out of model transcripts.
- [ ] G2. Resolve draft assets in chat and previews. Support selective replacement, history, save, copy, export, import and cleanup without breaking older versions. Validate against HG widget archives and managed packages.
- [ ] G3. Add a capability-based `generate_image` tool. Start with OpenAI and Gemini image providers, independent of the conversation model. Return an asset reference, dimensions and media type. Allow optional visual inspection by capable models.
- [ ] G4. Expose provider, model, quality, cost limits, cancellation and progress with thumbnails. Show where prompts and references go. Never fall back from local processing to a cloud provider automatically.
- [ ] G5. Benchmark local generation on Vulkan for latency, peak memory, coexistence with speech and Lailama, output quality and model redistribution terms. Compare stable-diffusion.cpp, ComfyUI and ONNX Runtime. Run feasibility tests independently of cloud integration.
- [ ] G6. Prototype an independent HG image generation service with queueing, cancellation, model status, lazy loading, idle unload and process isolation. Support a dedicated server. Evaluate runtime generation from widget actions separately, with explicit permissions and quotas.
- [ ] G7. Let Lailama orchestrate the tool through existing tool rounds. Prove offline generation, reuse and revision of assets. Test unavailable services and recovery with no cloud traffic.
- [ ] MCP pilot. Assemble an illustrated news edition or an original narrated comic from a script, timed scenes, audio and widgets. Validate the package and render a public preview with sample data. Keep human approval for distribution and activation. The same packaging workflow must work with manually authored content.

## Beyond 0.4 — Master Control Program

- [ ] Explore a minimal interface for knowledge, context and authorized execution. Let AI Genie create, verify and rediscover tools implemented with HG programs and registered APIs. Preserve provenance, schemas and revocation without hardcoded program IDs.
- [ ] Coordinate automation and model calls through events. Let ordinary programs run independently and request reasoning when necessary. Carry goals, evidence and results across restarts. Handle duplicate triggers, cancellation, limits and uncertain outcomes.
- [ ] Keep reference knowledge, installation experience and reusable procedures separate. Protect private context across model changes. Keep presentation and optional avatars a choice of the assistant and user.
- [ ] Demonstrate a recurring task handled locally, an unfamiliar case escalated once, and reuse of a verified procedure without another inference.
