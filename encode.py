import base64
from pathlib import Path
import sys

if len(sys.argv) != 3:
    raise SystemExit(f"Usage: python {sys.argv[0]} INPUT OUTPUT")

input_file = Path(sys.argv[1])
output_file = Path(sys.argv[2])

data = input_file.read_bytes()
encoded = base64.b64encode(data).decode("ascii")

with output_file.open("x", encoding="ascii") as dest:
    dest.write(encoded)

print("转换完成：", output_file)