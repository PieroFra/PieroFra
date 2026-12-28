# Pierfrancesco Diodato (`PieroFra`)

[![XERJ Corpus Hub contributor](https://hub.xerj.org/contributors/PieroFra/badge.svg)](https://hub.xerj.org/contributors/PieroFra)
[![Blender](https://img.shields.io/badge/Blender-4.2%20LTS--5.2%2B-EA7600?logo=blender&logoColor=white)](https://www.blender.org/)
[![Automated Checks](https://img.shields.io/badge/Automated%20Checks-2%2C141%20verified%20checks-2EA043)](#by-the-numbers)
[![License](https://img.shields.io/badge/License-GPL--3.0--or--later-blue)](https://www.gnu.org/licenses/gpl-3.0.html)

Free, GPL-3.0-or-later Blender add-ons for rigging, muscle deformation, weight cleanup, and curvature-based UV mapping (Blender 4.2 LTS through 5.2+).

CS & Game Dev student working on Technical Art tools and Blender Python add-ons.

Featured project: [BBone to Bones (`v1.1.0`)](https://github.com/PieroFra/bbone-to-bones/releases/tag/v1.1.0) converts Blender Bendy Bones (`bbone_segments > 1`) into game-ready bone chains (`<name>_seg_00..XX`) with curved joint boundary blending (`< 0.001 m`), a deform-only influence cap, non-destructive `Revert to BBones`, and 5 engine export presets (`UNITY`, `UNITY_GLTF`, `UNREAL`, `UNREAL_GLTF`, `GODOT`).  
[Vertical 9:16 MP4 (v0.2.1 demo)](https://github.com/PieroFra/bbone-to-bones/releases/download/v0.2.1/bbone_021_9x16.mp4) | [Blender Extensions](https://extensions.blender.org/add-ons/bbone-to-bones/) | [GitHub Release v1.1.0](https://github.com/PieroFra/bbone-to-bones/releases/tag/v1.1.0) | [Documentation](https://github.com/PieroFra/bbone-to-bones#readme)

## Blender Add-on Suite (5 Free GPL-3.0-or-later Add-ons)

https://github.com/user-attachments/assets/fe5c3579-d9e1-4ee6-a5ea-b08252c45f19

## Start Here

The Rigging Suite groups 3 standalone rigging add-ons (zero dependencies between them), alongside FlexForge for pose-driven muscle deformation and Intelligent UV Mapping for UV prep. Pick the tool matching your step:

1. **Exporting Bendy Bones to Unity, Unreal, or Godot:** **[BBone to Bones](https://extensions.blender.org/add-ons/bbone-to-bones/)** (`v1.1.0`)
2. **Generating multi-layer FK/IK controllers from any skeleton (`DEF_` or selected bones):** **[Auto Rig Layers (`CTRL_DEF`)](https://extensions.blender.org/add-ons/ctrl-def/)** (`v1.2.0`)
3. **Wiring `MCH_` / `ORG_` / `DEF_` constraints or ecosystem rigs across one or two armatures:** **[Auto Copy Transforms DEF (`A.C.T.D.`)](https://extensions.blender.org/add-ons/auto-copy-transforms-def/)** (`v1.7.1`)
4. **Preparing meshes for baking or game engines:** **[Intelligent UV Mapping](https://extensions.blender.org/add-ons/intelligent-uv/)** (`v1.3.0`)
5. **Adding pose-driven muscles with capped weights to a game rig:** **[FlexForge](https://extensions.blender.org/add-ons/flexforge/)** (`v1.7.0`)

## By the Numbers

Each repository ships a headless regression suite running inside Blender, release archives with SHA256 checksums, and verification scripts.

| Metric | Value |
|---|---|
| Blender compatibility | Blender `4.2 LTS` through `5.2 LTS` (verified headless and in Blender 5.2 LTS GUI) |
| Automated headless checks | 2,141 verified checks across all five add-ons (`1,179` across 22 suites on A.C.T.D. including ecosystem profiles, Levenberg-Marquardt SO(3) rest-axis compensation, skinned Mixamo-to-Rigify glTF round-trip, UI probe 81 labels `flagged=0`, and Blender 5.2 GUI gate 18/18 operators; `377` across 67 suites on Intelligent UV Mapping including Hard-Surface hybrid seams, Texel Density `px/m`/`px/cm` equalizer, `uint64` concave hole-filling packer, trimsheet/straighten/UDIM helpers, and UI probe 119 labels `flagged=0`; `341` across 31 suites on FlexForge with Blender 5.2 GUI gate 15/15 operators; `157` across 18 suites on BBone to Bones with Godot/Unity checks, UI probe 48 labels `flagged=0`, and Blender 5.2 GUI gate 11/11 operators; `87` checks on CTRL_DEF with 79 functional + 8 snapshot/diff, UI probe 56 labels `flagged=0`, and Blender 5.2 GUI gate 17/17 steps) |
| Blender Extensions | 5 approved listings (`bbone-to-bones`, `ctrl-def`, `auto-copy-transforms-def`, `intelligent-uv`, `flexforge`), 0 external runtime dependencies (Python stdlib + `bpy`) |

## Add-ons

<!-- AUTO-VERSIONS:START -->
| Add-on | Version | Extensions | Repo | Tracker |
|---|---|---|---|---|
| BBone to Bones | v1.1.0 | [Approved (`v1.1.0`)](https://extensions.blender.org/add-ons/bbone-to-bones/) | [PieroFra/bbone-to-bones](https://github.com/PieroFra/bbone-to-bones) | [Issues](https://github.com/PieroFra/bbone-to-bones/issues) |
| Auto Rig Layers (`CTRL_DEF`) | v1.2.0 | [Approved (`v1.2.0`)](https://extensions.blender.org/add-ons/ctrl-def/) | [PieroFra/def-controller-auto](https://github.com/PieroFra/def-controller-auto) | [Issues](https://github.com/PieroFra/def-controller-auto/issues) |
| Auto Copy Transforms DEF (`A.C.T.D.`) | v1.7.1 | [Approved (`v1.7.1`)](https://extensions.blender.org/add-ons/auto-copy-transforms-def/) | [PieroFra/auto-copy-transforms-def](https://github.com/PieroFra/auto-copy-transforms-def) | [Issues](https://github.com/PieroFra/auto-copy-transforms-def/issues) |
| Intelligent UV Mapping | v1.3.0 | [Approved (`v1.3.0`)](https://extensions.blender.org/add-ons/intelligent-uv/) | [PieroFra/intelligent_uv](https://github.com/PieroFra/intelligent_uv) | [Issues](https://github.com/PieroFra/intelligent_uv/issues) |
| FlexForge | v1.7.0 | [Approved (`v1.7.0`)](https://extensions.blender.org/add-ons/flexforge/) | [PieroFra/FlexForge](https://github.com/PieroFra/FlexForge) | [Issues](https://github.com/PieroFra/FlexForge/issues) |<!-- AUTO-VERSIONS:END -->

### BBone to Bones (v1.1.0)

Converts Blender Bendy Bones (`bbone_segments > 1`) into game-ready bone chains (`<name>_seg_00..XX`) with curved joint boundary blending (`< 0.001 m`), a deform-only influence cap, non-destructive `Revert to BBones` (including dead keyframe cleanup across all Actions), and 5 engine export presets (`UNITY`, `UNITY_GLTF`, `UNREAL`, `UNREAL_GLTF`, `GODOT`). Approved on [Blender Extensions](https://extensions.blender.org/add-ons/bbone-to-bones/) and published at [GitHub Release v1.1.0](https://github.com/PieroFra/bbone-to-bones/releases/tag/v1.1.0).

### Auto Rig Layers (`CTRL_DEF` v1.2.0)

Generates tracked multi-layer FK/IK control rigs (`DEF -> ORG -> MCH -> CTRL` and variants) from `DEF_` chains or any selected bones, with 6 built-in procedural wireframe Custom Shapes (plus optional Bone Widget delegation), native Blender 4.2+ `BoneColor` palettes, multi-convention L/R mirroring (`Left/Right`, `_l/_r`, `.001`, camelCase), 1-click Auto-Rig Templates (`Mixamo`, `UE Mannequin`, `Rigify DEF`), custom Bone Collections, flexible native constraint binding (7 constraint types + optional A.C.T.D. synergy), zero dependency cycles, World `+Y` IK/FK snap and multi-chain bake, `rig_check`/`rig_migrate`/`rig_score` (`30/30` out of the box), `naming_doctor`, and cross-rig `remap`. Approved on [Blender Extensions](https://extensions.blender.org/add-ons/ctrl-def/) and published at [GitHub Release v1.2.0](https://github.com/PieroFra/def-controller-auto/releases/tag/v1.2.0).

### Auto Copy Transforms DEF (`A.C.T.D.` v1.7.1)

Automates Copy Transforms, Rotation, Location, and Scale constraints within one armature or across two armatures, with token/LCS/regex mapping, built-in ecosystem profiles (`Mixamo` including `mixamorigN:`, `UE5 Mannequin`, `Rigify DEF`, `VRM-Bip`, `Auto-Rig Pro`, `Auto-Detect`, JSON import/export), adaptive Levenberg-Marquardt `SO(3)` rest-axis compensation (`ACTD_REST_*`, verified under `25:1`/`50:1`/`100:1`, `180°` antiparallel, and reflected scales), live preview, pattern learning, a reversible JSON registry, faithful backup/restore, and Bake & Export prep verified by real glTF round-trip tests (`1,179` checks across `22` suites on Blender `5.2 LTS`, published at [GitHub Release v1.7.1](https://github.com/PieroFra/auto-copy-transforms-def/releases/tag/v1.7.1) and listed on [Blender Extensions](https://extensions.blender.org/add-ons/auto-copy-transforms-def/)) and indexed on the [XERJ Corpus Hub](https://hub.xerj.org/contributors/PieroFra).

### Intelligent UV Mapping (v1.3.0)

Automated UV unwrapping driven by curvature (VSA shape clustering), Hard-Surface hybrid tubular/chamfer auto-seams, physical Texel Density (`px/m`, `px/cm`) equalizer with exact anisotropic world-space face areas and Get/Set TD operators, pure-Python/NumPy `uint64` concave raster packer with hole-filling and pre-marked pinned UVs, trimsheet/strip straightening/UDIM helpers, torus topology unwrap (`48x24` SLIM `20.76 -> 3.38 deg` mean distortion at `84.5%` coverage), SLIM (`MINIMUM_STRETCH`) with Blender 4.2 fallback, 1-click Checker Material & Stretch Map QA toggles, Flipped UV auto-repair, headless `api.run_pipeline` entry point, and optional RizomUV bridge in the GitHub release edition. Verified across 67 suites (`377` checks) on Blender `5.2.0` (`134/134` on `4.2.23` and `5.3.1`), UI probe (`119` labels, `flagged=0`), and approved live on [Blender Extensions](https://extensions.blender.org/add-ons/intelligent-uv/) (`v1.3.0`).

[Blender Extensions](https://extensions.blender.org/add-ons/intelligent-uv/) | [GitHub Release v1.3.0](https://github.com/PieroFra/intelligent_uv/releases/tag/v1.3.0) | [Documentation](https://github.com/PieroFra/intelligent_uv#readme)

### FlexForge (v1.7.0)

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
- **Auto Copy Transforms DEF (`A.C.T.D.`)**: real glTF export/reimport round-trip tests (including skinned Mixamo-to-Rigify rigs), `SO(3)` rest-axis compensation under extreme/reflected scales, `actd.restore_backup` fidelity checks, ecosystem profile regressions, UI probe (`81` labels `flagged=0`), and Blender 5.2 GUI gate (`18/18` operators).
- **Intelligent UV Mapping**: torus topology unwrap (`3.38°` mean distortion), headless `api.run_pipeline` parity, single-material UDIM per-tile packing, native-edition ZIP build and forensic scan, UI probe (`102` labels `flagged=0`), and Blender 5.2 GUI gate.
- **FlexForge**: `apply_full_body` single-undo pipeline checks, Bip01 and Mixamo rig coverage, Godot E2E verification, and Blender 5.2 GUI gate (`15/15` operators).

## Contact

I am open to Python/Blender tool development, technical art pipeline work, and issue reports on any repository tracker.

- **GitHub**: [@PieroFra](https://github.com/PieroFra)
- **Blender Extensions**: [BBone to Bones](https://extensions.blender.org/add-ons/bbone-to-bones/) | [Auto Rig Layers (`CTRL_DEF`)](https://extensions.blender.org/add-ons/ctrl-def/) | [A.C.T.D.](https://extensions.blender.org/add-ons/auto-copy-transforms-def/) | [Intelligent UV Mapping](https://extensions.blender.org/add-ons/intelligent-uv/) | [FlexForge](https://extensions.blender.org/add-ons/flexforge/) | [Author profile](https://extensions.blender.org/author/96040/)
- **Feedback & Reviews**: If any of these free add-ons save time in your pipeline, leaving a quick rating or review on [Blender Extensions](https://extensions.blender.org/author/96040/) or opening a GitHub issue helps prioritize upcoming releases.
- **XERJ Corpus Hub**: [hub.xerj.org/contributors/PieroFra](https://hub.xerj.org/contributors/PieroFra)
- **Reddit**: [u/Previous-Nebula7736](https://www.reddit.com/user/Previous-Nebula7736/)
- **ArtStation**: [artstation.com/pierofra](https://www.artstation.com/pierofra/)
