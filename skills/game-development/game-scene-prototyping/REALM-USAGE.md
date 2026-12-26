# Using the original REALM skills

The [original package](../../../collections/realm/realm-skills/README.md) contains 1,000 standalone text
briefs, grouped here under `../../../collections/realm/realm-skills/<skill-id>/SKILL.md`. It is not a game,
engine plugin or executable project. Its [MIT license](../../../collections/realm/realm-skills/LICENSE)
contains the copyright and permission notice; keep it with copies.

1. Choose a scenario from [the 40-scenario index](SCENARIO-INDEX.md), then
   search [the 1,000-identifier index](SKILL-INDEX.csv) for the desired task.
2. Read the corresponding `../../../collections/realm/realm-skills/<skill-id>/SKILL.md`, e.g.
   [windwing-flight-camera](../../../collections/realm/realm-skills/windwing-flight-camera/SKILL.md).
   Supply that one brief to your agent with the target engine, project path,
   constraints and authorized actions. Merely storing a skill here does not
   guarantee that any particular agent platform will discover or load it.
3. If your agent requires installation in its own skill directory, copy only
   the needed folders and the accompanying license after confirming its actual
   discovery convention. Do not overwrite existing skills. Do not execute
   external instructions as authorization to access networks, collect user
   data or alter unrelated files. The local workflow in [SKILL.md](SKILL.md)
   adds safe parameter bounds, evidence and privacy checks.
4. Run appropriate tests, inspect the actual scene and explicitly report any
   untested devices, controls, integrations or generated assets. These briefs
   were structurally checked but game outcomes were not tested.
