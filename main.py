import os

LINE = "The apocalypse is booked for Tuesday, March 9, 2027, at 9:41 AM, when the office printer's firmware update finally reaches 100%."
print(LINE)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if out_dir:
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE)
