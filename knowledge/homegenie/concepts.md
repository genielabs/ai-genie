# HomeGenie concepts

A **module** represents something the installation exposes. It can be a physical device, a virtual device or a program. A **domain** identifies its namespace and an **address** identifies it within that namespace. Keep the connection as part of the identity when several installations are visible.

A **property** (also called a parameter) is a named value such as `Sensor.Temperature`. An **event** is a notification about something that happened. A **command** requests an operation. Reading a property, observing an event and issuing a command are distinct operations.

An **automation program** runs logic in a host. A **schedule** arranges for work to occur at a given time or recurrence. A program can expose values or actions for other components to consume.

A **widget** presents information or controls. A **dashboard** brings components together or uses a component as its entire surface. A **binding** connects a role such as “outdoor temperature” to a specific module. A room or group can help locate a device. Group membership alone says nothing about which operations it supports.
