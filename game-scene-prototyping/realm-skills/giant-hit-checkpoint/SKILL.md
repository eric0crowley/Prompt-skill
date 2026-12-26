---
name: giant-hit-checkpoint
description: "Giant Hit / checkpoint. Make the stone core flash the instant a spell connects."
license: MIT
---
# Giant Hit / checkpoint

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Make the stone core flash the instant a spell connects.
3. Capture the scene just before the action. Reload without duplicating triggers or rewards.
4. Vary hit duration across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
