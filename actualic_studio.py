"""Open Actualic Studio by itself, on samples or on the live data of an Actualic-Bot folder."""

import sys
from importlib.util import find_spec
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
PREFERENCE = PROJECT / ".actualic-bot-folder"


def is_bot(folder):
    return (folder / "bot.py").is_file() and (folder / "management").is_dir()


def bot_folder(chosen=None):
    """The chosen folder, the remembered one, or Actualic-Bot beside this one. None means samples only."""
    if chosen:
        folder = Path(chosen).expanduser().resolve()
        if not is_bot(folder):
            raise ValueError("Choose your Actualic-Bot folder, the one with bot.py in it.")
        PREFERENCE.write_text(str(folder), encoding="utf-8")
        return folder
    try:
        saved = [Path(PREFERENCE.read_text(encoding="utf-8").strip())]
    except (OSError, UnicodeError):
        saved = []
    return next((folder for folder in (*saved, PROJECT.parent / "Actualic-Bot") if is_bot(folder)), None)


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    chosen = None
    if "--bot-folder" in argv:
        place = argv.index("--bot-folder")
        if place + 1 == len(argv):
            raise SystemExit("Give the folder after --bot-folder.")
        chosen = argv[place + 1]
        del argv[place:place + 2]
    if any(find_spec(name) is None for name in ("discord", "dotenv", "numpy", "textual")):
        raise SystemExit("Install what Studio needs first: python -m pip install -r requirements.txt")
    try:
        folder = bot_folder(chosen)
    except ValueError as error:
        raise SystemExit(str(error)) from None
    from ecosystem import __main__ as studio

    if folder:
        studio.ROOT = folder
    elif "--sample" not in argv and not {"-h", "--help"} & set(argv):
        argv.append("--sample")
    studio.main(argv)


if __name__ == "__main__":
    main()
