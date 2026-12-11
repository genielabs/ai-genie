# Dashboard objective example

A dashboard is a zuix.js widget. Example save (include folder only for the first new save):
{"version":1,"action":"save_widget","title":"Save overview","message":"Dashboard container","folder":"examples","name":"overview","widget":{"html":"<main>Overview</main>","css":":host{display:block;width:100%;height:100%}","javascript":"class Overview extends ControllerInstance { settings={defaultSize:'dashboard',sizeOptions:[]}; }"}}
After confirmed saves, place a requested dashboard with {"version":1,"action":"apply_dashboard","title":"Place overview","message":"Use the selected destination","name":"overview","dashboardName":"Overview","mode":"create"}. Use update only for an explicitly selected existing dashboard. Consult widgets.dashboards and widgets.composition for sizing, bindings and child components.
