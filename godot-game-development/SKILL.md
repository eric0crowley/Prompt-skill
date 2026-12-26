---
name: godot-game-development
description: Use when planning, building or verifying a Godot game scene, selecting compatible plugins or connecting an agent to an editor through MCP.
---

# Godot game development

Use [Godot](https://github.com/godotengine/godot) for a bounded 2D or 3D
prototype. Establish the actual Godot version, renderer, platform, source and
project backup before modifying an existing game. Asset packs, native binaries
and plugin dependencies have separate provenance and licensing; review them
before installation or redistribution. Never treat an existing backup as
proof that it is complete or safe.

1. Define a playable success, failure and reset loop, input devices and target
   platform. Use [game-scene briefs](../skills/game-development/game-scene-prototyping/SKILL.md) for
   scenario selection; adapt them to the project's actual engine version.
2. Pick only compatible, needed tools: [Godot AI](https://github.com/hi-godot/godot-ai)
   connects an agent to the editor; [Terrain3D](https://github.com/TokisanGames/Terrain3D)
   edits terrain; [LimboAI](https://github.com/limbonaut/limboai) provides
   behavior trees; [Jolt](https://github.com/jrouwe/JoltPhysics) handles physics;
   [Ocean Waves](https://github.com/2Retr0/GodotOceanWaves) is a separate ocean
   project. Check each version's support matrix, renderer and platform. Determine
   whether a separate physics plugin is actually needed before adding one.
3. Read plugin source, dependencies and advisories before running code. An MCP
   client can run code and modify a project using the user's permissions. Use a
   trusted client and isolated project, restrict filesystem and network access,
   and protect credentials. A single unauthenticated-request rejection is not a
   complete security assessment. Avoid indiscriminate permission changes to HOME.
4. Run available headless checks and tests, then interact with the actual scene.
   Check runtime errors, controls, reset, imports, device and GPU-specific
   behavior, plugin interoperability and export templates as relevant. A
   headless pass does not verify visual rendering or a different OS.
5. Record precise versions, commands, evidence, licenses and untested behavior.
   Do not publish private paths, keys or assets. The user's offline kit README
   reports headless Godot, physics and some plugin checks by another agent; we
   have not independently reproduced those claims. No live MCP, GPU, Windows,
   asset export or visual gameplay test is claimed here.
