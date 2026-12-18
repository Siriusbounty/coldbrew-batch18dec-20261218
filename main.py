"""Cold brew entry: a 1:8 steep, served 1:1 over ice, grounds never squeezed."""

import os

ENTRY = "80g coarse coffee + 640g cold water (1:8), stir once, steep 14h room temp, filter, chill. Serve 1:1 over ice. Secret: never squeeze grounds; that squeeze turns it bitter."
CAP = 180


def main():
    assert len(ENTRY) <= CAP, f"entry {len(ENTRY)} chars exceeds cap {CAP}"
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
