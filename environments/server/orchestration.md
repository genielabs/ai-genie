# Coordinating programs with AI Genie

Use cooperating programs when the task needs independent lifecycles or reusable services. Discover existing helpers first. Preserve stable names and resolve the current program IDs. Pass only the data required by the next step.

## Provider readiness

Use `System.Utility/AiGenie/Provider.Status` for the default provider or append `/<programId>` for an explicit selection. This is a read-only check. It does not call the model or validate credentials with a cloud service.

The response contains `Id`, `Name`, `ModuleId` (provider), `SettingsModuleId` (AI Genie), `Enabled`, `Configured`, `Ready`, `CanGenerate`, `CanExecute` and `Reason`. Treat a missing service or invalid result as unavailable. Check `Ready` and the capability for the intended operation. A configured local model can still be loading. A stored cloud key can be invalid. Check the actual request result and respect execution permissions.

Use the default provider's `Provider.Status` event on the AI Genie program module to refresh dependent features. The value is a JSON snapshot. Read the status once on startup and again before starting a job, including scheduled runs. Avoid periodic checks. The event tracks the default selection only. Keep unrelated features available and never expose credentials in UI or events.

## Independent requests

The service prefix is `System.Utility/AiGenie/`. Send a version 1 request. Omit `providerId` for the configured default. When explicitly selecting a provider, use its known program ID.

| Operation | Input besides version | Meaning |
| --- | --- | --- |
| `Request.Generate` | `prompt` | Independent text generation without executing the generated text |
| `Request.Execute` | `prompt` | Action-capable request subject to the provider's context and permissions |
| `Request.Status` | `requestId` | Inspect an accepted request |
| `Request.Cancel` | `requestId` | Request cancellation of outstanding work |

Record the returned request ID. Retry a busy submission only if the host explicitly indicates it was not accepted. Never repeat an accepted or uncertain operation. While queued, running or cancelling, check status at sensible intervals with interruptible pauses and a deadline. Cancel outstanding work on timeout or stop. Stop on failure, cancellation, limits or a missing request.

## Verifying a helper

For creation, inspect the completed result's `actions` for the expected `Program.Deploy` receipt. Verify `response.Success`, `response.State` equal to `completed`, and `response.Response.status` equal to `success`. Resolve the actual ID from `response.Response.program_id`. An explanatory reply alone proves no deployment.

Start a known helper explicitly with `Program.Run(nameOrAddressString)`. Before starting dependent work, verify fresh output for the current run. Check completion, timestamps or a correlation ID. Bound each wait and stop downstream steps if the producer fails. Keep helper creation separate from recurring execution.

These are existing Server operations. Autonomous tool discovery and a continuous AI coordination loop are future work.
