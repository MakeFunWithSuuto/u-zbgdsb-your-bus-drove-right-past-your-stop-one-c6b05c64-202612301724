import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

EXCUSE = (
    "Sorry I blew past your stop while you waved, but my driver had his ex's voice "
    "note on speaker and my air brakes would've drowned out who got the dog."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
