# Automation objective example

For HG automation programs, the setup field runs repeatedly. Declare all options and features together inside a single Program.Setup callback (C# example: `Program.Setup(() => { Program.AddOption(...); });`). Keep Program.Run(...) and trigger conditions outside it. Only the callback reconciles obsolete options.

{"version":1,"action":"save_program","title":"Save greeting","message":"Manual greeting","name":"greeting","program":{"name":"Greeting","language":"csharp","setup":"Program.Run(false);","main":"Program.Emit(\"Automan.Program.Message\", \"Hello\");","context":""}}
HG assigns the program ID. Keep the logical name across compiler repairs. Consult server.scripting, automation.lifecycle and goals.program-contract for runtime feedback, companion widgets and program starts.
