---
name: flock-gate-timing
description: "Flock Gate / timing. Guide the flock into a pen and count each sheep once."
license: MIT
---
# Flock Gate / timing

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Guide the flock into a pen and count each sheep once.
3. Separate anticipation, action and recovery. Expose durations in milliseconds and compare two timings.
4. Vary gate width across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
