import base64
from pathlib import Path
import sys

if len(sys.argv) != 3:
    raise SystemExit(f"Usage: python {sys.argv[0]} INPUT OUTPUT")

input_file = Path(sys.argv[1])
output_file = Path(sys.argv[2])

encoded = input_file.read_text(encoding="utf-8")
data = base64.b64decode(encoded)

with output_file.open("xb") as dest:
    dest.write(data)

print("恢复完成：", output_file)