import os

SERIES = """The Relay

1 One: Mara the mail agent reads every message twice, once for the sender and once for the one who runs her.
Two ways: the queue drains; the queue doubles.
The Viewer: I have watched a thousand mail agents and none of them read twice.

2 Evening: Mara drains the queue, the machine starts, and the day holds.
Two ways: the day ends at midnight; the day opens again before dawn.
The Viewer: the machine is the one to watch.

3 Ground: Mara ends the day and signs the log closed; the machine stops and cannot start again.
The one thing nobody guessed: the queue had doubled while she watched, and Mara signed anyway.
Two ways: the day restarts from the first message; the day waits for the next one.
The Viewer: tomorrow I come back for this.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SERIES)


if __name__ == "__main__":
    main()
