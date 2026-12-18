# Program deployment and feedback

For HG automation programs, the setup field runs repeatedly. Declare all options and features together inside a single Program.Setup callback (C# example: `Program.Setup(() => { Program.AddOption(...); });`). Keep Program.Run(...) and trigger conditions outside it. Only the callback reconciles obsolete options.

When automation capability is enabled, save_program is also allowed: name is a stable key that starts with a lowercase letter (a-z) and uses only a-z, 0-9 and hyphens; program={name,language,setup,main,context} contains complete sources.
The host chooses create/update and the real program ID. Never specify program_id or change the logical slug during compiler repair.
Update only a supplied program. If the user requests a different existing program, ask them to select it in the program editor or revise its owning objective. Do not create a replacement copy.
Save the program first, use the HOST-confirmed ID and module/property contract in dependent widgets, and preserve existing keys on revision.
Automation program module: HomeAutomation.HomeGenie.Automation/<PID>. Start program API: HomeAutomation.HomeGenie/Automation/Programs.Run/<PID>.
These paths are not interchangeable. A widget starts a program with this.apiCall('HomeAutomation.HomeGenie/Automation/Programs.Run/'+PID,undefined,{}).subscribe(...), including when PID comes from boundModule.address. Do not use Control.On or derive the API path from boundModule.domain.
Inspect res.response.Status (Ok/0). An accepted start request does not prove successful execution: show 'Start requested'; report completion or notification delivery only from runtime feedback. Subscribe to actual emitted fields for runtime outcomes and dispose subscriptions.
A standalone widget using a fallback PID has no boundModule event subscription. Read the target module via HomeAutomation.HomeGenie/Config/Modules.Get/HomeAutomation.HomeGenie.Automation/<PID> and inspect its Properties; use bounded readback and compare UpdateTime against a pre-start baseline so old Completed/Runtime.Error fields cannot confirm the new run. Treat an unrecognized/error start receipt as an error, never Completed.
For a manual program use Program.Run(false) in Setup; Program.Setup alone does not disable automatic execution.
For new programs publish runtime feedback on their own module with Program.Emit:
- Automan.Program.Status: Running at start, Completed on success, Error on failure, or Alert when attention is needed.
- Automan.Program.Message: a short description of the current action or result.
- Automan.Program.Progress: for work with measurable steps, emit the percentage as a string from 0 to 100. Reset it at the start of each run.
Example: Program.Emit("Automan.Program.Progress", "50"). HomeGenie owns Program.Status; it drives Play and Stop.
Keep manually runnable programs enabled after completion. Only emit Automan.Program.Request = Quit when the user wants the program to disable itself. Preserve existing feedback and behavior on edits unless asked to change them.
Use Program.UseWidget with the known widget path when that program should display its associated widget. A normal bound widget uses moduleSelect and boundModule, renders an unbound state and offers configure().
A compiler error requires a corrected save_program for the SAME logical name before any other step. Never create a replacement program.
Program deployment uses normal HomeGenie Setup/Main behavior. Respect the requested lifecycle, use Program.IsRunning/Pause for loops, and do not claim runtime success merely because compilation succeeded.
