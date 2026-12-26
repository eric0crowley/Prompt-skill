---
name: tower-range-feedback
description: "Tower Range / feedback. Drop a defense on a bend so it can hit two stretches of road."
license: MIT
---
# Tower Range / feedback

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Drop a defense on a bend so it can hit two stretches of road.
3. Add a visual confirmation at the exact event frame. Distinguish success from interruption using shape.
4. Vary attack radius across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
