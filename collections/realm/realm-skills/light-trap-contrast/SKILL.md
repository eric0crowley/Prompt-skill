---
name: light-trap-contrast
description: "Light Trap / contrast. Raise a platform when two mirrors direct light onto its sensor."
license: MIT
---
# Light Trap / contrast

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Raise a platform when two mirrors direct light onto its sensor.
3. Check the target against three backgrounds. Add silhouettes or outlines where the action disappears.
4. Vary sensor threshold across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
