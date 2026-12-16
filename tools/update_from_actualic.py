"""Copy Studio's files from a commit of the main Actualic repository.

    python tools/update_from_actualic.py ../Actualic-studio [--commit main]

Studio runs some of the bot's real code, so those files come with it. Change them in the main
repository, then run this. Only the files listed here are copied, never notes, keys or data.
"""

import argparse
import io
import subprocess
import tarfile
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
CENTRE = "animator backend demo eye eye_backgrounds eye_classic eye_forms eye_preferences eye_screen eye_text eye_themes eye_widget palette status widgets"
FILES = [f"management/control_centre/{name}.py" for name in ("__init__ __main__ " + CENTRE).split()] + [
    f"{folder}/{name}.py" for folder, names in {
        "core": "__init__ application_emojis command_examples command_ui help_catalogue metrics paths permissions theme",
        "database": "__init__ database_backups json_files storage",
        "management": "__init__ audio_node",
        "moderation": "__init__ authorization",
        "security": "__init__ ops_policy threat_feed",
    }.items() for name in names.split()]
KINDS = {".py", ".js", ".css", ".html", ".md"}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("--commit", default="HEAD")
    args = parser.parse_args()
    packed = subprocess.run(["git", "-c", "core.autocrlf=false", "archive", "--format=tar", args.commit, "ecosystem", *FILES],
                            cwd=args.checkout, capture_output=True, check=True, timeout=120).stdout
    wanted = {}
    with tarfile.open(fileobj=io.BytesIO(packed)) as bundle:
        for member in bundle.getmembers():
            if member.isfile() and Path(member.name).suffix in KINDS:
                wanted[member.name] = bundle.extractfile(member).read()
    for folder in ("ecosystem", "core", "database", "management", "moderation", "security"):
        for path in (PROJECT / folder).rglob("*.*"):
            if path.suffix in KINDS and path.relative_to(PROJECT).as_posix() not in wanted:
                path.unlink()
    for name, data in wanted.items():
        path = PROJECT / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    print(f"Copied {len(wanted)} files.")


if __name__ == "__main__":
    main()
