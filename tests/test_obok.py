"""Tests for the Obok (Kobo) plugin core."""

import io

import dedrm_test_utils as U

obok = U.load("obok")


def test_unpad_removes_pkcs7_padding():
    assert obok.unpad(b"data\x04\x04\x04\x04") == b"data"


def test_kobo_hash_keys_present():
    assert obok.KOBO_HASH_KEYS == ["88b3a2e13", "XzUhGYdFp", "NoCanLook", "QJhwzAtXL"]


class _FakeStream:
    encoding = "utf-8"

    def __init__(self):
        self.buffer = io.BytesIO()


def test_safeunbuffered_encodes_str():
    fake = _FakeStream()
    obok.SafeUnbuffered(fake).write("héllo")
    assert fake.buffer.getvalue() == "héllo".encode("utf-8")


def test_safeunbuffered_passes_bytes_through():
    fake = _FakeStream()
    obok.SafeUnbuffered(fake).write(b"\x00\x01\x02")
    assert fake.buffer.getvalue() == b"\x00\x01\x02"
