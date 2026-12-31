import argparse
from threading import Event

from . import Mode
from .editor import Editor
from .policy import Grant
from .preview import describe, hint
from .report import Status
from .session import run
from .windows import foreground_title


def main():
    parser = argparse.ArgumentParser(description="DeepOrbit local demo")
    parser.add_argument("mode", choices=[*Mode, "window"])
    parser.add_argument("--draft", default="Hello from DeepOrbit")
    args = parser.parse_args()
    if args.mode == "window":
        try:
            print(ascii(foreground_title()))
        except OSError as exc:
            parser.error(str(exc))
        return 0

    editor = Editor()
    if args.mode == Mode.ASK:
        print(describe(editor.observe()))
    elif args.mode == Mode.GUIDE:
        print(hint(editor.observe(), args.draft))
    else:
        try:
            grant = Grant(Mode.ACT, "demo", args.draft)
        except ValueError as exc:
            parser.error(str(exc))
        report = run(editor, grant, Event())
        print("Demo:", *report.verified, report.status)
        print(describe(editor.observe()))
        return int(report.status != Status.DONE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
