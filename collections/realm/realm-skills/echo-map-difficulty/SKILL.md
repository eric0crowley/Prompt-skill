---
name: echo-map-difficulty
description: "Echo Map / difficulty. Send a ring through a cave and briefly reveal the nearest walls."
license: MIT
---
# Echo Map / difficulty

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Send a ring through a cave and briefly reveal the nearest walls.
3. Expose one challenge parameter. Build three presets and log completion rate per preset.
4. Vary pulse radius across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
