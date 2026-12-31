"""The files of a publication repository."""

import os
import subprocess
from pathlib import Path, PurePosixPath


class Repository:
    """The files tracked by git (repository_layout#req-14). Outside git, every file."""

    def __init__(self, root: Path):
        self.root = root.resolve()
        tracked = self._tracked()
        self.uses_git = tracked is not None
        names = tracked if tracked is not None else self._walk()
        self.files = frozenset(name for name in names if self._inside(name))
        self.folders = frozenset(
            str(parent)
            for name in self.files
            for parent in PurePosixPath(name).parents
            if str(parent) != "."
        )

    def _git(self, *arguments: str) -> bytes | None:
        try:
            result = subprocess.run(
                ["git", "-C", str(self.root), *arguments], capture_output=True, check=False
            )
        except FileNotFoundError:
            return None
        return result.stdout if result.returncode == 0 else None

    def _tracked(self) -> list[str] | None:
        top = self._git("rev-parse", "--show-toplevel")
        # A folder inside another repository is not a publication repository of its own.
        if top is None or Path(os.fsdecode(top.rstrip(b"\n"))).resolve() != self.root:
            return None
        listed = self._git("ls-files", "-z")
        return None if listed is None else [os.fsdecode(n) for n in listed.split(b"\0") if n]

    def _walk(self) -> list[str]:
        return [
            path.relative_to(self.root).as_posix()
            for path in self.root.rglob("*")
            if path.is_file() and ".git" not in path.relative_to(self.root).parts
        ]

    def _inside(self, name: str) -> bool:
        """Whether the file exists, and is not a symbolic link out of the repository."""
        path = self.root / name
        return path.is_file() and path.resolve().is_relative_to(self.root)

    def read(self, name: str) -> str:
        """Read a file as UTF-8, with every line ending as a newline."""
        text = (self.root / name).read_bytes().decode("utf-8-sig")
        return text.replace("\r\n", "\n").replace("\r", "\n")

    def untracked(self, name: str) -> bool:
        return self.uses_git and name not in self.files and (self.root / name).is_file()

    def missing(self, name: str) -> str:
        """Why a file is not in the repository, for a message."""
        if self.untracked(name):
            return f"`{name}` exists but is not tracked by git; add it with `git add`"
        return f"`{name}` does not exist"

    def under(self, folder: str) -> list[str]:
        return sorted(name for name in self.files if name.startswith(folder + "/"))
