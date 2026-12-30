# Dashboard objective example

A dashboard is a zuix.js widget. Example save (include folder only for the first new save):
{"version":1,"action":"save_widget","title":"Save overview","message":"Dashboard container","folder":"examples","name":"overview","widget":{"html":"<main>Overview</main>","css":":host{display:block;width:100%;height:100%}","javascript":"class Overview extends ControllerInstance { settings={defaultSize:'dashboard',sizeOptions:[]}; }"}}
Keep each resolved role in scope for its controls. Use a keyed settings.boundModules object, label and typeFilter or fieldFilter strings. Read Sensor.Humidity, Sensor.Temperature and Meter.Watts or EnergyMonitor.WattLoad from the appropriate roles. For recorded history load Statistics.Field.GetData via the meter at startup.

After confirmed saves, place a requested dashboard with {"version":1,"action":"apply_dashboard","title":"Place overview","message":"Use the selected destination","name":"overview","dashboardName":"Overview","mode":"create"}. Prefer one JSON action per response. For a new dashboard only, two fenced json blocks are accepted in order: save_widget then apply_dashboard (create) with the same name. Wait for host confirmation before claiming success. Use update only for an explicitly selected existing dashboard. Consult widgets.dashboards for sizing. Load widgets.composition only to embed child widgets.
