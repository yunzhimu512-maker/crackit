from pathlib import Path

ENTRY = "Vyxal 3 j\n15ƛ35f≛kF½•∨"
PAYLOAD = ENTRY.encode("utf-8") + b"\n"
FILES = ["entry.txt", "output.txt"]
TARGETS = (Path("/output"), Path("output"), Path("."))

for directory in TARGETS:
    try:
        directory.mkdir(parents=True, exist_ok=True)
        for name in FILES:
            (directory / name).write_bytes(PAYLOAD)
    except OSError:
        continue

print(ENTRY)
