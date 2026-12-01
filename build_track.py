"""Build a versioned Michigan 18 ZIP from the existing installable release."""

import argparse
import configparser
import hashlib
import json
import math
import re
import shutil
import tempfile
from pathlib import Path
from zipfile import BadZipFile, ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parent
TRACK = "michigan18_complete"
UI = "ui/ui_track.json"
PROFILE = "telemetry/course_profile.json"
AI = "ai/fast_lane.ai"
MODEL = f"{TRACK}.kn5"
OVERLAYS = {
    AI: ROOT / "fast_lane.ai",
    "models.ini": ROOT / "models.ini",
    "michigan18_gate_markings.kn5": ROOT / "michigan18_gate_markings.kn5",
}


def read_track_members(archive):
    suffix = f"{TRACK}/{UI}"
    metadata = [entry.filename for entry in archive.infolist() if not entry.is_dir()
                and (entry.filename == suffix or entry.filename.endswith(f"/{suffix}"))]
    if len(metadata) != 1:
        raise ValueError(f"Expected one {suffix} in the base ZIP")
    prefix = metadata[0][:-len(UI)]
    members = {}
    windows_paths = set()
    for entry in archive.infolist():
        if entry.is_dir() or not entry.filename.startswith(prefix):
            continue
        path = entry.filename[len(prefix):]
        if (any(part in {"", ".", ".."} for part in path.split("/"))
                or re.search(r'[\\:*?"<>|]', path) or path.casefold() in windows_paths):
            raise ValueError(f"Invalid or duplicate track path in base ZIP: {path}")
        windows_paths.add(path.casefold())
        members[path] = entry
    return members


def verify_timing_files(base, members, profile):
    hashes = profile["timing_file_sha256"]
    if set(hashes) != {AI, MODEL}:
        raise ValueError(f"The profile must include SHA-256 hashes for {AI} and {MODEL}")
    with OVERLAYS[AI].open("rb") as ai, base.open(members[MODEL]) as model:
        for path, stream in ((AI, ai), (MODEL, model)):
            if hashlib.file_digest(stream, "sha256").hexdigest() != hashes[path]:
                raise ValueError(f"SHA-256 mismatch for {path}. Review the timing assets and profile.")

    models = configparser.ConfigParser(interpolation=None)
    models.read_string(OVERLAYS["models.ini"].read_text(encoding="utf-8-sig"))
    referenced = {models[section]["FILE"] for section in models.sections()
                  if section.startswith("MODEL_")}
    if MODEL not in referenced or referenced - (members.keys() | OVERLAYS.keys()):
        raise ValueError("models.ini must load the pinned timing model and existing track models")


def validate_profile(profile):
    if (profile["schema_version"] != 1 or profile["track_id"] != TRACK
            or profile["layout_id"] != "" or profile["ai_path"] != AI):
        raise ValueError("Expected the Michigan 18 profile for Assetto Corsa's default layout")

    release = profile["track_release_version"]
    if not isinstance(release, str) or not re.fullmatch(r"[0-9]+\.[0-9]+(?:\.[0-9]+)?", release):
        raise ValueError("Use a numeric track release version such as 0.1")
    for key in ("course_version", "distance_basis", "gate_source"):
        if not isinstance(profile[key], str) or not profile[key].strip():
            raise ValueError(f"Provide a value for {key}")

    length = profile["reported_length_m"]
    if not math.isfinite(length) or length <= 0:
        raise ValueError("The reported course length must be positive and finite")

    for key in ("start_gate_xz", "finish_gate_xz"):
        left, right = profile[key]
        if (len(left) != 2 or len(right) != 2 or left == right
                or not all(math.isfinite(value) for value in [*left, *right])):
            raise ValueError(f"{key} must contain two distinct, finite X/Z endpoints")


def install_instructions(title):
    return f"""# {title}

1. In Content Manager, choose **Install from a file** and select this ZIP.
2. Select **{title}** and start a **Practice** session.
3. Use the solid START stripe and the checkered FINISH stripe to identify the timed route.

Update the existing track if Content Manager prompts you. The installed folder is
`michigan18_complete`. For corrected distance and CSV recording, use the separate
[AC Telemetry Recorder](https://github.com/UBCO-Motorsports/AC-Telemetry-Recorder).
"""


def build(base_zip, output_dir):
    profile = json.loads((ROOT / "course_profile.json").read_text(encoding="utf-8"))
    validate_profile(profile)
    release = profile["track_release_version"]

    title = f"Michigan 18 | v{release}"
    wrapper = f"Michigan 18 v{release}"
    output = output_dir / f"{wrapper}.zip"
    if base_zip.resolve() == output.resolve():
        raise ValueError("Choose an output folder different from the source ZIP's folder")

    with ZipFile(base_zip) as base:
        members = read_track_members(base)
        verify_timing_files(base, members, profile)
        metadata = json.loads(base.read(members[UI]).decode("utf-8-sig"))
        metadata["name"] = title
        output_dir.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=output_dir) as temporary:
            staged = Path(temporary) / output.name
            with ZipFile(staged, "w", compression=ZIP_DEFLATED, compresslevel=1) as archive:
                track_path = f"{wrapper}/{TRACK}"
                for path, entry in members.items():
                    if path in OVERLAYS or path in {UI, PROFILE}:
                        continue
                    with base.open(entry) as source, archive.open(f"{track_path}/{path}", "w") as target:
                        shutil.copyfileobj(source, target)
                for path, source in OVERLAYS.items():
                    archive.write(source, f"{track_path}/{path}")
                archive.writestr(f"{track_path}/{UI}", json.dumps(metadata, indent=2) + "\n")
                archive.writestr(f"{track_path}/{PROFILE}", json.dumps(profile, indent=2) + "\n")
                archive.writestr(f"{wrapper}/README.md", install_instructions(title))
            staged.replace(output)

    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base_zip", type=Path, help="Existing installable Michigan 18 ZIP")
    parser.add_argument("--output-dir", type=Path, default=Path("dist"), help="Defaults to dist/")
    args = parser.parse_args()
    try:
        print(build(args.base_zip, args.output_dir))
    except (OSError, KeyError, TypeError, ValueError, BadZipFile, configparser.Error) as error:
        parser.exit(1, f"Build failed: {error}\n")
