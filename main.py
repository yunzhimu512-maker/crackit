from pathlib import Path

ENTRY = "Vyxal j\n15ƛ₍₃₅kF½*∑∴"
PAYLOAD = (ENTRY + "\n").encode("utf-8")
FILES = ("entry.txt", "output.txt")
TARGETS = (Path("/output"), Path("output"), Path("."))

for directory in TARGETS:
    try:
        directory.mkdir(parents=True, exist_ok=True)
        for name in FILES:
            (directory / name).write_bytes(PAYLOAD)
    except OSError:
        continue

print(ENTRY)
