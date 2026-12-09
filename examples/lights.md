# Example — count active lights

A user wants a snapshot of active lights when a scene runs. Use a manual trigger. No automatic loop or device command is needed.

Setup

```csharp
Program.Setup(() => {
    Program.UseWidget("homegenie/generic/program");
});
```

Main

```csharp
var count = 0;
Modules.OfDeviceType("Light,Dimmer,Color").Each(m => {
    if (m.IsOn) count++;
    return false;
});
Program.Emit("Overview.LightsOn", count);
```

Leave Context empty. The callback returns false to continue enumeration. Read the resulting field on the actual program module. This reports the count from the available state at invocation time. It does not keep a continuous total or issue a refresh to every device.
