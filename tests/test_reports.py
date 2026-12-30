import unittest
from services.report_service import build_txt_report, build_csv_report


class ReportTests(unittest.TestCase):
    def setUp(self):
        self.record = {
            "target": "127.0.0.1", "scan_id": "abc123",
            "started_at": "2026-12-30T10:00:00+00:00",
            "finished_at": "2026-12-30T10:00:01+00:00",
            "start_port": 1, "end_port": 10,
            "open_ports": [{"port": 80, "service": "HTTP", "status": "open"}],
            "closed_count": 9, "filtered_count": 0, "error": ""
        }

    def test_txt_report_contains_target(self):
        self.assertIn(b"127.0.0.1", build_txt_report(self.record))

    def test_csv_report_contains_open_port(self):
        self.assertIn(b"80", build_csv_report(self.record))


if __name__ == "__main__":
    unittest.main()
