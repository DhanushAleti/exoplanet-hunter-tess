import os
from time import sleep
from hunt import hunt  # reuse your existing hunt() function


TARGETS_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "targets.txt")


def load_targets():
    if not os.path.isfile(TARGETS_PATH):
        raise FileNotFoundError(f"No targets file found at {TARGETS_PATH}")
    with open(TARGETS_PATH, "r") as f:
        lines = [line.strip() for line in f.readlines()]
    # Ignore empty lines and comments
    return [line for line in lines if line and not line.startswith("#")]


def main():
    targets = load_targets()
    print(f"Loaded {len(targets)} targets from {TARGETS_PATH}")

    for i, star in enumerate(targets, start=1):
        print(f"\n[{i}/{len(targets)}] Hunting: {star}")
        try:
            hunt(star)
        except Exception as e:
            print(f"Error while processing {star}: {e}")
        sleep(2)  # small pause between requests


if __name__ == "__main__":
    main()