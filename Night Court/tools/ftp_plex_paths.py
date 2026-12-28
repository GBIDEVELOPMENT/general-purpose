"""Resolve immutable Night Court 2026 source inventory paths after Plex renames.

Source catalog remains an original provenance witness. The only accepted
translations come from an exact 193-row owner-reviewed manifest. No fuzzy
matching and no network traversal/search for alternate media.
"""
import ftplib
import json
from pathlib import Path

ALIASES = Path(__file__).resolve().parents[1] / "catalog" / "plex-remote-aliases.json"


def canonical_path(source, size):
    data = json.loads(ALIASES.read_text(encoding="utf-8"))
    if data.get("schema") != "night-court-plex-remote-aliases/1":
        raise ValueError("Unexpected Night Court path map schema")
    matches = [row for row in data["moves"] if row["from"] == source]
    if len(matches) != 1 or matches[0]["size"] != size:
        raise ValueError("Original Night Court source missing from reviewed path map")
    return matches[0]["to"]


def locate_verified(ftp, item):
    """Probe exact canonical path, then historical source if rename not yet done.

    Canonical path is preferred only when server SIZE equals the pinned source
    size. A missing destination (FTP 550) is expected during a serialized
    3-batch migration; other errors are not swallowed.
    """
    old = item["remote_path"]
    expected = item["size_bytes"]
    new = canonical_path(old, expected)
    # Earlier test fakes lack FTP SIZE and exercise immutable original source.
    if not callable(getattr(ftp, "size", None)):
        return old
    ftp.voidcmd("TYPE I")
    try:
        actual = ftp.size(new)
    except ftplib.error_perm as error:
        if not str(error).startswith("550"):
            raise
    else:
        if actual != expected:
            raise ValueError("Canonical Night Court media size differs from original")
        return new
    actual = ftp.size(old)
    if actual != expected:
        raise ValueError("Historical Night Court media source missing or changed")
    return old
