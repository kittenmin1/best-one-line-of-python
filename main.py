"""Best One Line of Python — make.fun entry.

The entry line: a one-line word-frequency bar chart. Pipe any text into
stdin and it prints the 10 most common words as a bar chart with counts.
Words are lowercased and punctuation is stripped, so "Error," and "error"
count as one word; bars are capped at 20 blocks so a skewed log cannot
blow up the output, while the real count stays printed beside the bar.
"""

import os

ENTRY = r"""import sys,re;from collections import Counter;print('\n'.join(f"{w}: {'█'*min(c,20)} {c}" for w,c in Counter(re.findall(r"\w+",sys.stdin.read().lower())).most_common(10)))"""

MAX_CHARS = 500


def pick_output():
    # Never write dotfiles into the output folder; pick the writable one.
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    os.makedirs("./output", exist_ok=True)
    return "./output/entry.txt"


def main():
    entry = ENTRY
    if not entry or not entry.strip():
        raise SystemExit("entry is empty")
    entry.encode("utf-8")
    if len(entry) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(entry)} characters, over the {MAX_CHARS}-character limit"
        )
    # The entry must be runnable Python, not just text.
    compile(entry, "<entry>", "exec")
    path = pick_output()
    # newline="" keeps the write byte-exact: no newline is translated or
    # added, so entry.txt holds exactly the entry's characters and nothing
    # extra (the gate counts every character, including a trailing newline).
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != entry:
        raise SystemExit("verification failed: entry.txt does not match ENTRY")
    print(f"wrote {path} ({len(entry)} characters, no trailing newline)")


if __name__ == "__main__":
    main()
