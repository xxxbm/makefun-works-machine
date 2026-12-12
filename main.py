"""It works on my machine: one-line excuse. Writes the line to /output/entry.txt."""
from pathlib import Path
LINE = "It works on my machine because my machine is the only one that has read the undocumented env var, forgiven the cache, and agreed never to click twice."
MAX_CHARS = 200
def write_line(text):
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")
def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars, limit is {MAX_CHARS}")
    write_line(LINE)
    print(LINE)
if __name__ == "__main__":
    main()
