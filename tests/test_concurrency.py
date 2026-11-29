"""The measurement #309 made reads `vm_stat` the way the kernel counts it."""

from __future__ import annotations

import pytest

from template_render.concurrency import read_vm_stat

VM_STAT = """Mach Virtual Memory Statistics: (page size of 16384 bytes)
Pages free:                                     3959.
Pages active:                                  94996.
Pages inactive:                                90468.
Pages speculative:                              3604.
Pages throttled:                                   0.
Pages wired down:                             117079.
Pages stored in compressor:                   378584.
Pages occupied by compressor:                 178505.
Swapins:                                   167554479.
Swapouts:                                  175509329.
"""


def test_n_over_n_plus_c_counts_free_active_inactive_and_speculative() -> None:
    ratio, swapins = read_vm_stat(VM_STAT)
    n = 3959 + 94996 + 90468 + 3604
    # C is the pages the compressor occupies, not the pages stored in it.
    assert ratio == n / (n + 178505)
    assert round(ratio, 2) == 0.52
    assert swapins == 167554479


def test_a_missing_count_is_an_error_not_a_zero() -> None:
    with pytest.raises(ValueError, match="Pages occupied by compressor"):
        read_vm_stat(VM_STAT.replace("Pages occupied by compressor", "Pages gone"))
