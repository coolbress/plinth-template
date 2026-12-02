"""Several runs of one rendered project's suite at once share no temporary
folder (#395, found by #309): two runs of a user used `/tmp/pytest-of-<user>`,
and one's cleanup failed the other with a `ResourceWarning`."""

from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path

import pytest

from template_render.shared import RenderCopy

RUNS = 8
REPEAT = 10

#: A suite whose tests use a temporary folder, as most do.
USES_TMP = (
    "def test_tmp(tmp_path, tmp_path_factory):\n"
    "    (tmp_path / 'a').write_text('x')\n"
    "    with open('basetemps.txt', 'a') as f:\n"
    "        f.write(str(tmp_path_factory.getbasetemp()) + '\\n')\n"
)


@pytest.mark.skipif(shutil.which("uv") is None, reason="uv is not installed")
def test_runs_at_once_do_not_fail_on_the_temporary_folder(render_copy: RenderCopy) -> None:
    copies = [render_copy(archetype="library", owner="someone") for _ in range(RUNS)]
    for out in copies:
        (out / "tests" / "test_uses_tmp.py").write_text(USES_TMP)
        subprocess.run(["uv", "sync", "--locked", "--quiet"], cwd=out, check=True)  # noqa: S607
    before = set(Path(tempfile.gettempdir()).glob("pytest-run-*"))
    one = "uv run --no-sync pytest -q -p no:cacheprovider"
    loop = f"for i in $(seq {REPEAT}); do {one} || exit 1; done"
    running = [
        subprocess.Popen(  # noqa: S603
            ["sh", "-c", loop],  # noqa: S607
            cwd=out,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )
        for out in copies
    ]
    results = [(p.communicate()[0], p.returncode) for p in running]
    failed = [text for text, code in results if code != 0]
    assert not failed, "\n".join(failed)
    seen = [line for out in copies for line in (out / "basetemps.txt").read_text().splitlines()]
    assert len(seen) == RUNS * REPEAT
    assert len(set(seen)) == len(seen), "two runs shared a temporary root"
    assert not [t for t in seen if "pytest-of-" in t], "a run used pytest's shared folder"
    after = set(Path(tempfile.gettempdir()).glob("pytest-run-*"))
    assert after <= before, f"runs left folders behind: {sorted(after - before)}"


@pytest.mark.skipif(shutil.which("uv") is None, reason="uv is not installed")
def test_an_xdist_worker_loads_the_plugin_and_uses_its_runs_folder(
    render_copy: RenderCopy,
) -> None:
    """`-p per_run_temp` in `addopts` reaches the workers, which take their
    folder from the run that started them and leave nothing behind (#395)."""
    out = render_copy(archetype="library", owner="someone")
    subprocess.run(["uv", "sync", "--locked", "--quiet"], cwd=out, check=True)  # noqa: S607
    subprocess.run(  # noqa: S603
        ["uv", "pip", "install", "--quiet", "--python", ".venv", "pytest-xdist"],  # noqa: S607
        cwd=out,
        check=True,
    )
    for i in range(4):
        (out / "tests" / f"test_uses_tmp_{i}.py").write_text(USES_TMP)
    before = set(Path(tempfile.gettempdir()).glob("pytest-run-*"))
    done = subprocess.run(  # noqa: S603
        ["uv", "run", "--no-sync", "pytest", "-q", "-p", "no:cacheprovider", "-n", "2"],  # noqa: S607
        cwd=out,
        capture_output=True,
        text=True,
        check=False,
    )
    assert done.returncode == 0, done.stdout + done.stderr
    seen = (out / "basetemps.txt").read_text().splitlines()
    assert len(seen) == 4
    assert all("pytest-run-" in t and "popen-gw" in t for t in seen), seen
    assert not [t for t in seen if "pytest-of-" in t], seen
    assert set(Path(tempfile.gettempdir()).glob("pytest-run-*")) <= before
