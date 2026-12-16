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

## Beyond 0.4 — Master Control Program

- [ ] Explore a minimal interface for knowledge, context and authorized execution. Let AI Genie create, verify and rediscover tools implemented with HG programs and registered APIs. Preserve provenance, schemas and revocation without hardcoded program IDs.
- [ ] Coordinate automation and model calls through events. Let ordinary programs run independently and request reasoning when necessary. Carry goals, evidence and results across restarts. Handle duplicate triggers, cancellation, limits and uncertain outcomes.
- [ ] Keep reference knowledge, installation experience and reusable procedures separate. Protect private context across model changes. Keep presentation and optional avatars a choice of the assistant and user.
- [ ] Demonstrate a recurring task handled locally, an unfamiliar case escalated once, and reuse of a verified procedure without another inference.
