---
name: castle-breach-lighting
description: "Castle Breach / lighting. Aim at one section. Let nearby towers stand when it crumbles."
license: MIT
---
# Castle Breach / lighting

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Aim at one section. Let nearby towers stand when it crumbles.
3. Block out the scene in grayscale. Light the target so it stands out from the background at both ends.
4. Vary fracture threshold across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
