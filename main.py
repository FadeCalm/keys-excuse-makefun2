"""Write the keys' one-sentence excuse to the output file.

The make.fun gate requires /output/entry.txt to be UTF-8 text of
1 to 200 characters. This program writes exactly one sentence
(178 characters) plus a trailing newline, honouring
$MAKEFUN_OUTPUT_DIR when set and defaulting to /output.
"""

import os

EXCUSE = (
    "Sorry, I only came back inside to make sure you hadn't left the "
    "stove on, but then I saw the warm laundry, remembered your damp "
    "gym-shorts pocket, and made an executive decision."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
