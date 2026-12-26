---
name: canopy-city-reduced-motion
description: "Canopy City / reduced motion. Leave a gap in the canopy so players can spot the next plaza."
license: MIT
---
# Canopy City / reduced motion

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Leave a gap in the canopy so players can spot the next plaza.
3. Remove shake and rapid zoom. Preserve timing and communicate state changes with stable cues.
4. Vary canopy density across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
