# Michigan 18

Assetto Corsa Formula SAE autocross track maintained by UBCO Motorsports Vehicle Dynamics. This revision combines static cones, `fast_lane.ai`, and visible start and finish markings.

## Install in Content Manager

1. Download the installable ZIP from [Releases](https://github.com/UBCO-Motorsports/AC-Michigan-18-Track/releases). In Content Manager, select **Install from a file** and install the ZIP. Choose the update for the existing track if prompted.
2. Select the version you installed and start a **Practice** session. The v0.2 build appears as **Michigan 18 | v0.2**. The [2026-11-21 release](https://github.com/UBCO-Motorsports/AC-Michigan-18-Track/releases/tag/2026-11-21) is labelled **Michigan 18 (Complete)**.
3. Look for the painted **START** label and solid stripe at the start, and the checkered stripe at the finish.

If you already installed the older [team Drive ZIP](https://drive.google.com/file/d/1yjAOhHDrLDwejy9hCoxCytk4Os2ywlto/view), you can add the markings without reinstalling the track. Download [michigan18_gate_markings.kn5](michigan18_gate_markings.kn5) and [models.ini](models.ini). Back up your existing `models.ini`, then copy both files into `Assetto Corsa\content\tracks\michigan18_complete`. If you customized your `models.ini`, keep it and add the markings model block.

## Track files

| File | Purpose |
| --- | --- |
| `fast_lane.ai` | Timing reference packaged as `ai/fast_lane.ai`. The Drive ZIP includes the same file. |
| `models.ini` | Loads the base track, static cone colliders, and markings overlay. |
| `michigan18_gate_markings.kn5` | Start and finish markings and signs aligned to the existing timing gates. |
| `course_profile.json` | Source for the packaged course settings and versioned display name. |
| `course_definition.json` | Historical course definition used by the existing recorder. |

## Build a release

Download the installable **Michigan 18 (Complete).zip** attached to the [2026-11-21 release](https://github.com/UBCO-Motorsports/AC-Michigan-18-Track/releases/tag/2026-11-21) for base models and textures. From the repository root, run the following with Python 3.11 or later.

```powershell
python build_track.py "C:\path\to\Michigan 18 (Complete).zip"
```

The v0.2 build writes `dist/Michigan 18 v0.2.zip`. It installs under `michigan18_complete`, copies the course profile to `telemetry/course_profile.json`, and generates `Michigan 18 | v0.2` in the track's `ui/ui_track.json`. The builder checks SHA-256 against the AI line and the KN5 model that contains the timing gates.

## When to update the course profile

Edit the repository's `course_profile.json` and rebuild. The ZIP includes a copy at `telemetry/course_profile.json`.

| Change | What to update |
| --- | --- |
| Any track release | Set `track_release_version`. The builder uses it for the ZIP filename and the `Michigan 18 \| v<version>` display name. |
| Timed route or start/finish gate moves | Bump `course_version`. Recheck how `fast_lane.ai` crosses the gates, remeasure the timed route, and update the gate coordinates, gate source and distance fields as applicable. Align the visible markings with any moved gates. |
| Reported telemetry distance changes | Bump `course_version`. Update `reported_length_m` and `distance_basis`. v0.1 (course version `1`) uses 1,137.918 m. v0.2 (course version `2`) uses 1,124.772 m and requires recorder profile support and Practice validation before release. |
| `fast_lane.ai` or the KN5 containing the timing gates changes | Inspect the timing differences first, then update the affected SHA-256 value in `timing_file_sha256`. Bump `course_version` if the timed route, gates or reported distance changes. |
| Visual-only update | Update `track_release_version` for the release. Keep `course_version` after checking that the timed route, gates and reported distance are unchanged. |

Keep the installed folder and `track_id` as `michigan18_complete`. The default layout uses an empty `layout_id`, as reported by Assetto Corsa. After a timing change, rebuild the ZIP and run the linked Practice checks before releasing it.

Schema version 1 stores length in metres. Each gate holds two `[X, Z]` world-space endpoints in metres, in left/right marker order. The `start_gate_xz` crossing precedes `finish_gate_xz` in driving order. `ai_path` and `timing_file_sha256` keys are relative to the installed track folder and use `/` separators. `track_release_version` and `course_version` are strings. Recorder support for consuming this file is tracked in [AC-Telemetry-Recorder #2](https://github.com/UBCO-Motorsports/AC-Telemetry-Recorder/issues/2).

See the [marked route](michigan18-course-map.svg) and [course measurement and validation](course-validation.md) for the offline distance result and the Practice checks.

Use the separate [AC Telemetry Recorder](https://github.com/UBCO-Motorsports/AC-Telemetry-Recorder) for corrected course-distance recordings. See the [team setup guide](https://docs.google.com/document/d/1uBjKs36olCbnxFhvyjbFYB98A_RKe98Nf78mkBiXUac/edit) for Assetto Corsa and Telemetry Tool prerequisites.

Based on [FSAE Michigan AutoX '18 Beta](https://www.overtake.gg/downloads/fsae-michigan-autox-18-beta.21013/) by tomhbehrendt and UBCO Motorsports' Static Cones (No Walls) build.
