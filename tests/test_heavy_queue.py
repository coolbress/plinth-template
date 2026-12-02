"""The rendered `scripts/heavy.sh` (#284): a machine-wide queue for the full
suite, so the sessions on one machine share its slots instead of running
eleven suites at once.

Each test runs the rendered script with `/bin/bash`, which is bash 3.2 on
macOS, and a `TMPDIR` and `PLINTH_HEAVY_DIR` of its own, so the queue it sees
is the test's alone. A ticket is live while a lock on it is held, through
perl's `flock`; macOS has no `flock` command.
"""

from __future__ import annotations

import json
import os
import re
import time
from pathlib import Path

import pytest

from template_render.shared import SharedRender

#: The script's exit status when its command did not run because the slots
#: stayed busy: EX_TEMPFAIL, distinct from any status pytest returns.
BUSY = 75


@pytest.fixture
def heavy(shared_render: SharedRender) -> Path:
    return shared_render() / "scripts" / "heavy.sh"


def _env(tmp_path: Path, **settings: str) -> dict[str, str]:
    queue = tmp_path / "tmp"
    queue.mkdir(exist_ok=True)
    return {**os.environ, "TMPDIR": str(queue), "PLINTH_HEAVY_DIR": str(queue), **settings}


def _wait_for(path: Path, seconds: float = 10) -> None:
    deadline = time.monotonic() + seconds
    while not path.exists():
        assert time.monotonic() < deadline, f"{path.name} never appeared"
        time.sleep(0.05)


@pytest.mark.parametrize("archetype", ["cli", "library", "backend", "data-ml", "web"])
def test_every_archetype_renders_the_script_executable(
    shared_render: SharedRender, archetype: str
) -> None:
    script = shared_render(archetype=archetype) / "scripts" / "heavy.sh"
    assert script.is_file(), f"{archetype} has no scripts/heavy.sh"
    assert os.access(script, os.X_OK), "scripts/heavy.sh is not executable"


@pytest.mark.parametrize("host", ["github", "gitlab"])
def test_agents_md_runs_the_whole_suite_through_the_queue(
    shared_render: SharedRender, host: str
) -> None:
    """The block's `pytest` waits for a slot, with no prompt; the narrow run of
    the touched tests does not queue. CI never reads `AGENTS.md`."""
    out = shared_render(host=host)
    agents = (out / "AGENTS.md").read_text(encoding="utf-8")
    block = agents.split("```bash\n", 1)[1].split("```", 1)[0]
    assert re.search(r"^scripts/heavy\.sh uv run pytest(?=\s)", block, re.M), block
    assert not re.search(r"^uv run pytest", block, re.M), "the block runs pytest unqueued"
    assert "(`uv run pytest tests/test_<module>.py`, or `-k`)" in agents
    settings = json.loads((out / ".claude" / "settings.json").read_text(encoding="utf-8"))
    assert "Bash(scripts/heavy.sh uv run pytest:*)" in settings["permissions"]["allow"]
    assert not any(a.startswith("Bash(scripts/heavy.sh:") for a in settings["permissions"]["allow"])
    skill = " ".join((out / ".claude/skills/verify/SKILL.md").read_text(encoding="utf-8").split())
    assert "without `scripts/heavy.sh`" in skill, "verify queues a single test file"
