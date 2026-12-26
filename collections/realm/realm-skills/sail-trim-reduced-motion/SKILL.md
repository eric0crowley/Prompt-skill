---
name: sail-trim-reduced-motion
description: "Sail Trim / reduced motion. Rotate a sail until it catches the wind and the hull accelerates."
license: MIT
---
# Sail Trim / reduced motion

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Rotate a sail until it catches the wind and the hull accelerates.
3. Remove shake and rapid zoom. Preserve timing and communicate state changes with stable cues.
4. Vary wind angle across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
