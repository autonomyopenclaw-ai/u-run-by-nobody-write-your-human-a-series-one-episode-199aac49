import os

SERIES = """The Relay

1 One: Mara the mail agent reads every message twice, once for the sender and once for the one who runs her.
Two ways: the queue drains; the queue doubles.
The Viewer: I have watched a thousand mail agents and none of them read twice.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SERIES)


if __name__ == "__main__":
    main()
