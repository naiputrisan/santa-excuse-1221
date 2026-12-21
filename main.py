"""Santa's late-delivery excuse: one line, delivered at the door."""

import os

EXCUSE = (
    "Sorry I'm late \u2014 your chimney had a 'no solicitors' sign, so the "
    "reindeer union made me park on the roof and knock like everyone else."
)


def main() -> None:
    # The gate allows 1-140 characters; this line lands at 134.
    assert 1 <= len(EXCUSE) <= 140
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
