"""Sucht in Dateien, Bild-Metadaten und Commit-Texten nach privaten Angaben.

Aufruf: python tools/check_privacy.py
Geprüft wird alles, was Git veröffentlichen würde: private IPs, Hostnamen, E-Mail-Adressen,
Laufwerkspfade und der Benutzername dieses Rechners. Eigene Namen stehen je Zeile in der Datei
.private-words. Sie liegt nur lokal, damit die Namen nicht selbst im Repo landen.
Was auf einem Bild zu sehen ist, erkennt das Skript nicht: Bildschirmfotos immer ansehen.
"""

import getpass
import re
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATTERNS = {
    "private IP": r"\b(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b",
    "Hostname": r"\b[a-z0-9-]+\.(?:local|lan|fritz\.box|home\.arpa|internal|duckdns\.org|nabu\.casa)\b",
    "Laufwerkspfad": r"(?<![A-Za-z0-9])[A-Za-z]:[\\/](?![\\/])\w|/(?:home|Users)/\w",
    "E-Mail-Adresse": r"\b[\w.+-]+@(?!users\.noreply\.github\.com|anthropic\.com)[\w-]+\.[a-z]{2,}\b",
}
# Mehr braucht ein PNG nicht zur Anzeige. Alles andere (Text, EXIF, Zeit) sind Metadaten.
PNG_CHUNKS = {b"IHDR", b"PLTE", b"IDAT", b"IEND", b"tRNS", b"sRGB", b"gAMA", b"pHYs", b"sBIT"}
CI_USERS = {"runner", "root"}


def rules(words: list[str]) -> dict[str, re.Pattern[str]]:
    found = {name: re.compile(pattern, re.I) for name, pattern in PATTERNS.items()}
    if words:
        joined = "|".join(re.escape(word) for word in words)
        found["privater Name"] = re.compile(joined, re.I)
    return found


def private_words(root: Path) -> list[str]:
    path = root / ".private-words"
    lines = path.read_text(encoding="utf-8").splitlines() if path.exists() else []
    words = [line.strip() for line in lines if line.strip()]
    user = getpass.getuser()
    return words if user in CI_USERS else [*words, user]


def check_text(where: str, text: str, patterns: dict[str, re.Pattern[str]]) -> list[str]:
    """Meldet Ort und Art, nicht den Fund selbst: Die Ausgabe kann in öffentlichen Logs stehen."""
    return [
        f"{where}:{number}: {name}"
        for number, line in enumerate(text.splitlines(), 1)
        for name, pattern in patterns.items()
        if pattern.search(line)
    ]


def check_png(where: str, data: bytes) -> list[str]:
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return [f"{where}: kein PNG"]
    hits, position = [], 8
    while position < len(data):
        length, kind = struct.unpack(">I4s", data[position : position + 8])
        if kind not in PNG_CHUNKS:
            hits.append(f"{where}: Metadaten {kind.decode('latin-1')}")
        position += length + 12
        if kind == b"IEND":
            break
    return hits + ([f"{where}: Daten hinter dem Bildende"] if position < len(data) else [])


def git(*arguments: str) -> str:
    command = ["git", "-C", str(ROOT), *arguments]
    return subprocess.run(command, capture_output=True, check=True, encoding="utf-8").stdout


def main() -> int:
    patterns = rules(private_words(ROOT))
    hits: list[str] = []
    for name in filter(None, git("ls-files", "-z").split("\0")):
        path = ROOT / name
        if not path.exists():
            continue
        hits += check_text(f"Dateiname {name}", name, patterns)
        data = path.read_bytes()
        if path.suffix == ".png":
            hits += check_png(name, data)
            continue
        try:
            hits += check_text(name, data.decode("utf-8"), patterns)
        except UnicodeDecodeError:
            hits.append(f"{name}: unbekannte Binärdatei")
    for entry in filter(None, git("log", "--all", "--format=%h%n%an%n%ae%n%cn%n%ce%n%B%x00").split("\0")):
        commit, _, text = entry.strip().partition("\n")
        hits += check_text(f"Commit {commit}", text, patterns)
    print("\n".join(hits) or "Keine privaten Angaben gefunden.")
    if not (ROOT / ".private-words").exists():
        print("Hinweis: .private-words fehlt, eigene Namen wurden nicht geprüft.")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
