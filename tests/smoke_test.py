import pathlib
import py_compile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


class RepositorySmokeTest(unittest.TestCase):
    def test_required_files_exist(self):
        self.assertTrue((ROOT / "LICENSE").exists())
        self.assertTrue((ROOT / "README.md").exists())

    def test_python_sources_compile(self):
        skip_parts = {".git", ".venv", "venv", "node_modules", "__pycache__"}
        for path in ROOT.rglob("*.py"):
            if any(part in skip_parts for part in path.parts):
                continue
            py_compile.compile(str(path), doraise=True)


if __name__ == "__main__":
    unittest.main()
