# Sensor units and formatting

Sensor.Temperature defaults to Celsius. ModuleField has no `field.module` or `field.unit`. Use documented units (e.g. % for relative humidity). Ask only for genuinely ambiguous scales. Keep the unit separate from the number and hide it for missing readings.

For Sensor.Temperature, use the Celsius default above unless the device supplies another scale. For standard Celsius readings, display utils.format.fieldValue(field) with utils.preferences.units.temperature (default C). Convert once. An explicit display request overrides the preference, never the source scale. Use the global `utils`, not `this.utils.ui`. Show °C, °F or K. For a fixed display unit or a non-Celsius source, convert the raw number from the known source to the target once, bypassing the automatic formatter. Never just relabel the number.
