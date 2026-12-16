"""Count physical lines, including empty lines, in one UTF-8 text file."""
from pathlib import Path
import sys

print(len(Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()))
