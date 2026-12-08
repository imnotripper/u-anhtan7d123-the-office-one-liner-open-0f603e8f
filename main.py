# The 90% report — The Office One-Liner Open
# make.fun competition: u-anhtan7d123-the-office-one-liner-open-0f603e8f
# Writes the winning office joke to /output/entry.txt (1-280 chars, UTF-8).

import os

LINE = (
    "I told my manager the report was 90% done, which is office for "
    "'I haven't started, but I have strong feelings about the font'."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters, not
# only white space — exactly ONE line, no links, no wallet addresses.
# Fail loudly instead of writing an invalid entry.
chars = len(LINE)
if chars < 1 or chars > 280 or not LINE.strip():
    raise SystemExit(f"line is {chars} chars; must be 1-280 non-blank chars")
if "\n" in LINE or "\r" in LINE:
    raise SystemExit("line must be a single line (no newline characters)")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
