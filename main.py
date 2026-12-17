import os
import pathlib


FORMULA = "Formula: [Name], noticed [company] [trigger] — [measured result] in [timeframe]?"
EXAMPLE = "Example: Maya, noticed BrightDental added 2 clinics — 31% fewer no-shows in 30 days?"


def render_entry():
    lines = [FORMULA, EXAMPLE]
    return "\n".join(lines) + "\n"


def resolve_target():
    configured = os.getenv("MAKEFUN_OUTPUT_DIR", "").strip()
    directory = pathlib.Path(configured) if configured else pathlib.Path("/output")
    return directory.joinpath("entry.txt")


def main():
    target = resolve_target()
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(render_entry())


if __name__ == "__main__":
    main()
