"""Prüft das Datenschutz-Skript und wendet es auf das Repo an."""

import struct
import sys
import zlib
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import check_privacy as privacy  # noqa: E402

# Zusammengesetzt, damit diese Datei nicht selbst als Fund gilt
BAD = [
    "192.168." + "1.20",
    "10.0." + "0.5",
    "http://server." + "fritz.box",
    "J:" + "\\Ordner",
    "N:" + "/Ordner",
    "/home" + "/name",
    "jemand" + "@example.org",
    "Vorname",
]
GOOD = ["127.0.0.1", "https://example.org/a", "1.2.3", "x@users.noreply.github.com", "name: Demo"]


@pytest.mark.parametrize("text", BAD)
def test_finds_private_data(text: str) -> None:
    assert privacy.check_text("x", text, privacy.rules(["vorname"]))


@pytest.mark.parametrize("text", GOOD)
def test_accepts_public_data(text: str) -> None:
    assert not privacy.check_text("x", text, privacy.rules(["vorname"]))


def png(*kinds: bytes) -> bytes:
    body = b"".join(struct.pack(">I", 1) + k + b"x" + struct.pack(">I", zlib.crc32(k + b"x")) for k in kinds)
    return b"\x89PNG\r\n\x1a\n" + body


def test_finds_image_metadata() -> None:
    assert not privacy.check_png("x", png(b"IHDR", b"IDAT", b"IEND"))
    assert privacy.check_png("x", png(b"IHDR", b"tEXt", b"IEND"))
    assert privacy.check_png("x", png(b"IHDR", b"eXIf", b"IEND"))
    assert privacy.check_png("x", png(b"IHDR", b"IEND") + b"Anhang")


def test_repo_is_clean(capsys: pytest.CaptureFixture[str]) -> None:
    result = privacy.main()
    assert result == 0, capsys.readouterr().out
