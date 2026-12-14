# Panel charts and power history

## Chart or energy history

```js
const {default: Chart} = await import(new URL('assets/js/chartjs/chart.module.js', document.baseURI).href);
// In a controller method, resolve a role declared in settings.boundModules.
const meter = this.getBoundModule('meter');
if (meter) {
  const end = Date.now();
  this.historyRequest = meter.control('Statistics.Field.GetData', {
    field:'Meter.Watts', rangeStart:end-86400000, rangeEnd:end, chartWidth:360
  }).subscribe({next: points => this.renderSeries(points), error: () => this.renderSeries([])});
}
```

Implement renderSeries in the controller. For Chart.js use a linear x axis for numeric epoch milliseconds and format labels with Date. The standalone bundle has no date adapter. Read the current wattage separately from the historical series. Show empty history explicitly and compute measured peaks from samples, independently of axis limits. Destroy the chart and unsubscribe the history request on disposal.
For a compact SVG sparkline use PowerHistory instead: feed its `update(module, key, reading)` with the initial field and subsequent events, bind its `points` string to a polyline, and call `dispose()` on exit.

Import the named export `PowerHistory` from `assets/js/widgets/power-history.js`. Historical samples use `{x,y}` pairs. For a filtered series use `DataProcessing.Filters/Series`.
