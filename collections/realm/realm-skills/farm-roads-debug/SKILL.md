---
name: farm-roads-debug
description: "Farm Roads / debug. Fit roads between farms and keep every house within reach."
license: MIT
---
# Farm Roads / debug

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Fit roads between farms and keep every house within reach.
3. Add a toggle for state, elapsed time and trigger bounds. Highlight invalid transitions and hide it by default.
4. Vary road width across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
