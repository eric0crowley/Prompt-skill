---
name: season-shift-low-spec
description: "Season Shift / low spec. Change the trees and ground together as the season turns."
license: MIT
---
# Season Shift / low spec

1. Identify the project's engine and input loop. Work in a separate test scene. Use original shapes and materials.
2. Change the trees and ground together as the season turns.
3. Replace the most expensive effect with a cheaper version. Keep gameplay and collision timing identical.
4. Vary blend duration across 0.5×, 1× and 2× of the baseline, within valid engine limits. Compare the same input sequence at each value.
5. Reset the scene and verify it starts cleanly. Return the scene path, controls, a short capture if available and the observations. Label tests that were not run.
