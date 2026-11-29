"""The renders every test file shares (#350).

A test that reads what the template renders asks `shared_render` for it: one
render per answer set for the whole session, however many tests and files ask.
A test that writes into the rendered files, or runs a tool inside them, asks
`render_copy` for a copy of its own. A test of creation or update itself calls
`template_render.render()`.

A test that changes a shared render fails, and says which files it changed.
"""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import pytest

from template_render.shared import RenderCopy, SharedRender, SharedRenders

_RENDERS = pytest.StashKey[SharedRenders]()


@pytest.fixture(scope="session")
def _shared_renders(
    request: pytest.FixtureRequest, tmp_path_factory: pytest.TempPathFactory
) -> SharedRenders:
    renders = SharedRenders(tmp_path_factory.mktemp("shared-renders"))
    request.config.stash[_RENDERS] = renders
    return renders


@pytest.fixture(scope="session")
def shared_render(_shared_renders: SharedRenders) -> SharedRender:
    """`shared_render(archetype="web")`: the session's render of those answers.
    Read-only: the test fails if it leaves the files changed."""
    return _shared_renders.get


@pytest.fixture
def render_copy(_shared_renders: SharedRenders, tmp_path: Path) -> RenderCopy:
    """`render_copy(archetype="web")`: a copy of that render under `tmp_path`,
    for a test that writes into it or runs a tool in it."""
    made = 0

    def copy(**answers: object) -> Path:
        nonlocal made
        made += 1
        return _shared_renders.copy(tmp_path / f"render-{made}", **answers)

    return copy


@pytest.hookimpl(wrapper=True, tryfirst=True)
def pytest_runtest_setup(item: pytest.Item) -> Iterator[None]:
    renders = item.config.stash.get(_RENDERS, None)
    if renders is not None:
        renders.begin()
    return (yield)


@pytest.hookimpl(wrapper=True)
def pytest_runtest_call(item: pytest.Item) -> Iterator[None]:
    """Fails the test that left a shared render changed. Only a test that
    passed is told: a failing test keeps its own failure."""
    renders = item.config.stash.get(_RENDERS, None)
    try:
        yield
    except BaseException:
        if renders is not None:
            renders.changed()
        raise
    changed = renders.changed() if renders is not None else []
    if changed:
        pytest.fail(
            "this test changed a shared render, which every other test reads; "
            "ask `render_copy` for a copy of its own instead of `shared_render`. Changed: "
            + "; ".join(changed),
            pytrace=False,
        )
