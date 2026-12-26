---
name: spark-fan-pause
description: "Spark Fan / pause. Scatter sparks along the angle of impact and fade them as they cool."
license: MIT
---
# Spark Fan / pause

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Scatter sparks along the angle of impact and fade them as they cool.
3. Freeze the action halfway through. Resume from the same state without a jump or repeated input.
4. Vary spread angle across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
