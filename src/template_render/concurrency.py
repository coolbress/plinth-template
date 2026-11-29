"""How a rendered project's test suite runs when several run at once (#309).

Run on a Mac, as one job of this machine's queue:

    template/scripts/heavy.sh uv run python -m template_render.concurrency \\
        --archetype data-ml --out result.json

It renders `--copies` copies of one archetype into a temporary folder, syncs
each, adds pytest-xdist, and runs each copy once so no later run is a cold
first one. Then it runs the suite 1, 2, ... `--copies` at once, and on one
copy with pytest-xdist at each `--workers` count. Each job runs the suite
`--repeat` times in a row, so it lasts long enough to sample. Every 5 s it
samples what macOS says about memory: the pressure level
(`kern.memorystatus_vm_pressure_level`: 1 normal, 2 warning, 4 critical),
N/(N+C) from `vm_stat` (N: free, active, inactive and speculative pages; C:
pages the compressor occupies) and swap-ins per second; every second, the
memory of each xdist worker, found by execnet's bootstrap line, so another
session's xdist workers running then would be counted too.

What it measures is this machine at that moment: other sessions' memory is in
every sample. It writes the numbers; reading them is the pull request's. A
job that fails says so (`exit`), and its time is then not a whole job's.
"""

# Every command here is a literal (uv, sh, ps, vm_stat, sysctl) found on PATH,
# as `scripts/heavy.sh` finds them; nothing comes from outside.
# ruff: noqa: S603, S607

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path
from typing import Any

from template_render import render

#: The pages `vm_stat` counts as N, and the one it counts as C.
FREE_PAGES = ("Pages free", "Pages active", "Pages inactive", "Pages speculative")
COMPRESSOR = "Pages occupied by compressor"
#: How an xdist worker shows in `ps`: execnet starts it with this line.
WORKER = "import sys;exec(eval(sys.stdin.readline()))"


def read_vm_stat(text: str) -> tuple[float, int]:
    """N/(N+C) and the swap-ins so far, from `vm_stat`'s output."""

    def pages(name: str) -> int:
        m = re.search(rf"^{re.escape(name)}:\s+(\d+)\.", text, re.MULTILINE)
        if not m:
            raise ValueError(f"vm_stat printed no {name!r}")
        return int(m.group(1))

    n = sum(pages(name) for name in FREE_PAGES)
    c = pages(COMPRESSOR)
    return n / (n + c), pages("Swapins")


def _memory() -> tuple[float, int, int]:
    ratio, swapins = read_vm_stat(
        subprocess.run(["vm_stat"], capture_output=True, text=True).stdout
    )
    level = subprocess.run(
        ["sysctl", "-n", "kern.memorystatus_vm_pressure_level"], capture_output=True, text=True
    ).stdout
    return ratio, int(level), swapins


class Sampler:
    """Samples memory every 5 s, and xdist workers' memory every second,
    under the label of what runs."""

    def __init__(self) -> None:
        self.label = "idle"
        self.samples: list[dict[str, Any]] = []
        self.workers: dict[str, dict[str, int]] = {}
        self._stop = threading.Event()
        self._thread = threading.Thread(target=self._run, daemon=True)

    def __enter__(self) -> Sampler:
        self._thread.start()
        return self

    def __exit__(self, *_: object) -> None:
        self._stop.set()
        self._thread.join()

    def _run(self) -> None:
        _, _, last = _memory()
        began = then = time.monotonic()
        while not self._stop.is_set():
            ratio, level, swapins = _memory()
            now = time.monotonic()
            # Over the time since the last sample, which the `ps` reads
            # stretch past 5 s; the label is what runs at this sample.
            self.samples.append(
                {
                    "t": round(now - began, 1),
                    "label": self.label,
                    "ratio": round(ratio, 3),
                    "level": level,
                    "swapins_per_s": round((swapins - last) / max(now - then, 0.1), 1),
                }
            )
            last, then = swapins, now
            for _ in range(5):
                self._workers()
                if self._stop.wait(1):
                    return

    def _workers(self) -> None:
        ps = subprocess.run(["ps", "-axo", "pid=,rss=,command="], capture_output=True, text=True)
        for line in ps.stdout.splitlines():
            pid, kb, command = line.split(None, 2)
            if WORKER in command:
                seen = self.workers.setdefault(self.label, {})
                seen[pid] = max(seen.get(pid, 0), int(kb))


#: Each copy's own environment: `uv run` sets VIRTUAL_ENV to this
#: repository's, which `uv pip` would install into.
ENV = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}


def _job(repeat: int, extra: str = "") -> list[str]:
    # Its own --basetemp: two pytest runs of one user share
    # /tmp/pytest-of-<user>, and one's cleanup can fail the other with a
    # ResourceWarning, which the project's filterwarnings makes an error.
    one = f"uv run --no-sync pytest -q -p no:cacheprovider --basetemp=.pytest-tmp {extra}"
    return ["sh", "-c", f"for i in $(seq {repeat}); do {one.strip()} >/dev/null || exit 1; done"]


def _at_once(jobs: list[tuple[Path, list[str]]]) -> dict[str, Any]:
    """Starts every job together; each one's wall time, and all of them."""
    began = time.monotonic()
    running = [
        subprocess.Popen(cmd, cwd=cwd, env=ENV, stdout=subprocess.DEVNULL) for cwd, cmd in jobs
    ]
    ended: dict[int, dict[str, Any]] = {}
    while len(ended) < len(running):
        for i, proc in enumerate(running):
            if i not in ended and proc.poll() is not None:
                ended[i] = {"seconds": round(time.monotonic() - began, 1), "exit": proc.returncode}
        time.sleep(0.1)
    return {
        "jobs": [ended[i] for i in range(len(running))],
        "seconds": max(e["seconds"] for e in ended.values()),
    }


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0] if __doc__ else None)
    p.add_argument("--archetype", default="data-ml")
    p.add_argument("--copies", type=int, default=4)
    p.add_argument("--workers", type=int, nargs="+", default=[1, 2, 4])
    p.add_argument("--repeat", type=int, default=4)
    p.add_argument("--rest", type=int, default=15, help="seconds between runs")
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args(argv)
    if sys.platform != "darwin":
        p.error("it reads macOS's vm_stat and sysctl")
    with tempfile.TemporaryDirectory() as work:
        copies = []
        for i in range(args.copies):
            out = render(Path(work) / f"p{i}", archetype=args.archetype, owner="someone")
            subprocess.run(["uv", "sync", "--locked", "-q"], cwd=out, env=ENV, check=True)
            subprocess.run(
                ["uv", "pip", "install", "-q", "--python", ".venv", "pytest-xdist"],
                cwd=out,
                env=ENV,
                check=True,
            )
            subprocess.run(_job(1), cwd=out, env=ENV, check=True)  # no cold first run later
            copies.append(out)
        result: dict[str, Any] = {"archetype": args.archetype, "repeat": args.repeat}
        with Sampler() as sampler:
            time.sleep(10)
            result["at_once"] = {}
            for k in range(1, args.copies + 1):
                sampler.label = f"at-once-{k}"
                result["at_once"][k] = _at_once([(c, _job(args.repeat)) for c in copies[:k]])
                sampler.label = "rest"
                time.sleep(args.rest)
            result["xdist"] = {}
            for w in args.workers:
                sampler.label = f"xdist-{w}"
                result["xdist"][w] = _at_once([(copies[0], _job(args.repeat, f"-n {w}"))])
                sampler.label = "rest"
                time.sleep(args.rest)
        result["samples"] = sampler.samples
        result["worker_rss_kb"] = {k: sorted(v.values()) for k, v in sampler.workers.items()}
    args.out.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
