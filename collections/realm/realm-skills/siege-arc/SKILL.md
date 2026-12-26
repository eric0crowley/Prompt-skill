---
name: siege-arc
description: "Siege Arc / build. Arc a shot over the field and mark its landing with dust."
license: MIT
---
# Siege Arc / build

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Arc a shot over the field and mark its landing with dust.
3. Build one controllable scene using primitives. Wire an input to the effect and include a reset key.
4. Vary launch velocity across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
