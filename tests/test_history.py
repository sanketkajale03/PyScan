import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
from database import scan_history


class HistoryTests(unittest.TestCase):
    def test_add_get_delete_and_clear(self):
        with tempfile.TemporaryDirectory() as tmp:
            history_path = Path(tmp) / "history.json"
            with patch.object(scan_history, "HISTORY_FILE", history_path), patch.object(scan_history, "DATA_DIR", Path(tmp)):
                record = {"scan_id": "test-1", "target": "127.0.0.1"}
                scan_history.add(record)
                self.assertEqual(len(scan_history.get_all()), 1)
                self.assertTrue(scan_history.delete("test-1"))
                self.assertEqual(scan_history.clear(), 0)


if __name__ == "__main__":
    unittest.main()
