"""make.fun bounty: One Packet, One Genius Upgrade.

The single best real-world upgrade for instant noodles: whisk a spoonful
of Kewpie mayo with the seasoning packet and hot noodle water into a
glossy, silky emulsion, turning thin broth into a rich, tangy,
tonkotsu-like coating for every strand.
"""

import os

SENTENCE = (
    "Whisk a spoonful of Kewpie mayo with the seasoning packet and hot "
    "noodle water into a glossy, silky emulsion that coats every strand "
    "with rich, tangy, tonkotsu-like depth."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 180, "sentence must be 1-180 characters"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
