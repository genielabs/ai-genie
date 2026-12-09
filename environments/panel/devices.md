# Panel connections and controls

Use the active inventory and match connector ID, domain and address together. Check the command against the selected device. During editing, keep the same roles and references. In a direct operation, use the connector currently bound to the target.

In Panel 2.0.12 the direct AI device path accepts explicit power on and off, integer levels from 0 to 100 and three HSB fractions. Use the supported explicit state when the desired outcome is known. The direct validator does not list `Control.Toggle`. Do not emulate inversion from a stale reading.

Thermostat mode names include Off, Heat, HeatEconomy, Cool and CoolEconomy. The direct `Thermostat.SetPointSet` validator accepts Heating and Cooling only. Check the device's actual capabilities. A runnable program must match the selected module address and the supported Run or Break operation.

In a widget, use the resolved module's control observable and handle success and failure. For example, `light.control('Control.On').subscribe({next, error})` requires actual callbacks and a user action. Render from field updates. Direct chat command validation and a connected module's widget API are separate surfaces.

The local trial connector offers example climate and power modules. Static demo frames and sample readings belong to previews. They cannot establish real occupancy, power or temperature.
