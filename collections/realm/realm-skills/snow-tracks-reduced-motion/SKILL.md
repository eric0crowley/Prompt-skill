---
name: snow-tracks-reduced-motion
description: "Snow Tracks / reduced motion. Stamp tracks in fresh snow and fill them in during a storm."
license: MIT
---
# Snow Tracks / reduced motion

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Stamp tracks in fresh snow and fill them in during a storm.
3. Remove shake and rapid zoom. Preserve timing and communicate state changes with stable cues.
4. Vary snowfall rate across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
