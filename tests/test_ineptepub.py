"""Tests for ineptepub helpers."""

import dedrm_test_utils as U

epub = U.load("ineptepub", package="dedrm")


def test_unpad_removes_pkcs7_padding():
    assert epub.unpad(b"data\x04\x04\x04\x04") == b"data"
