"""Copy the modules and the tests of the Specification Framework into the compiler.

    python tools/update_framework.py <checkout of specification-framework> [<commit or tag>]

Run the tests afterwards. They fail when a requirement names a check that does not exist, and when
no requirement names a check.
"""

import io
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

TARGET = Path(__file__).parents[1] / "src/govstack_compiler/framework"
TESTS = Path(__file__).parents[1] / "tests/framework"


def main() -> None:
    checkout, version = sys.argv[1], (sys.argv[2:] or ["HEAD"])[0]
    git = ["git", "-C", checkout]
    commit = subprocess.check_output([*git, "rev-parse", f"{version}^{{commit}}"], text=True)
    archive = subprocess.check_output([*git, "archive", version, "modules", "resources/tests"])
    shutil.rmtree(TARGET, ignore_errors=True)
    shutil.rmtree(TESTS, ignore_errors=True)
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        tar.extractall(TARGET.parent / "framework.new", filter="data")
    (TARGET.parent / "framework.new/modules").rename(TARGET)
    (TARGET.parent / "framework.new/resources/tests").rename(TESTS)
    shutil.rmtree(TARGET.parent / "framework.new")
    (TARGET / "COMMIT").write_text(commit)


if __name__ == "__main__":
    main()
