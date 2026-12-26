---
name: jelly-signal-camera
description: "Jelly Signal / camera. Pass a pulse from the center to the tips of the tentacles."
license: MIT
---
# Jelly Signal / camera

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Pass a pulse from the center to the tips of the tentacles.
3. Choose a tracking target and a safe distance. Add eased follow and prevent geometry obscuring the action.
4. Vary pulse delay across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
