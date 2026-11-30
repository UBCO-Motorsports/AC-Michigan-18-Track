# Michigan 18

Assetto Corsa Formula SAE autocross track maintained by UBCO Motorsports Vehicle Dynamics. This revision combines static cones, Rayan's timing line, and visible start and finish markings.

## Install in Content Manager

1. Download the installable ZIP from [Releases](https://github.com/UBCO-Motorsports/AC-Michigan-18-Track/releases). In Content Manager, select **Install from a file** and install the ZIP. Choose the update for the existing track if prompted.
2. Select **Michigan 18 | v0.1** for a v0.1 build and start a **Practice** session. The [2026-11-21 release](https://github.com/UBCO-Motorsports/AC-Michigan-18-Track/releases/tag/2026-11-21) is the older build labelled **Michigan 18 (Complete)**.
3. Look for the painted **START** label and solid stripe at the start, and the checkered stripe at the finish.

If you already installed the older [team Drive ZIP](https://drive.google.com/file/d/1yjAOhHDrLDwejy9hCoxCytk4Os2ywlto/view), you can add the markings without reinstalling the track. Download [michigan18_gate_markings.kn5](michigan18_gate_markings.kn5) and [models.ini](models.ini). Back up your existing `models.ini`, then copy both files into `Assetto Corsa\content\tracks\michigan18_complete`. If you customized your `models.ini`, keep it and add the markings model block.

## Track files

| File | Purpose |
| --- | --- |
| `fast_lane.ai` | Timing line by Rayan. The Drive ZIP already includes the same file, which is installed under `ai/`. |
| `models.ini` | Loads the base track, static cone colliders, and markings overlay. |
| `michigan18_gate_markings.kn5` | Start and finish markings and signs aligned to the existing timing gates. |
| `course_profile.json` | Source for the packaged course settings and versioned display name. |
| `course_definition.json` | Historical course definition used by the existing recorder. |

## Build a release

Download the installable **Michigan 18 (Complete).zip** attached to the [2026-11-21 release](https://github.com/UBCO-Motorsports/AC-Michigan-18-Track/releases/tag/2026-11-21) for base models and textures. From the repository root, run the following with Python 3.11 or later.

```powershell
python build_track.py "C:\path\to\Michigan 18 (Complete).zip"
```

The v0.1 build writes `dist/Michigan 18 v0.1.zip`. It installs under `michigan18_complete`, copies the course profile to `telemetry/course_profile.json`, and generates `Michigan 18 | v0.1` in the track's `ui/ui_track.json`. The builder checks SHA-256 against the AI line and the KN5 model that contains the timing gates.

- Give each release a new `track_release_version` in `course_profile.json`. Rebuild to update the display name and ZIP name.
- Bump `course_version` if the route, gates, or reported timed distance changes. Update the coordinates, distance source, and hashes as appropriate. A visual-only update can keep its course version after confirming the timed route is the same.
- Keep the installed folder and `track_id` as `michigan18_complete`. The default layout uses an empty `layout_id`, as reported by Assetto Corsa.

Schema version 1 stores length in metres. Each gate holds two `[X, Z]` world-space endpoints in metres, in left/right marker order. The `start_gate_xz` crossing precedes `finish_gate_xz` in driving order. `ai_path` and `timing_file_sha256` keys are relative to the installed track folder and use `/` separators. `track_release_version` and `course_version` are strings. Recorder support for consuming this file is tracked in [AC-Telemetry-Recorder #2](https://github.com/UBCO-Motorsports/AC-Telemetry-Recorder/issues/2).

See the [marked route](michigan18-course-map.svg) and [course measurement and validation](course-validation.md) for the offline distance result and the Practice checks.

Use the separate [AC Telemetry Recorder](https://github.com/UBCO-Motorsports/AC-Telemetry-Recorder) for corrected course-distance recordings. See the [team setup guide](https://docs.google.com/document/d/1uBjKs36olCbnxFhvyjbFYB98A_RKe98Nf78mkBiXUac/edit) for Assetto Corsa and Telemetry Tool prerequisites.

Based on [FSAE Michigan AutoX '18 Beta](https://www.overtake.gg/downloads/fsae-michigan-autox-18-beta.21013/) by tomhbehrendt and UBCO Motorsports' Static Cones (No Walls) build.
