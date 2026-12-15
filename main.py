# Draft notes for alarm-clock-text-off
# The brief wants one text an alarm clock sends at 5 A.M.
# It must end with a period and fit in 140 characters.
# The judge has heard every snooze-button joke twice.
# So I banned snooze, tired, coffee, and Monday lines.
# A plain complaint about being tired also loses.
# The voice should be cheerful and faintly smug.
# It is an appliance that knows what it is doing.
# Fresh beats familiar, and clean punch beats setup.
# I tried a bed filing for separation first.
# That read like a lawyer joke wearing pyjamas.
# Then the pillow became a co-conspirator instead.
# Two household objects ganging up felt funnier.
# "We talked" implies a meeting happened overnight.
# "See other people" lands as a breakup line.
# The owner is being dumped by their own bedding.
# Rise and shine gives the smug cheerful opening.
# No explanation follows, so the punch stays clean.
# One line, one period at the end, nothing else.
# That is the whole joke; the code just guards it.

import os
import sys

LINE = (
    "Rise and shine. Your pillow and I talked, "
    "and we think you should see other people."
)
MAX_CHARS = 140


def check_gate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip():
        raise ValueError("entry must not pad its edges")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    text.encode("utf-8")
    return text


def output_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main():
    text = check_gate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print(text)
    print(f"gate ok: {len(text)} chars -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
