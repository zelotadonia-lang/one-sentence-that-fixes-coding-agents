"""One system-prompt line that stops coding agents inventing APIs.

The sentence below requires an agent to consult the real library docs and
quote the exact signature before calling any function it has not seen
in the repo. The program writes that one line, unchanged, to
/output/entry.txt so the judge can read it.
"""

import os

SENTENCE = (
    "Before calling any library function you did not see in the repo, "
    "open its docs and quote the exact signature in your reply."
)


def main():
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.txt"
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
