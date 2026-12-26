---
name: sun-ripple-stress
description: "Sun Ripple / stress. Break up the reflection as the hull slices across it."
license: MIT
---
# Sun Ripple / stress

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Break up the reflection as the hull slices across it.
3. Repeat the mechanic 100 times. Check for duplicate events, memory growth and unreleased resources.
4. Vary wave frequency across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
