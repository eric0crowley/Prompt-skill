---
name: sculta
description: Use when evaluating or generating headless parametric 3D mesh models with Sculta, previously Forma, including CLI, output inspection and cautious MCP integration.
---

# Sculta (formerly Forma)

[Sculta](https://github.com/wrong-nebula/sculta) is a third-party Rust-based
headless polyhedral modeling tool with a declarative pipe language, a CLI,
WASM distribution and MCP integration. The old GitHub Forma address redirects
to Sculta. This is an independently written guide, not the tool itself. It is
suitable for bounded parametric geometry and previews; it is **not** proof of a
complete Blender replacement for animation, sculpting, compositing or a full
interactive production pipeline. Capabilities and format support vary by
version and distribution: consult upstream's current format matrix and test
the actual target importer. Upstream also describes analytic STEP export in
newer documentation; don't infer support in a specific installed version.

## Safe workflow

1. Specify geometry, dimensions and units, intended format, tolerances, target
   viewer and rights. Obtain permission before installing packages, executing
   third-party code, accessing networks or modifying files. Inspect and pin the
   selected version and dependencies, review their provenance and licensing;
   `npx -y` is code execution, not a security check. npm package
   `sculta-3d@0.5.1` declares GPL-3.0-or-later; check current licenses and
   obligations for the distribution and downstream use.
2. Work in an isolated directory with non-sensitive inputs. Run `sculta spec`
   and `sculta --help` for the installed version. Build incrementally, set units
   explicitly, use strict checks, and specify `--scene` when exporting all
   named parts: without it the CLI exports the last modified part by default.
   Restrict output paths and avoid overwriting existing work.
3. Inspect the exported mesh for dimensions, topology, orientation and
   watertightness. A tool's own inspection is useful but not independent proof;
   cross-check with a separate viewer or mesh validator and downstream importer.
   Visually inspect previews, and test assembly, units, materials and format
   round trips as relevant. Geometry checks do not establish printability,
   structural safety or manufacturing tolerances.
4. Treat MCP servers and model scripts as untrusted code/data. Review binaries,
   configuration and dependencies; run with least privilege in a sandbox, limit
   filesystem roots and network access, avoid credentials, and don't expose an
   unauthenticated server. Path roots alone are not a proven security boundary.
   Do not run installation commands supplied by upstream pages blindly.
5. Report package, version, runtime, commands, geometry, units, outputs, checks,
   rights and untested aspects. Do not claim visual quality, independent mesh
   validation, downstream compatibility or benchmarks unless actually tested.

## Local smoke evidence and limitations

On the local workspace, Node 22.22.3 and npm `sculta-3d@0.5.1` (installed with
`--ignore-scripts`) ran a box minus a cylinder under strict mode, exporting GLB
and a 512×512 PNG. The tool's own `inspect` reported 72 vertices, 144 faces,
watertight mesh and zero non-manifold edges; basic file headers were checked.
The preview was not visually reviewed, no independent geometry validator or
round-trip importer was used, and MCP, native binary, STEP and security were not
tested. Generated files and dependency are local cache, not committed.

Upstream's self-reported benchmark table gives 67 paired trials across six
geometry tasks, aggregate Pass@3 of 95.5% versus 79.1% and 84,551 versus
294,661 completion tokens (about 3.49× fewer). The table includes a model with
only one paired task; results are not an independent reproduction and do not
establish generalized savings or replacement of Blender. Version, workload,
model, methodology and hardware matter; a larger per-model figure is not a
universal rate. See the [upstream benchmark](https://github.com/wrong-nebula/sculta#benchmarks).
