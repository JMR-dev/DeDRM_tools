"""Tests for erdr2pml helpers.

erdr2pml imports the stdlib ``cgi`` module, which was removed in Python 3.13.
On such interpreters the whole module is unimportable, so these tests are
skipped (calibre currently ships Python 3.8-3.11, where they run).
"""

import pytest

import dedrm_test_utils as U

try:
    erdr2pml = U.load("erdr2pml", package="dedrm")
    _skip_reason = None
except Exception as exc:  # pragma: no cover - depends on interpreter version
    erdr2pml = None
    _skip_reason = "erdr2pml not importable: {0}".format(exc)

pytestmark = pytest.mark.skipif(erdr2pml is None, reason=_skip_reason or "")


def test_dexor_is_involutive():
    table = bytes(range(7, 7 + 16))
    text = b"some secret payload!"
    once = erdr2pml.deXOR(text, 0, table)
    assert once != text
    assert erdr2pml.deXOR(once, 0, table) == text


def test_sanitize_filename_strips_separators():
    name = erdr2pml.sanitizeFileName("a/b\\c")
    assert "/" not in name
    assert "\\" not in name
