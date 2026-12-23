import subprocess
import tempfile
from pathlib import Path

class Eff:
    def __init__(self, executable="eff"):
        self.executable = executable

    def run_file(self, path, options=None):

        return subprocess.run(
            [self.executable, str(path)],
            input=to_eff_list(options),
            capture_output=True,
            text=True
        )

    def run_code(self, code, options=None):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "main.eff"

            path.write_text(code, encoding="utf-8")

            return self.run_file(path, options)

def to_eff_list(values):
    if isinstance(values, list):
        return "[" + "; ".join(
            to_eff_list(value) for value in values
        ) + "]"

    if type(values) is int:
        return str(values)

    raise TypeError("Unsupported type")