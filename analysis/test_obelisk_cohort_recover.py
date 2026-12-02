"""Metadata-only fixtures for selective cohort recovery. Run this file directly."""
import csv
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))  # python -I drops the script's own directory
from obelisk_cohort_recover import acquisition_lock, inputs, prepare


class RecoveryTest(unittest.TestCase):
    def setUp(self):
        scratch = Path(__file__).resolve().parents[1] / "external"
        scratch.mkdir(exist_ok=True)
        tmp = tempfile.TemporaryDirectory(dir=scratch)
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.work = self.base / "old"
        self.new = self.base / "new"
        self.matching = self.base / "matching"
        self.matching.mkdir()
        (self.work / "sra").mkdir(parents=True)
        self.runs = [{"run": r, "reads": 10} for r in ("S", "E", "M")]
        md5 = "0" * 32
        self.archive = {r["run"]: (10, {m: ("12", md5) for m in "12"}) for r in self.runs}
        rows = []
        for r in self.runs:
            run = r["run"]
            for mate in "12":
                rows.append([run, mate, "12", md5, "12", md5, "10"])
                marker = self.work / f"{run}_{mate}.done"
                marker.touch()
                os.utime(marker, (1_700_000_000, 1_700_000_000))
                if (run, mate) != ("M", "2"):
                    kept = self.matching / f"{run}_{mate}.txt"
                    kept.touch()
                    stamp = 1_700_000_004 if (run, mate) == ("S", "1") else 1_699_999_996
                    os.utime(kept, (stamp, stamp))
        counts = "S spots=10 records_dumped=20"
        (self.work / "sra/S.counts").write_text(counts)
        (self.work / "S_sra.done").touch()
        (self.work / "M_sra.done").touch()
        rows.append(["S", "1", "sra", "vdb-validate: consistent; " + counts, "sra", "sra", "10"])
        with (self.work / "files_new.tsv").open("w", newline="") as stream:
            csv.writer(stream, delimiter="\t").writerows([inputs.FIELDS, *rows])

    def prepare(self):
        return prepare(self.work, self.new, self.runs, self.archive, self.matching)

    def test_selective_recovery_and_retry(self):
        original = (self.work / "files_new.tsv").read_bytes()
        self.assertEqual(self.prepare(), (2, 1))
        self.assertEqual({p.name for p in self.new.glob("*.done")},
                         {"S_sra.done", "E_1.done", "E_2.done"})
        self.assertEqual([p.name for p in (self.new / "sra").iterdir()], ["S.counts"])
        self.assertEqual([(r["run"], r["mate"]) for r in inputs.read_tsv(self.new / "files_new.tsv")],
                         [("S", "1"), ("E", "1"), ("E", "2")])
        self.assertEqual((self.work / "files_new.tsv").read_bytes(), original)
        self.assertTrue((self.work / "M_sra.done").exists())
        with self.assertRaises(ValueError):
            self.prepare()

    def test_incomplete_copy_and_concurrent_writer(self):
        with patch("obelisk_cohort_recover.shutil.copy2", side_effect=OSError("interrupted")):
            with self.assertRaises(OSError):
                self.prepare()
        self.assertEqual({p.name for p in self.base.iterdir()}, {"old", "matching"})
        with acquisition_lock(self.work):
            with self.assertRaises(SystemExit):
                self.prepare()
        self.assertFalse(self.new.exists())


if __name__ == "__main__":
    unittest.main()
