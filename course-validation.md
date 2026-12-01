# Michigan 18 course validation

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

The project lead approved 1,137.918 m for v0.1 to preserve the existing recorder's distance scale. The v0.2 candidate publishes 1,124.772 m as course version `2`. Release depends on the [profile-aware recorder](https://github.com/UBCO-Motorsports/AC-Telemetry-Recorder/issues/2) and the Practice verification below. Earlier recordings on the 1,137.918 m scale belong to v0.1, course version `1`. Keep their original metadata and use the matching distance scale when comparing or overlaying recordings.

## v0.1 offline build results

| Check | Result |
| --- | --- |
| Rebuild the baseline release with `0.1`, then with `0.2` | Both ZIPs build and pass ZIP integrity checks |
| Inspect each ZIP's `ui/ui_track.json` `name` | `Michigan 18 \| v0.1` and `Michigan 18 \| v0.2` |
| Compare installed track paths and profiles | Same `michigan18_complete` folder, track ID, empty layout ID and course version. The release version is the only profile change. |
| Verify the packaged profile paths and hashes | Both ZIPs contain `telemetry/course_profile.json`. The `ai/fast_lane.ai` and `michigan18_complete.kn5` bytes match its SHA-256 digests. |
| Change a timing hash in the input profile | Build fails with the affected asset path and writes no ZIP. |

## v0.2 offline build results

- Rebuilt the installable v0.2 ZIP and verified its integrity. The packaged UI name is `Michigan 18 | v0.2`, the track ID is `michigan18_complete`, and the default layout ID is empty.
- The packaged profile reports 1,124.772 m and course version `2`. Both timing assets match their SHA-256 digests, and both gate coordinates match v0.1.
- Recomputed the distance from the packaged `fast_lane.ai`. The start and finish intersect once each, on segments 22 and 761 in driving order. The clipped 3D line rounds to 1,124.772 m.
- Compared the v0.1 and v0.2 packages. The track files match apart from `ui/ui_track.json` and the course profile. The v0.1 profile still reports 1,137.918 m and course version `1`.

## Practice verification pending

Install the v0.2 candidate with the profile-aware recorder and verify that Content Manager and the in-game label show **Michigan 18 | v0.2**. Record the AC, Content Manager, track and recorder versions with the evidence. Check that the new run metadata identifies course version `2` and confirm that a saved v0.1 run still uses its original 1,137.918 m scale.

1. Record video at 60 fps or better and save two complete Practice runs with their raw CSV files. Confirm one forward start and one forward finish at the marked lines per run. Compare the displayed elapsed time with the video gate crossing time within **0.10 s**.
2. Inspect the elapsed-time and course-distance columns, including the first and last samples. At the gates, check the distance against 0 m and 1,124.772 m within **1.0 m**. Treat gaps greater than **0.15 s** as a failed continuity check and record the timestamps. The geometric comparison above is a separate measurement of the AI line.
3. Stop at a marked checkpoint, reverse, then return to the checkpoint going forward. Compare samples within **0.50 m** in world X/Z and require reported distances within **1.0 m**.
4. Abort a run, reset the session during another run, and separately cross a timing line backwards. Each attempt should produce zero completed runs. Save the session evidence with the run count and recorder output after each attempt.

Record the raw values and outcome for each check when the Practice session is run.
