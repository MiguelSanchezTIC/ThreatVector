from pathlib import Path
import tempfile
import unittest

from tools.analyze_telemetry import FIELDS, Sample, Thresholds, analyze, read_samples


class TelemetryTests(unittest.TestCase):
    def setUp(self):
        self.limits = Thresholds(1000)

    def test_normal(self):
        row = Sample("2026-01-01T00:00:00Z", 120, 0.1, 50, 0.1, 30)
        self.assertEqual(analyze(row, self.limits)["classification"],
                         "within_example_thresholds")

    def test_network(self):
        row = Sample("2026-01-01T00:00:00Z", 920, 5, 120, 1, 40)
        self.assertEqual(analyze(row, self.limits)["classification"], "network_pressure")

    def test_application(self):
        row = Sample("2026-01-01T00:00:00Z", 120, 0.1, 700, 10, 90)
        self.assertEqual(analyze(row, self.limits)["classification"], "application_pressure")

    def test_combined(self):
        row = Sample("2026-01-01T00:00:00Z", 980, 5, 700, 10, 90)
        self.assertEqual(analyze(row, self.limits)["classification"], "combined_pressure")

    def test_isolated_signal(self):
        row = Sample("2026-01-01T00:00:00Z", 920, 0.1, 50, 0.1, 30)
        self.assertEqual(analyze(row, self.limits)["classification"], "isolated_signal")

    def test_threshold_validation(self):
        for invalid in (0, -1, float("nan"), float("inf")):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                Thresholds(invalid)

    def test_demo(self):
        root = Path(__file__).resolve().parents[1]
        rows = read_samples(root / "examples" / "telemetry.csv")
        self.assertEqual(len(rows), 11)
        labels = {analyze(row, self.limits)["classification"] for row in rows}
        self.assertTrue({"network_pressure", "application_pressure", "combined_pressure"} <= labels)

    def test_bad_rows(self):
        for row in (
            "2026-01-01T00:00:00Z,120,101,50,0,20",
            "2026-01-01T00:00:00Z,nan,0,50,0,20",
            "2026-01-01T00:00:00,120,0,50,0,20",
            "2026-01-01T00:00:00Z,-1,0,50,0,20",
            "2026-01-01T00:00:00Z,120,0,50,0",
        ):
            with self.subTest(row=row), tempfile.TemporaryDirectory() as tmp:
                file = Path(tmp) / "bad.csv"
                file.write_text(",".join(FIELDS) + "\n" + row + "\n", encoding="utf-8")
                with self.assertRaises(ValueError):
                    read_samples(file)

    def test_duplicate_timestamp(self):
        row = "2026-01-01T00:00:00Z,120,0,50,0,20\n"
        with tempfile.TemporaryDirectory() as tmp:
            file = Path(tmp) / "bad.csv"
            file.write_text(",".join(FIELDS) + "\n" + row + row, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "strictly increase"):
                read_samples(file)


if __name__ == "__main__":
    unittest.main()
