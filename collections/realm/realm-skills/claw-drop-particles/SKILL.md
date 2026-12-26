---
name: claw-drop-particles
description: "Claw Drop / particles. Delay the release a beat so the player sees what they caught."
license: MIT
---
# Claw Drop / particles

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Delay the release a beat so the player sees what they caught.
3. Pool effect particles at the event origin. Cap the pool and verify cleanup on restart.
4. Vary release delay across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
