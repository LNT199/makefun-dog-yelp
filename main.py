"""A dog's one-line Yelp review of living with Tom.

Writes exactly one line of text to entry.txt inside the directory
named by the MAKEFUN_OUTPUT_DIR environment variable, defaulting
to /output, and prints the character length of the entry.
"""

import os


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    entry = "★★★★☆ Tom spells W-A-L-K so I won't get excited. I learned to spell in March; now he spells 'sorry' too, after stepping on my tail, and I pretend not to know that one either."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)
    print(len(entry))


if __name__ == "__main__":
    main()
