---
name: sun-ripple-lighting
description: "Sun Ripple / lighting. Break up the reflection as the hull slices across it."
license: MIT
---
# Sun Ripple / lighting

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Break up the reflection as the hull slices across it.
3. Block out the scene in grayscale. Light the target so it stands out from the background at both ends.
4. Vary wave frequency across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
