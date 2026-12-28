"""Offline safety checks for Night Court canonical FTP path translation."""
import ftplib
import unittest
from ftp_plex_paths import canonical_path, locate_verified
from pilot_ftp_video_acoustics import candidate


class FakeFTP:
    def __init__(self, sizes):
        self.sizes = sizes
        self.commands = []
    def voidcmd(self, cmd):
        self.commands.append(cmd)
        return "200 OK"
    def size(self, path):
        self.commands.append("SIZE " + path)
        if path not in self.sizes:
            raise ftplib.error_perm("550 File unavailable")
        return self.sizes[path]


class AliasTests(unittest.TestCase):
    def test_193_exact_unique_paths_with_no_replacements(self):
        import json
        from ftp_plex_paths import ALIASES
        rows = json.loads(ALIASES.read_text())["moves"]
        self.assertEqual(len(rows), 193)
        self.assertEqual(len({x["from"] for x in rows}), 193)
        self.assertEqual(len({x["to"] for x in rows}), 193)
        self.assertTrue(all(x["from"].startswith("/downloads/Night Court TVRip S1-S9/") for x in rows))
        self.assertTrue(all(x["to"].startswith("/downloads/Night Court (1984)/Season ") for x in rows))
        self.assertTrue(all(x["from"].endswith(".avi") and x["to"].endswith(".avi") for x in rows))

    def test_prefers_verified_canonical_path(self):
        item = candidate()
        path = canonical_path(item["remote_path"], item["size_bytes"])
        ftp = FakeFTP({path: item["size_bytes"]})
        self.assertEqual(locate_verified(ftp, item), path)
        self.assertIn("SIZE " + path, ftp.commands)

    def test_falls_back_to_original_only_if_canonical_absent(self):
        item = candidate()
        ftp = FakeFTP({item["remote_path"]: item["size_bytes"]})
        self.assertEqual(locate_verified(ftp, item), item["remote_path"])

    def test_rejects_wrong_canonical_size(self):
        item = candidate()
        path = canonical_path(item["remote_path"], item["size_bytes"])
        ftp = FakeFTP({path: 3, item["remote_path"]: item["size_bytes"]})
        with self.assertRaisesRegex(ValueError, "size differs"):
            locate_verified(ftp, item)

    def test_rejects_unknown_path_or_size(self):
        with self.assertRaises(ValueError):
            canonical_path("/downloads/other.avi", 100)
        item = candidate()
        with self.assertRaises(ValueError):
            canonical_path(item["remote_path"], item["size_bytes"] + 1)


if __name__ == "__main__":
    unittest.main()
