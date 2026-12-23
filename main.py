"""Empty mug, 3 PM: one text, under 160 characters."""

import os

TEXT = (
    "3pm. Empty since the 10am standup, I'm now just a warm coaster "
    "with a handle. Refill me, or I tell the desk plant what you "
    "said about your boss."
)

assert 1 <= len(TEXT) <= 160


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
