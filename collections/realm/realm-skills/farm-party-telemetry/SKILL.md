---
name: farm-party-telemetry
description: "Farm Party / telemetry. Give every crop its own timer. Let a friend harvest beside you."
license: MIT
---
# Farm Party / telemetry

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Give every crop its own timer. Let a friend harvest beside you.
3. Log anonymous local start, success and retry events. Compute completion and median time without network calls.
4. Vary crop timer across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
