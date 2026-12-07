# Pierfrancesco Diodato (`PieroFra`)

[![XERJ Corpus Hub contributor](https://hub.xerj.org/contributors/PieroFra/badge.svg)](https://hub.xerj.org/contributors/PieroFra)
[![Blender](https://img.shields.io/badge/Blender-4.2%20LTS--5.2%2B-EA7600?logo=blender&logoColor=white)](https://www.blender.org/)
[![Automated Checks](https://img.shields.io/badge/Automated%20Checks-1%2C724%20verified%20checks-2EA043)](#by-the-numbers)
[![License](https://img.shields.io/badge/License-GPL--3.0--or--later-blue)](https://www.gnu.org/licenses/gpl-3.0.html)

Free, GPL-3.0-or-later Blender add-ons for rigging, muscle deformation, weight cleanup, and curvature-based UV mapping (Blender 4.2 LTS through 5.2+).

CS & Game Dev student working on Technical Art tools and Blender Python add-ons.

Featured project: [BBone to Bones (`v1.0.0`)](https://github.com/PieroFra/bbone-to-bones/releases/tag/v1.0.0) converts Blender Bendy Bones (`bbone_segments > 1`) into game-ready bone chains (`<name>_seg_00..XX`) with curved joint boundary blending (`< 0.001 m`), a deform-only influence cap, non-destructive `Revert to BBones`, and 5 engine export presets (`UNITY`, `UNITY_GLTF`, `UNREAL`, `UNREAL_GLTF`, `GODOT`).  
[Vertical 9:16 MP4 (v0.2.1 demo)](https://github.com/PieroFra/bbone-to-bones/releases/download/v0.2.1/bbone_021_9x16.mp4) | [Blender Extensions](https://extensions.blender.org/add-ons/bbone-to-bones/) | [GitHub Release v1.0.0](https://github.com/PieroFra/bbone-to-bones/releases/tag/v1.0.0) | [Documentation](https://github.com/PieroFra/bbone-to-bones#readme)

## Blender Add-on Suite (5 Free GPL-3.0-or-later Add-ons)

https://github.com/user-attachments/assets/fe5c3579-d9e1-4ee6-a5ea-b08252c45f19

## Start Here

The Rigging Suite groups 3 standalone rigging add-ons (zero dependencies between them; when installed together they share a single Rigging Suite sidebar tab), alongside FlexForge for pose-driven muscle deformation and Intelligent UV Mapping for UV prep. Pick the tool matching your step:

1. **Exporting Bendy Bones to Unity, Unreal, or Godot:** **[BBone to Bones](https://extensions.blender.org/add-ons/bbone-to-bones/)** (`v1.0.0`)
2. **Generating FK/IK controllers from an existing `DEF_` skeleton:** **[DEF Controller Auto (`CTRL_DEF`)](https://extensions.blender.org/add-ons/ctrl-def/)** (`v1.0.0`)
3. **Wiring `MCH_` / `ORG_` / `DEF_` constraints across one or two armatures:** **[Auto Copy Transforms DEF (`A.C.T.D.`)](https://extensions.blender.org/add-ons/auto-copy-transforms-def/)** (`v1.6.0`)
4. **Preparing meshes for baking or game engines:** **[Intelligent UV Mapping](https://extensions.blender.org/add-ons/intelligent-uv/)** (`v1.0.0`)
5. **Adding pose-driven muscles with capped weights to a game rig:** **[FlexForge](https://github.com/PieroFra/FlexForge)** (`v1.6.2`)

## By the Numbers

Each repository ships a headless regression suite running inside Blender, release archives with SHA256 checksums, and verification scripts.

| Metric | Value |
|---|---|
| Blender compatibility | Blender `4.2 LTS` through `5.2 LTS` (verified headless and in Blender 5.2 LTS GUI) |
| Automated headless checks | 1,724 verified checks across all five add-ons (`944` across 20 suites on A.C.T.D. with glTF export/reimport, UI probe 77 labels `flagged=0`, and Blender 5.2 GUI gate 18/18 operators; `303` across 27 suites on FlexForge with Blender 5.2 GUI gate 15/15 operators; `262` across 51 suites on Intelligent UV Mapping including smoke 14 and pipeline 13, Blender 4.2.23/5.2.3 Linux and Windows CI, UI probe 91 labels `flagged=0`, `G3_NATIVE OK`, and Blender 5.2 GUI gate; `143` across 16 suites on BBone to Bones with Godot/Unity checks, UI probe 43 labels `flagged=0`, and Blender 5.2 GUI gate 11/11 operators; `72` checks on CTRL_DEF with 64 functional + 8 snapshot/diff, UI probe 56 labels `flagged=0`, and Blender 5.2 GUI gate 17/17 steps) |
| Blender Extensions | 5 approved listings (`bbone-to-bones`, `ctrl-def`, `auto-copy-transforms-def`, `intelligent-uv`, `flexforge`), 0 external runtime dependencies (Python stdlib + `bpy`) |

## Add-ons

<!-- AUTO-VERSIONS:START -->
| Add-on | Version | Extensions | Repo | Tracker |
|---|---|---|---|---|
| BBone to Bones | v1.0.0 | [Approved (`v1.0.0`)](https://extensions.blender.org/add-ons/bbone-to-bones/) | [PieroFra/bbone-to-bones](https://github.com/PieroFra/bbone-to-bones) | [Issues](https://github.com/PieroFra/bbone-to-bones/issues) |
| DEF Controller Auto (`CTRL_DEF`) | v1.0.0 | [Approved (`v1.0.0`)](https://extensions.blender.org/add-ons/ctrl-def/) | [PieroFra/def-controller-auto](https://github.com/PieroFra/def-controller-auto) | [Issues](https://github.com/PieroFra/def-controller-auto/issues) |
| Auto Copy Transforms DEF (`A.C.T.D.`) | v1.6.0 | [Approved (`v1.6.0`)](https://extensions.blender.org/add-ons/auto-copy-transforms-def/) | [PieroFra/auto-copy-transforms-def](https://github.com/PieroFra/auto-copy-transforms-def) | [Issues](https://github.com/PieroFra/auto-copy-transforms-def/issues) |
| Intelligent UV Mapping | v1.0.0 | [Approved (`v1.0.0`)](https://extensions.blender.org/add-ons/intelligent-uv/) | [PieroFra/intelligent_uv](https://github.com/PieroFra/intelligent_uv) | [Issues](https://github.com/PieroFra/intelligent_uv/issues) |
| FlexForge | v1.6.2 | [Approved (`v1.6.2`)](https://extensions.blender.org/add-ons/flexforge/) | [PieroFra/FlexForge](https://github.com/PieroFra/FlexForge) | [Issues](https://github.com/PieroFra/FlexForge/issues) |<!-- AUTO-VERSIONS:END -->

### BBone to Bones (v1.0.0)

Converts Blender Bendy Bones (`bbone_segments > 1`) into game-ready bone chains (`<name>_seg_00..XX`) with curved joint boundary blending (`< 0.001 m`), a deform-only influence cap, non-destructive `Revert to BBones` (including dead keyframe cleanup across all Actions), and 5 engine export presets (`UNITY`, `UNITY_GLTF`, `UNREAL`, `UNREAL_GLTF`, `GODOT`). Approved on [Blender Extensions](https://extensions.blender.org/add-ons/bbone-to-bones/) and published at [GitHub Release v1.0.0](https://github.com/PieroFra/bbone-to-bones/releases/tag/v1.0.0).

### DEF Controller Auto (`CTRL_DEF` v1.0.0)

Generates tracked, color-coded FK controllers with shared custom shapes from a `DEF_` chain (`DEF -> ORG -> MCH -> CTRL` and variants) with zero dependency cycles, IK/FK snap and multi-chain bake, legacy rig check and one-click migration (`ctrl_def.rig_check`, `ctrl_def.rig_migrate`), and direct binding through A.C.T.D. or native `COPY_TRANSFORMS` constraints. Approved on [Blender Extensions](https://extensions.blender.org/add-ons/ctrl-def/).

### Auto Copy Transforms DEF (`A.C.T.D.` v1.6.0)

Automates Copy Transforms, Rotation, Location, and Scale constraints between a source armature (`MCH_`) and destination armatures (`DEF_`, `ORG_`), with live preview, pattern learning, a reversible JSON registry, and Bake & Export prep verified by real glTF round-trip tests. Approved on [Blender Extensions](https://extensions.blender.org/add-ons/auto-copy-transforms-def/) and indexed on the [XERJ Corpus Hub](https://hub.xerj.org/contributors/PieroFra).

### Intelligent UV Mapping (v1.0.0)

Automated UV unwrapping driven by curvature (VSA shape clustering), seam pinning, real fill-ratio scaling (`target_coverage`), global texel density normalization, single-material and multi-material UDIM packing, explicit UV layer ownership, linked-mesh batching, a headless `api.run_pipeline` entry point, and an optional RizomUV bridge in the GitHub release edition. Verified across 51 suites (`262` checks) on Blender `4.2.23` and `5.2.3` (Linux and Windows CI) and `5.2.0 LTS` locally, `G3_NATIVE OK` native extension build, UI probe (`91` labels, `flagged=0`), and Blender 5.2 GUI gate (`docs/GATE_G1_CHECKLIST.md`). Approved on [Blender Extensions](https://extensions.blender.org/add-ons/intelligent-uv/) (`v1.0.0` native edition) and published at [GitHub Release v1.0.0](https://github.com/PieroFra/intelligent_uv/releases/tag/v1.0.0) (with optional RizomUV bridge).

[Blender Extensions](https://extensions.blender.org/add-ons/intelligent-uv/) | [GitHub Release v1.0.0](https://github.com/PieroFra/intelligent_uv/releases/tag/v1.0.0) | [Direct ZIP Download](https://github.com/PieroFra/intelligent_uv/releases/download/v1.0.0/intelligent_uv-1.0.0.zip) | [Documentation](https://github.com/PieroFra/intelligent_uv#readme)

### FlexForge (v1.6.2)

Pose-driven muscle deformation for game-ready rigs: helper chains with anatomical taper and directional drivers, capsule skinning with torso half-space planes, weight transfer and L/R mirror, a 4-weight influence cap, shape key and timeline bounce baking, LOD-aware engine budget checks, and glTF (`.glb`) export checked against Godot and Unity. Approved on [Blender Extensions](https://extensions.blender.org/add-ons/flexforge/).

## Demos

### BBone to Bones: Bendy Bones to game-ready chains

https://github.com/user-attachments/assets/d49f447e-81c0-4146-9226-3ae89dd0cf38

### DEF Controller Auto: FK controller generation from a `DEF_` chain

https://github.com/user-attachments/assets/d5d18de4-0b35-4eca-9a22-9807d5ef4429

[Vertical 9:16 cut (v0.3.3)](https://github.com/PieroFra/def-controller-auto/releases/download/v0.3.3/ctrldef_033_9x16.mp4) (previous release)

### Auto Copy Transforms DEF: constraint automation with live preview

https://github.com/user-attachments/assets/c70e3be3-eef7-4e84-a163-6c28bcfa514c

[Vertical 9:16 cut (v1.3.1)](https://github.com/PieroFra/auto-copy-transforms-def/releases/download/v1.3.1/actd_131_9x16.mp4) (previous release)

### Intelligent UV Mapping: curvature-driven unwrap and texel density

https://github.com/user-attachments/assets/01327fa9-2383-42e1-8653-909fab2f58db

## Active Maintenance

All five repositories run recurring regression suites and Blender 4.2/5.2 verification gates:

- **BBone to Bones**: local bug-hunt regressions (`tests/test_bug_hunt_suite.py`), engine export checks on Godot and Unity, and Blender 5.2 GUI gate.
- **DEF Controller Auto (`CTRL_DEF`)**: Blender 4.2 and 5.2 LTS CI matrix, snapshot diff checks, UI probe (`flagged=0`), and Blender 5.2 GUI gate.
- **Auto Copy Transforms DEF (`A.C.T.D.`)**: real glTF export/reimport round-trip tests, `actd.restore_backup` fidelity checks, separate-armature mapping regressions, UI probe (`flagged=0`), and Blender 5.2 GUI gate (`18/18` operators).
- **Intelligent UV Mapping**: headless `api.run_pipeline` parity, single-material UDIM per-tile packing, native-edition ZIP build and forensic scan, UI probe, and Blender 5.2 GUI gate.
- **FlexForge**: `apply_full_body` single-undo pipeline checks, Bip01 and Mixamo rig coverage, Godot E2E verification, and Blender 5.2 GUI gate (`15/15` operators).

## Contact

I am open to Python/Blender tool development, technical art pipeline work, and issue reports on any repository tracker.

- **GitHub**: [@PieroFra](https://github.com/PieroFra)
- **Blender Extensions**: [BBone to Bones](https://extensions.blender.org/add-ons/bbone-to-bones/) | [CTRL_DEF](https://extensions.blender.org/add-ons/ctrl-def/) | [A.C.T.D.](https://extensions.blender.org/add-ons/auto-copy-transforms-def/) | [FlexForge](https://extensions.blender.org/add-ons/flexforge/) | [Author profile](https://extensions.blender.org/author/96040/)
- **XERJ Corpus Hub**: [hub.xerj.org/contributors/PieroFra](https://hub.xerj.org/contributors/PieroFra)
- **Reddit**: [u/Previous-Nebula7736](https://www.reddit.com/user/Previous-Nebula7736/)
- **ArtStation**: [artstation.com/pierofra](https://www.artstation.com/pierofra/)
