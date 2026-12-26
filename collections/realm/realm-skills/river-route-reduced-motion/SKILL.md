---
name: river-route-reduced-motion
description: "River Route / reduced motion. Use the river as a route players can follow without a map."
license: MIT
---
# River Route / reduced motion

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Use the river as a route players can follow without a map.
3. Remove shake and rapid zoom. Preserve timing and communicate state changes with stable cues.
4. Vary route length across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
