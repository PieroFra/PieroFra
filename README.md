
# Pierfrancesco Diodato (`PieroFra`)

[![XERJ Corpus Hub contributor](https://hub.xerj.org/contributors/PieroFra/badge.svg)](https://hub.xerj.org/contributors/PieroFra)
[![Blender](https://img.shields.io/badge/Blender-4.2%20LTS--5.2%2B-EA7600?logo=blender&logoColor=white)](https://www.blender.org/)
[![Automated Checks](https://img.shields.io/badge/Automated%20Checks-1430%2B%20verified%20checks-2EA043)](#by-the-numbers)
[![License](https://img.shields.io/badge/License-GPL--3.0--or--later-blue)](https://www.gnu.org/licenses/gpl-3.0.html)

> **I build production-ready Blender tools that make rigging and UV workflows faster, safer and reversible.**

CS & Game Dev Student | Aspiring Technical Artist & Blender Add-on Developer focused on rigging automation, non-destructive deformation workflows, and UV pipelines for Blender 4.2 LTS through 5.2+.

**Featured project: BBone to Bones (`v1.0.0`)**  
Convert Blender Bendy Bones (`bbone_segments > 1`) into game-ready bone chains (`<name>_seg_00..XX`) with curved joint boundary blending (`< 0.001 m`), one-click deform-only influence cap, non-destructive `Revert to BBones`, and 5 engine export presets (`UNITY`, `UNITY_GLTF`, `UNREAL`, `UNREAL_GLTF`, `GODOT`).  
[Vertical 9:16 MP4 (v0.2.1 demo)](https://github.com/PieroFra/bbone-to-bones/releases/download/v0.2.1/bbone_021_9x16.mp4) | [Live on Blender Extensions](https://extensions.blender.org/add-ons/bbone-to-bones/) | [GitHub Release v1.0.0](https://github.com/PieroFra/bbone-to-bones/releases/tag/v1.0.0) | [Documentation](https://github.com/PieroFra/bbone-to-bones#readme)

## Blender Pipeline Suite (4 Free Open-Source Add-ons)

https://github.com/user-attachments/assets/fe5c3579-d9e1-4ee6-a5ea-b08252c45f19

## Start Here

Not sure which add-on to try first? Pick your workflow:

The **Rigging Suite** consists of **3 independent rigging add-ons** (zero dependencies between them, automatically unified into a single **Rigging Suite** tab when installed together), **plus Intelligent UV Mapping** for texturing and game-engine UV prep. Pick your workflow:

1. **Exporting Bendy Bones to Unity, Unreal or Godot?** -> **[BBone to Bones](https://extensions.blender.org/add-ons/bbone-to-bones/)** (`v1.0.0`)
2. **Generating FK controllers from an existing `DEF_` skeleton?** -> **[DEF Controller Auto (`CTRL_DEF`)](https://extensions.blender.org/add-ons/ctrl-def/)** (`v1.0.0`)
3. **Wiring `MCH_` / `ORG_` / `DEF_` constraints across one or two armatures?** -> **[Auto Copy Transforms DEF (`A.C.T.D.`)](https://extensions.blender.org/add-ons/auto-copy-transforms-def/)** (`v1.6.0`)
4. **Preparing meshes for baking or game engines?** -> **[Intelligent UV Mapping](https://github.com/PieroFra/intelligent_uv)** (`v0.40.1`)
5. **Adding pose-driven muscles with capped weights to a game rig?** -> **[FlexForge](https://github.com/PieroFra/FlexForge)** (`v1.6.2`)

## By the Numbers

Every project here ships with a deterministic headless regression suite, published releases with SHA256 checksums, and CI-friendly verification scripts.

| Metric | Value |
|---|---|
| **Blender Compatibility** | Blender `4.2 LTS` through `5.2 LTS` (officially tested headless & GUI on 5.2 LTS) |
| **Automated Headless Verification** | **1430+ verified checks**: `913` in 19 suites on Auto Copy Transforms DEF (including real glTF export/reimport), `146` in 29 suites on Intelligent UV (CI on Blender 4.2 & 5.2), `69` checks + real GUI gate on CTRL_DEF, `24+` headless checks plus ZIP install, Godot/Unity round-trip and real GUI gate on BBone to Bones, `281` headless checks on FlexForge (Blender 4.2 - 5.2 LTS) |
| **Official Blender Extensions** | **4 approved & live** (`bbone-to-bones`, `ctrl-def`, `auto-copy-transforms-def`, `flexforge`), **0 external runtime dependencies** (100% Python stdlib + `bpy`) |

## Add-ons

<!-- AUTO-VERSIONS:START -->
| Add-on | Version | Extensions | Repo | Tracker |
|---|---|---|---|---|
| BBone to Bones | v1.0.0 | [Live listing](https://extensions.blender.org/add-ons/bbone-to-bones/) | [PieroFra/bbone-to-bones](https://github.com/PieroFra/bbone-to-bones) | [Issues](https://github.com/PieroFra/bbone-to-bones/issues) |
| DEF Controller Auto (`CTRL_DEF`) | v1.0.0 | [Live listing](https://extensions.blender.org/add-ons/ctrl-def/) | [PieroFra/def-controller-auto](https://github.com/PieroFra/def-controller-auto) | [Issues](https://github.com/PieroFra/def-controller-auto/issues) |
| Auto Copy Transforms DEF (`A.C.T.D.`) | v1.6.0 | [Live listing](https://extensions.blender.org/add-ons/auto-copy-transforms-def/) | [PieroFra/auto-copy-transforms-def](https://github.com/PieroFra/auto-copy-transforms-def) | [Issues](https://github.com/PieroFra/auto-copy-transforms-def/issues) |
| Intelligent UV Mapping | v0.40.1 | *GitHub Release* ([v0.40.1](https://github.com/PieroFra/intelligent_uv/releases/tag/v0.40.1), optional RizomUV bridge) | [PieroFra/intelligent_uv](https://github.com/PieroFra/intelligent_uv) | [Issues](https://github.com/PieroFra/intelligent_uv/issues) |
| FlexForge | v1.6.2 | [Live listing](https://extensions.blender.org/add-ons/flexforge/) | [PieroFra/FlexForge](https://github.com/PieroFra/FlexForge) | [Issues](https://github.com/PieroFra/FlexForge/issues) |<!-- AUTO-VERSIONS:END -->

### BBone to Bones (v1.0.0)

Converts Blender Bendy Bones (`bbone_segments > 1`) into game-ready bone chains (`<name>_seg_00..XX`) with curved joint boundary blending (`< 0.001 m`), one-click deform-only influence cap, non-destructive `Revert to BBones`, and 5 engine export presets (`UNITY`, `UNITY_GLTF`, `UNREAL`, `UNREAL_GLTF`, `GODOT`). Approved and live on [Blender Extensions](https://extensions.blender.org/add-ons/bbone-to-bones/) and published as [GitHub Release v1.0.0](https://github.com/PieroFra/bbone-to-bones/releases/tag/v1.0.0).

### DEF Controller Auto (`CTRL_DEF` v1.0.0)

Generates tracked, color-coded FK controllers with shared custom shapes from the `DEF_` chain. Zero dependency cycles, deterministic naming, IK/FK snap & multi-chain bake, rig check/migrate, and a 1-click synergy with Auto Copy Transforms DEF for a complete controller + constraint pipeline.

### Auto Copy Transforms DEF (`A.C.T.D.` v1.6.0)

Deterministic automation of Copy Transforms / Rotation / Location / Scale constraints between a source armature (`MCH_`) and destination armatures (`DEF_`, `ORG_`). Live preview, pattern learning, reversible JSON registry, and Bake & Export prep verified by real glTF round-trip tests. Approved on [Blender Extensions](https://extensions.blender.org/add-ons/auto-copy-transforms-def/) and indexed on the [XERJ Corpus Hub](https://hub.xerj.org/contributors/PieroFra).

### Intelligent UV Mapping (v0.40.1)

Automated UV unwrapping driven by curvature (VSA shape clustering), seam pinning, global texel density control, UDIM multi-tile workflows, and an optional bridge with RizomUV via Live Link, Lua scripting, or full automation.

[GitHub Release v0.40.1](https://github.com/PieroFra/intelligent_uv/releases/tag/v0.40.1) | [Direct ZIP Download](https://github.com/PieroFra/intelligent_uv/releases/download/v0.40.1/intelligent_uv-0.40.1.zip) | [Documentation](https://github.com/PieroFra/intelligent_uv#readme)

### FlexForge (v1.6.2)

Pose-driven muscle deformation for game-ready rigs: muscle capsules with anatomical taper and directional bias, weight transfer and mirror with L/R mapping, influence cap (4 weights max), shape key and bounce baking, and a glTF export with engine round-trip checks on Godot and Unity. Approved and live on [Blender Extensions](https://extensions.blender.org/add-ons/flexforge/). Verified by a headless regression suite (281 checks) on Blender 4.2 - 5.2 LTS.

## Demos

### BBone to Bones: Bendy Bones to game-ready chains

https://github.com/user-attachments/assets/d49f447e-81c0-4146-9226-3ae89dd0cf38

### DEF Controller Auto: FK controller generation from a `DEF_` chain

https://github.com/user-attachments/assets/d5d18de4-0b35-4eca-9a22-9807d5ef4429

[Vertical 9:16 cut (v0.3.3)](https://github.com/PieroFra/def-controller-auto/releases/download/v0.3.3/ctrldef_033_9x16.mp4) — previous release

### Auto Copy Transforms DEF: constraint automation with live preview

https://github.com/user-attachments/assets/c70e3be3-eef7-4e84-a163-6c28bcfa514c

[Vertical 9:16 cut (v1.3.1)](https://github.com/PieroFra/auto-copy-transforms-def/releases/download/v1.3.1/actd_131_9x16.mp4) — previous release

### Intelligent UV Mapping: curvature-driven unwrap and texel density

https://github.com/user-attachments/assets/01327fa9-2383-42e1-8653-909fab2f58db

## Roadmap & Active Maintenance

All five projects are actively maintained with recurring verification passes:

- **BBone to Bones**: engine round-trip regression on Godot and Unity, and release archive SHA256 validation.

- **DEF Controller Auto (`CTRL_DEF`)**: custom widget library presets, multi-limb batch templates, and Blender 4.2 - 5.2 LTS CI matrix.
- **Auto Copy Transforms DEF (`A.C.T.D.`)**: one-click restore operator from `actd_replace_backup_*.json` snapshots, extended multi-armature batch rules, and automated release archive validation in CI.
- **Intelligent UV Mapping**: headless end-to-end UV pipeline regression suite and clean-install gate verification on virgin Blender profiles.

## Contact & Collaboration

I am open to collaborations, Python/Blender tool development, technical art pipelines, and freelance work.

> **What rigging or UV step is still slowing you down?** Open an issue on any tracker with the workflow you want automated next.

- **GitHub Issues & Inquiries**: [@PieroFra](https://github.com/PieroFra) on GitHub (or open an issue on the relevant repository tracker)
- **Blender Extensions**: [BBone to Bones](https://extensions.blender.org/add-ons/bbone-to-bones/) (approved & live) | [CTRL_DEF](https://extensions.blender.org/add-ons/ctrl-def/) (approved & live) | [A.C.T.D.](https://extensions.blender.org/add-ons/auto-copy-transforms-def/) (approved & live) | [FlexForge](https://extensions.blender.org/add-ons/flexforge/) (approved & live) | [Author profile](https://extensions.blender.org/author/96040/)
- **XERJ Corpus Hub**: [hub.xerj.org/contributors/PieroFra](https://hub.xerj.org/contributors/PieroFra)
- **Reddit**: [u/Previous-Nebula7736](https://www.reddit.com/user/Previous-Nebula7736/) (release posts and workflow threads on `r/blender`)
- **ArtStation**: [artstation.com/pierofra](https://www.artstation.com/pierofra/)
