from pathlib import Path

def read_file(path: Path):
    with open(path) as f:
        for line in f:
            yield line.strip()