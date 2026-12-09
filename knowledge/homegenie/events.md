# Properties, events and freshness

A property records a value. An event tells a listener something occurred. A meter can report the same power twice at different times. Two presses can both carry the value 1. Treat them according to their meaning.

| Consumer | Initial state | Subsequent updates |
| --- | --- | --- |
| Light indicator | Read the last available level | Render changes from that same module and field |
| Button automation | Start listening without replaying the last press | Handle each distinct press, even if its value repeats |
| Power chart | Query the requested history window | Append actual samples with their source timestamps |
| Calculated room summary | Read the relevant inputs once | Recompute only when an input changes |

Track connection, domain, address and field together. An event for another connection or another field on the same module cannot refresh this reading. After reconnection, refresh the snapshot and avoid installing a second copy of the listener.

A state derived locally after sending a command may be corrected by a device report. Keep command acceptance, observed state and availability separate. When the evidence does not establish a cause, describe the sequence of observations and the remaining uncertainty.
