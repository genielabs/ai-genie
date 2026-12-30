# Recorded power history

Use a configurable powerMeter role with fieldFilter:'EnergyMonitor.WattLoad,Meter.Watts'. In onCreate, initialize points before starting the request. This example uses a canvas named #plot and displays the last hour.
```js
const meter = this.getBoundModule('powerMeter');
const field = meter?.field('EnergyMonitor.WattLoad') ? 'EnergyMonitor.WattLoad' : 'Meter.Watts';
const live = meter?.field(field);
const canvas = this.field('plot').get();
const points = new Map();
const draw = () => {
  const end = Date.now(), start = end - 3600000;
  for (const x of points.keys()) if (x < start) points.delete(x);
  const rows = [...points].sort((a,b) => a[0]-b[0]);
  const ctx = canvas.getContext('2d'), w = canvas.width, h = canvas.height;
  ctx.clearRect(0,0,w,h);
  const max = rows.reduce((v,p) => Math.max(v,p[1]),1);
  ctx.strokeStyle = ctx.fillStyle = '#ffb300';
  ctx.beginPath();
  for (const [x,y] of rows) {
    const px = (x-start)*w/3600000, py = h-2-y*(h-4)/max;
    ctx.lineTo(px,py);
    if (rows.length === 1) ctx.fillRect(Math.min(px,w-3),py,3,3);
  }
  ctx.stroke();
};
if (live && canvas) {
  const rangeEnd = Date.now();
  this.request = meter.control('Statistics.Field.GetData', {
    field, rangeStart: rangeEnd - 3600000, rangeEnd, chartWidth: 360
  })?.subscribe({next: rows => {
    for (const {x,y} of rows || []) if (Number.isFinite(x) && Number.isFinite(y) && !points.has(x)) points.set(x,y);
    draw();
  },error: () => { this.model().chartError = 'History unavailable'; }});
  const update = f => {
    if (Number.isFinite(f?.timestamp) && Number.isFinite(f.decimalValue)) points.set(f.timestamp,f.decimalValue);
    draw();
  };
  update(live);
  this.subscribe(live, update);
}
```
Bind #chartError for errors. In onDispose call this.request?.unsubscribe(). Unix milliseconds, direct {x,y}[] response. A live-only buffer cannot recover the preceding hour. For persisted events beyond the statistics window consult server.scripting (HomeGenie.EventsLogger).
