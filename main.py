import os

ENTRY = (
    "Dear future me,\n"
    "\n"
    "Remember the night you sold everything at 2 a.m. because the chart "
    "was red and your hands were shaking? You locked in the loss, then "
    "watched it climb back for a week. The lesson was never about the coin. "
    "It was that fear at 2 a.m. is a terrible advisor, and your own note "
    "\u2014 \u201chold unless the thesis breaks\u201d \u2014 was right all along. "
    "Next time, read the note first. Sleep on it. Then decide.\n"
    "\n"
    "\u2014 You"
)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
path = os.path.join(output_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
