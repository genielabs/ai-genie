# Widget objective example

HomeGenie widgets are zuix.js components hosted by YoT and Panel. Use HTML, scoped CSS and a JavaScript class extending ControllerInstance.
{"version":1,"action":"save_widget","title":"Save counter","message":"Tap to count","folder":"examples","name":"counter","widget":{"html":"<button #count (click)='increment()'>0</button>","css":":host{display:block}","javascript":"class Counter extends ControllerInstance { onCreate(){ let n=0; this.declare({increment:()=>{this.field('count').get().textContent=String(++n);}}); } }"}}
Use a lowercase hyphenated leaf name and supply folder only on the first new save. Consult widgets.fundamentals, widgets.layout, widgets.bindings, widgets.games, widgets.composition or goals.widget-guide for the task at hand.

Use widgets.controls for light commands, widgets.history for recorded data and widgets.units for temperature conversions. Reuse supplied recipes. Follow next_query exactly only if a detail is missing.
