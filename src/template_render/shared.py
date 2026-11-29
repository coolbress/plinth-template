"""One render per answer set for a whole test session.

Rendering is the slow part of a test that only reads what was rendered, and
two tests that pass the same answers get the same files. `SharedRenders`
renders each answer set once and hands the same directory to every test that
asks for it. That directory is read-only by agreement, and the agreement is
checked: `changed()` names the shared renders whose files are no longer as
they were rendered, and renders them again for the tests that follow. A test
that changes the rendered files, or runs a tool inside them, asks for `copy()`.

A test of creation or update itself still calls `render()`: what it checks is
the rendering, not the result.
"""

from __future__ import annotations

import os
import shutil
from pathlib import Path
from typing import Any, Protocol

from template_render import DEFAULT_ANSWERS, render

#: What `copy()` and `changed()` compare: every path under a render with its
#: kind and permissions, size, time of last change and, for a link, its target.
type _Snapshot = dict[str, tuple[int, int, int, str]]
type _Key = tuple[tuple[str, str], ...]


class SharedRender(Protocol):
    """The `shared_render` fixture: the session's one render of these answers."""

    def __call__(self, **answers: Any) -> Path: ...


class RenderCopy(Protocol):
    """The `render_copy` fixture: a copy of that render, the test's own."""

    def __call__(self, **answers: Any) -> Path: ...


def _key(answers: dict[str, Any]) -> _Key:
    """The answer set as `render()` passes it to copier: over the defaults,
    and without the answers given as `None`."""
    data = {**DEFAULT_ANSWERS, **answers}
    return tuple(sorted((name, repr(value)) for name, value in data.items() if value is not None))


def _snapshot(root: Path) -> _Snapshot:
    seen: _Snapshot = {}
    for folder, folders, files in os.walk(root):
        # "." is the render's own folder: its time moves with its entries too.
        for name in (*folders, *files, *(["."] if Path(folder) == root else [])):
            path = Path(folder, name)
            stat = path.lstat()
            link = os.readlink(path) if path.is_symlink() else ""
            # A folder's size is its file system's business. Its time moves when
            # an entry is added or removed, which catches a file written and
            # then removed again.
            size = 0 if path.is_dir() else stat.st_size
            changed = stat.st_mtime_ns
            seen[path.relative_to(root).as_posix()] = (stat.st_mode, size, changed, link)
    return seen


class SharedRenders:
    """The renders of one test session, one folder per answer set under `root`."""

    def __init__(self, root: Path) -> None:
        self._root = root
        self._made = 0
        self._renders: dict[_Key, tuple[Path, _Snapshot]] = {}
        self._handed_out: set[_Key] = set()

    def _rendered(self, answers: dict[str, Any]) -> tuple[_Key, Path]:
        key = _key(answers)
        if key not in self._renders:
            self._made += 1
            out = render(self._root / str(self._made), **answers)
            self._renders[key] = (out, _snapshot(out))
        return key, self._renders[key][0]

    def get(self, **answers: Any) -> Path:
        """The shared render of `answers`, rendered on the first call. Read it;
        do not write under it or run a tool in it."""
        key, out = self._rendered(answers)
        self._handed_out.add(key)
        return out

    def copy(self, dest: Path, **answers: Any) -> Path:
        """A copy of the shared render of `answers` at `dest`, links kept as
        links. The copy belongs to the caller."""
        _, source = self._rendered(answers)
        return Path(shutil.copytree(source, dest, symlinks=True))

    def begin(self) -> None:
        """A new test starts: nothing has been handed to it yet."""
        self._handed_out.clear()

    def changed(self) -> list[str]:
        """What the test that just ran did to the shared renders it was
        handed, one line per render; empty when it left them as rendered. A
        changed render is thrown away, so the next test gets a new one."""
        found = []
        for key in sorted(self._handed_out):
            out, before = self._renders[key]
            now = _snapshot(out)
            paths = sorted(p for p in before.keys() | now.keys() if before.get(p) != now.get(p))
            if paths:
                del self._renders[key]
                shutil.rmtree(out, ignore_errors=True)
                answers = ", ".join(f"{name}={value}" for name, value in key)
                more = f" and {len(paths) - 5} more" if len(paths) > 5 else ""
                found.append(f"the render of {answers}: {', '.join(paths[:5])}{more}")
        self._handed_out.clear()
        return found
