# Michigan 18 (Complete)

Assetto Corsa Formula SAE autocross track maintained by UBCO Motorsports Vehicle Dynamics. This revision combines static cones, Rayan's timing line, and visible start and finish markings.

## Install in Content Manager

1. Download the installable **Michigan 18 (Complete).zip** from the [GitHub release](https://github.com/UBCO-Motorsports/AC-Michigan-18-Track/releases/tag/2026-11-21). In Content Manager, select **Install from a file** and install the ZIP.
2. Select **Michigan 18 (Complete)** and start a **Practice** session. Look for the painted **START** label and solid stripe at the start, and the checkered stripe at the finish.

If you already installed the older [team Drive ZIP](https://drive.google.com/file/d/1yjAOhHDrLDwejy9hCoxCytk4Os2ywlto/view), you can add the markings without reinstalling the track. Download [michigan18_gate_markings.kn5](michigan18_gate_markings.kn5) and [models.ini](models.ini). Back up your existing `models.ini`, then copy both files into `Assetto Corsa\content\tracks\michigan18_complete`. If you customized your `models.ini`, keep it and add the markings model block.

## Track files

| File | Purpose |
| --- | --- |
| `fast_lane.ai` | Timing line by Rayan. The Drive ZIP already includes the same file, which is installed under `ai/`. |
| `models.ini` | Loads the base track, static cone colliders, and markings overlay. |
| `michigan18_gate_markings.kn5` | Start and finish markings and signs aligned to the existing timing gates. |
| `course_definition.json` | Course reference and file fingerprints for the nominal start-to-finish distance of 1,137.918 m. |

Use the separate [AC Telemetry Recorder](https://github.com/UBCO-Motorsports/AC-Telemetry-Recorder) for corrected course-distance recordings. See the [team setup guide](https://docs.google.com/document/d/1uBjKs36olCbnxFhvyjbFYB98A_RKe98Nf78mkBiXUac/edit) for Assetto Corsa and Telemetry Tool prerequisites.

Based on [FSAE Michigan AutoX '18 Beta](https://www.overtake.gg/downloads/fsae-michigan-autox-18-beta.21013/) by tomhbehrendt and UBCO Motorsports' Static Cones (No Walls) build.
