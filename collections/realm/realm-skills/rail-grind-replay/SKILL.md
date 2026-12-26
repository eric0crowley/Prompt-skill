---
name: rail-grind-replay
description: "Rail Grind / replay. Snap a skater to a curved rail and release along its tangent."
license: MIT
---
# Rail Grind / replay

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Snap a skater to a curved rail and release along its tangent.
3. Record the initial state, seed and input times. Replay twice and compare final positions.
4. Vary snap distance across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
