# Michigan 18 v0.1 validation

## Route measurement

The [course map](michigan18-course-map.svg) shows the timed direction along `fast_lane.ai`. The start and finish lines come from the `AC_AB_START_L/R` and `AC_AB_FINISH_L/R` markers in `michigan18_complete.kn5`. The dotted connector and pit travel fall outside the measured route.

Read the 765 XYZ samples from the version 7 AI file as little-endian floats in metres. The point records start at byte 16 and are 20 bytes apart. Intersect each pair of successive samples with both gate segments in horizontal X/Z. Each gate intersects the AI line once, on zero-based segments 22 and 761. Interpolate all three coordinates at each crossing and sum the Euclidean distances on the clipped polyline.

| Distance | Result |
| --- | ---: |
| `fast_lane.ai` between the gates, 3D | 1,124.772 m |
| Same line in horizontal X/Z | 1,124.757 m |
| Earlier provisional centreline and v0.1 nominal distance | 1,137.918 m |
| 3D `fast_lane.ai` distance minus the nominal distance | −13.146 m (−1.16%) |

Both lines cross the same physical timing gates. The different trajectories between the gates account for the length difference. The result uses static game assets and no telemetry samples. Three decimal places identify the computed polyline value. The largest segment inside the gates is 4.058 m, so the calculation approximates the curved line and has no surveyed accuracy claim.

The project lead approved 1,137.918 m for v0.1 to preserve the existing recorder's distance scale. A later release will use 1,124.772 m once the recorder can read the installed profile and the updated scale passes a Practice session. That change requires a new `course_version` so analysis can distinguish recordings made on the two scales.

## Offline build results

| Check | Result |
| --- | --- |
| Rebuild the baseline release with `0.1`, then with `0.2` | Both ZIPs build and pass ZIP integrity checks |
| Inspect each ZIP's `ui/ui_track.json` `name` | `Michigan 18 \| v0.1` and `Michigan 18 \| v0.2` |
| Compare installed track paths and profiles | Same `michigan18_complete` folder, track ID, empty layout ID and course version. The release version is the only profile change. |
| Verify the packaged profile paths and hashes | Both ZIPs contain `telemetry/course_profile.json`. The `ai/fast_lane.ai` and `michigan18_complete.kn5` bytes match its SHA-256 digests. |
| Change a timing hash in the input profile | Build fails with the affected asset path and writes no ZIP. |

## Practice verification pending

Use the v0.2 test ZIP to verify that Content Manager lists **Michigan 18 | v0.2** and that the in-game track label uses the same name. Use the v0.1 ZIP and the released recorder to test the approved scale. Record the AC, Content Manager, track and recorder versions with the evidence.

1. Record video at 60 fps or better and save two complete Practice runs with their raw CSV files. Confirm one forward start and one forward finish at the marked lines per run. Compare the displayed elapsed time with the video gate crossing time within **0.10 s**.
2. Inspect the elapsed-time and course-distance columns, including the first and last samples. At the gates, check the distance against 0 m and the published course length within **1.0 m**. Treat gaps greater than **0.15 s** as a failed continuity check and record the timestamps. The geometric comparison above is a separate measurement of the AI line.
3. Stop at a marked checkpoint, reverse, then return to the checkpoint going forward. Compare samples within **0.50 m** in world X/Z and require reported distances within **1.0 m**.
4. Abort a run, reset the session during another run, and separately cross a timing line backwards. Each attempt should produce zero completed runs. Save the session evidence with the run count and recorder output after each attempt.

These are the first-release test thresholds. Record the raw values and outcome for each check when the Practice session is run.
