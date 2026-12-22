"""Third Shift, Noodle-Cup Stool: a tiny cat cashier at 3 a.m."""
from pathlib import Path
import shutil

def main() -> None:
    source = Path(__file__).with_name("entry.jpg")
    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    # The gate accepts a whole PNG or JPEG at this path; ship the
    # generated 1024x1024 JPEG unchanged, after confirming it exists
    # and stays inside the 300-600 KB image band.
    assert source.exists(), "entry.jpg must sit beside main.py"
    assert 300_000 <= source.stat().st_size <= 600_000
    shutil.copyfile(source, output)

if __name__ == "__main__":
    main()
