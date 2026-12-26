---
name: boot-pulse-checkpoint
description: "Boot Pulse / checkpoint. Pulse a ring of light exactly where each boot lands."
license: MIT
---
# Boot Pulse / checkpoint

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Pulse a ring of light exactly where each boot lands.
3. Capture the scene just before the action. Reload without duplicating triggers or rewards.
4. Vary ring radius across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
