"""The record of what a project gives people, `docs/agents/product.md` (#409).

Every render gets it with every value `not recorded`: the template cannot know
whether anyone was asked. A person or `/plinth:new-project` writes the values.
The file is in `_skip_if_exists`, so an update brings it to a project that
lacks it and never touches one that has it, whatever the person wrote.
`/plinth:guide` reads it next, by the line format held below.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest
import yaml  # type: ignore[import-untyped]

from template_render import TEMPLATE_ROOT
from template_render.shared import SharedRender

RECORD = "docs/agents/product.md"
KINDS = ("cli", "library", "backend", "data-ml", "web", "dashboard")
#: The file a fresh render holds, line for line (the format decided on #409).
FRESH = [
    "# What this project gives people",
    "",
    "Write each value in your own words when it is known; `not decided` and",
    "`only I run it` are values too. Only the list items are read.",
    "",
    "- gives: not recorded",
    "- goes to: not recorded",
    "- for: not recorded",
    "",
    "## Open decisions",
    "",
    "- release path: not recorded",
]


#: Every kind on every host it renders for: `web` is GitHub only.
RENDERS = [
    (kind, host)
    for kind in KINDS
    for host in ("github", "gitlab")
    if (kind, host) != ("web", "gitlab")
]


@pytest.mark.parametrize(("archetype", "host"), RENDERS)
def test_a_fresh_render_holds_the_record_line_for_line(
    shared_render: SharedRender, archetype: str, host: str
) -> None:
    out = shared_render(archetype=archetype, host=host)
    assert (out / RECORD).read_text(encoding="utf-8").splitlines() == FRESH


def test_the_record_s_facts_read_by_the_decided_rules() -> None:
    """What a reader takes from the file: the list items split at the first
    `: `, three facts and the open decisions, each `not recorded`."""
    items = [line[2:] for line in FRESH if line.startswith("- ")]
    pairs = [item.split(": ", 1) for item in items]
    assert pairs == [
        ["gives", "not recorded"],
        ["goes to", "not recorded"],
        ["for", "not recorded"],
        ["release path", "not recorded"],
    ]
    # `not decided` and `only I run it` are written by a person or the skill,
    # never by the template.
    assert not any(value in ("not decided", "only I run it") for _, value in pairs)


def test_the_record_is_kept_on_update_by_skip_if_exists() -> None:
    config = yaml.safe_load((TEMPLATE_ROOT / "copier.yml").read_text(encoding="utf-8"))
    assert RECORD in config["_skip_if_exists"]
    assert (TEMPLATE_ROOT / "template" / RECORD).is_file(), "a plain file: it carries no variable"


def _git(cwd: Path, *args: str) -> str:
    return subprocess.run(  # noqa: S603
        ["git", "-c", "user.name=t", "-c", "user.email=t@e", *args],  # noqa: S607
        cwd=cwd,
        check=True,
        capture_output=True,
        text=True,
    ).stdout


@pytest.fixture(scope="module")
def two_releases(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """This tree without the record as `v8.0.0` (a release before it), this
    tree as `v9.0.0`, and as `v9.0.1` with the template's copy of the record
    changed: a later release that reaches no project that has it."""
    tpl = tmp_path_factory.mktemp("product-releases") / "tpl"
    shutil.copytree(
        TEMPLATE_ROOT,
        tpl,
        symlinks=True,
        ignore=shutil.ignore_patterns(
            ".git", ".venv", "dist", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache"
        ),
    )
    _git(tpl, "init", "-q", "-b", "main")
    config = tpl / "copier.yml"
    this_config = config.read_text(encoding="utf-8")
    record = tpl / "template" / RECORD
    this_record = record.read_text(encoding="utf-8") if record.is_file() else ""
    record.unlink(missing_ok=True)
    config.write_text(this_config.replace(f'  - "{RECORD}"\n', ""), encoding="utf-8")
    _git(tpl, "add", "-A")
    _git(tpl, "commit", "-qm", "before the record")
    _git(tpl, "tag", "-a", "-m", "v8.0.0", "v8.0.0")
    config.write_text(this_config, encoding="utf-8")
    if this_record:
        record.write_text(this_record, encoding="utf-8")
    _git(tpl, "add", "-A")
    _git(tpl, "commit", "-q", "--allow-empty", "-m", "this tree")
    _git(tpl, "tag", "-a", "-m", "v9.0.0", "v9.0.0")
    record.write_text(
        record.read_text(encoding="utf-8").replace(
            "- release path: not recorded", "- release path: not recorded\n- hosting: not recorded"
        ),
        encoding="utf-8",
    )
    _git(tpl, "commit", "-qam", "a changed record")
    _git(tpl, "tag", "-a", "-m", "v9.0.1", "v9.0.1")
    return tpl


@pytest.mark.parametrize("host", ["github", "gitlab"])
def test_an_update_keeps_every_value_the_person_wrote(
    tmp_path: Path, two_releases: Path, host: str
) -> None:
    """Every value edited, then an update across a release that changes the
    template's copy: the edits are intact, the release's change did not land,
    and nothing conflicts."""
    import copier

    proj = tmp_path / "proj"
    copier.run_copy(
        str(two_releases),
        str(proj),
        data={"project_name": "probe", "license": "MIT", "archetype": "cli", "host": host},
        defaults=True,
        quiet=True,
        unsafe=False,
        vcs_ref="v9.0.0",
    )
    record = proj / RECORD
    edited = (
        record.read_text(encoding="utf-8")
        .replace("- gives: not recorded", "- gives: a web app and a CSV file")
        .replace("- goes to: not recorded", "- goes to: not decided")
        .replace("- for: not recorded", "- for: only I run it")
        .replace("- release path: not recorded", "- release path: open")
    )
    record.write_text(edited, encoding="utf-8")
    _git(proj, "init", "-q", "-b", "main")
    _git(proj, "add", "-A")
    _git(proj, "commit", "-qm", "the render, the record written")
    copier.run_update(
        str(proj), defaults=True, overwrite=True, quiet=True, unsafe=False, vcs_ref="v9.0.1"
    )
    assert record.read_text(encoding="utf-8") == edited
    assert "hosting" not in edited
    assert _git(proj, "diff", "--name-only", "--diff-filter=U") == ""
    changed = _git(proj, "status", "--porcelain").splitlines()
    assert not any(RECORD in line for line in changed), changed
    assert not any(
        "<<<<<<<" in f.read_text(encoding="utf-8", errors="replace")
        for f in proj.rglob("*")
        if f.is_file() and ".git" not in f.relative_to(proj).parts
    )


@pytest.mark.parametrize("archetype", KINDS)
def test_a_project_made_before_the_record_receives_it_and_nothing_else(
    tmp_path: Path, two_releases: Path, archetype: str
) -> None:
    """A project made at a release without the file, updated to one with it:
    the file arrives as a fresh render has it, and no other file changes (the
    answers file only moves its `_commit`)."""
    import copier

    proj = tmp_path / "proj"
    copier.run_copy(
        str(two_releases),
        str(proj),
        data={"project_name": "probe", "license": "MIT", "archetype": archetype},
        defaults=True,
        quiet=True,
        unsafe=False,
        vcs_ref="v8.0.0",
    )
    assert not (proj / RECORD).exists()
    _git(proj, "init", "-q", "-b", "main")
    _git(proj, "add", "-A")
    _git(proj, "commit", "-qm", "the render")
    copier.run_update(
        str(proj), defaults=True, overwrite=True, quiet=True, unsafe=False, vcs_ref="v9.0.0"
    )
    assert (proj / RECORD).read_text(encoding="utf-8").splitlines() == FRESH
    assert sorted(_git(proj, "status", "--porcelain", "-uall").splitlines()) == [
        " M .copier-answers.yml",
        f"?? {RECORD}",
    ]
    assert _git(proj, "diff", "-U0", ".copier-answers.yml").count("\n+_commit: ") == 1


#: The opening of each Releasing section: the path is the one for when the
#: project publishes that way, and the record says what it gives people.
_PYPI = "This path applies when this project publishes a package on PyPI;"
_FILES = "This path applies when this project hands out its package as files;"
RELEASING = {
    ("cli", "MIT"): _PYPI,
    ("library", "MIT"): _PYPI,
    ("cli", "Proprietary"): _FILES,
    ("library", "Proprietary"): _FILES,
    ("backend", "MIT"): "This path applies when this project publishes a container image;",
    ("data-ml", "MIT"): "This path applies when this project publishes a model's files;",
}


@pytest.mark.parametrize(("archetype", "license_"), sorted(RELEASING))
def test_the_releasing_section_states_its_path_under_the_condition(
    shared_render: SharedRender, archetype: str, license_: str
) -> None:
    readme = (shared_render(archetype=archetype, license=license_) / "README.md").read_text(
        encoding="utf-8"
    )
    section = readme.split("## Releasing\n", 1)[1].split("\n## ", 1)[0]
    first = section.strip().split("\n\n", 1)[0]
    assert first.splitlines()[0] == RELEASING[(archetype, license_)], first
    assert "[`docs/agents/product.md`](docs/agents/product.md)" in first, first
    # The unconditioned claim comes only after the condition.
    assert section.index("This path applies when") < section.index("A version tag")
