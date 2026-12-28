import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class Base64ToolsTest(unittest.TestCase):
    def test_round_trip_and_refuse_overwrite(self):
        for data in (b"", bytes(range(256))):
            with self.subTest(length=len(data)), tempfile.TemporaryDirectory() as tmp:
                source, encoded, restored = [Path(tmp) / n for n in ("in file", "text", "out")]
                source.write_bytes(data)
                for tool, src, dst in (("encode.py", source, encoded), ("decode.py", encoded, restored)):
                    command = [sys.executable, str(Path(__file__).with_name(tool)), str(src), str(dst)]
                    subprocess.run(command, check=True, capture_output=True)
                    before = dst.read_bytes()
                    retry = subprocess.run(command, capture_output=True)
                    self.assertNotEqual(retry.returncode, 0)
                    self.assertIn(b"FileExistsError", retry.stderr)
                    self.assertEqual(dst.read_bytes(), before)
                self.assertEqual(restored.read_bytes(), data)
