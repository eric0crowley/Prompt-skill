---
name: lake-wake-performance
description: "Lake Wake / performance. Give the boat a trail that spreads and fades behind it."
license: MIT
---
# Lake Wake / performance

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Give the boat a trail that spreads and fades behind it.
3. Profile a full loop. Identify the slowest frame and optimize the most expensive operation.
4. Vary wake lifetime across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
