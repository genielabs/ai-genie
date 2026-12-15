# Conversation memory v1

The host owns device references. No additional model output or tool call is required.

## Storage

Only a completed model reply may carry `metadata.deviceMemory`. It records the IDs identified during that turn in most recent tool order. Keep the first occurrence within a result. The host must ignore missing or unknown versions. Clearing a chat removes its references. Do not copy references into user text, speech, tool summaries, other conversations, or component code.

```json
{"deviceMemory":{"version":1,"ids":["HomeAutomation.PhilipsHue/1"]}}
```

IDs are opaque, case sensitive and scoped to the installation. HG uses domain/address. Panel prefixes the encoded connection ID and escapes segments. Never infer identity from display names. Ignore invalid IDs, separators, unresolvable entries and unsuccessful calls.

| Successful tool | Source |
| --- | --- |
| list_groups | groups[].modules[].id |
| search_modules | matches[].id |
| search_modules_by_type | modules[].id |
| read_parameter | validated module ID |
| api_call | accepted command's target ID |

No readings, commands, credentials, connector settings, raw results or arbitrary model text belong in this field.

## Projection

For an interactive turn with device access, scan completed replies newest first within the current chat and authorized profile. Merge at most 48 distinct IDs. Re-resolve against the active inventory and current permissions. Send only id, name, type and up to eight distinct current group names per device, with a combined budget of 6000 UTF-16 code units for entries including separators. Omit stale, hidden and oversized entries. Skip memory if unavailable.

```json
[{"id":"HomeAutomation.PhilipsHue/1","name":"Desk Lamp","type":"Color","groups":["Living Room"]}]
```

This is partial reference data. It grants no permissions and provides no current state. Only use unambiguous matches. Discover missing devices and complete inventories with normal tools. Read current values on request. Only an explicit user request can trigger an action. A command still passes through the usual live validation.

## Semantic memory v1

The host may accept a small delta on an interactive answer when the user explicitly defines, replaces or forgets a device alias or a lighting preset. This requires device context. An ordinary setting command is not a request to learn a preset. Never emit a device command just to save a label.

HG appends a single hidden suffix to the visible reply.

```text
Saved.<memory>[{"name":"desk","device":"HomeAutomation.PhilipsHue/1"}]</memory>
```

Panel returns the same array in an optional top-level field of the answer object. Component responses keep their own format.

```json
{"answer":"Saved.","memory":[{"name":"relax","color":"amber","level":20}]}
```

A later answer can replace the same name or explicitly forget it with `{"name":"relax","forget":true}`. Use one to four entries per answer. A label must appear verbatim in the current request, ignoring case. Color words and numeric percentages must also occur there. Device IDs must come from the available context or a successful tool in this turn. Never store instructions, credentials or arbitrary text. Invalid annotations are discarded without adding them to the transcript or speech.

Store validated entries in `metadata.semanticMemory` with version 1 and the uppercase SHA-256 digest of the original UTF-8 user text in `source`. Read only completed replies paired with the original user message. Use newest entries first, with one entry per case-insensitive name, at most 16 names including forget markers. Forget markers supersede older definitions but do not erase the underlying transcript. Clearing the conversation drops all entries. No cross-chat or cross-installation import is implied.

Recheck alias targets against the current inventory, device sharing and HG profile before use. Pin active aliases within the existing device budget. Switching provider inside the same Panel conversation retains these labels. HG uses its existing separate conversation stores. Never use a remembered preference as authorization.
