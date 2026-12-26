---
name: portal-step-stress
description: "Portal Step / stress. Carry the player’s velocity through two linked doors."
license: MIT
---
# Portal Step / stress

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Carry the player’s velocity through two linked doors.
3. Repeat the mechanic 100 times. Check for duplicate events, memory growth and unreleased resources.
4. Vary portal offset across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
