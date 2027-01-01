# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from stage_report import MB, judge, log_files, main, read_events


def task(stage=1, seconds=10, mb=100, spill=0, gc=0, failed=False, killed=False):
    return {"Event": "SparkListenerTaskEnd", "Stage ID": stage, "Stage Attempt ID": 0,
            "Task Info": {"Launch Time": 1000, "Finish Time": 1000 + seconds * 1000, "Failed": failed, "Killed": killed},
            "Task Metrics": {"Executor Run Time": seconds * 1000, "JVM GC Time": gc * 1000, "Disk Bytes Spilled": spill * MB,
                             "Input Metrics": {"Bytes Read": 0},
                             "Shuffle Read Metrics": {"Remote Bytes Read": mb * MB, "Local Bytes Read": 0}}}


DONE = {"Event": "SparkListenerStageCompleted", "Stage Info": {"Stage ID": 1, "Stage Name": "save at job.py:40"}}


class Report(unittest.TestCase):
    def write(self, events, name="log"):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        path = Path(folder.name) / name
        path.write_text("\n".join(e if isinstance(e, str) else json.dumps(e) for e in events), encoding="utf-8")
        return path

    def findings(self, events):
        stages, _ = read_events([self.write(events)])
        return [text.split(":")[0].split(",")[0] for text in judge(stages[1])[1]]

    def run_main(self, path):
        with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()):
            return main([str(path)]), out.getvalue()

    def test_even_stage_is_quiet(self):
        self.assertEqual(self.findings([task() for _ in range(10)] + [DONE]), [])

    def test_skew_needs_both_limits(self):
        self.assertEqual(self.findings([task()] * 9 + [task(seconds=300, mb=2000)]), ["SKEW"])
        self.assertEqual(self.findings([task(mb=10)] * 9 + [task(mb=100)]), [])

    def test_slow_without_more_data(self):
        self.assertEqual(self.findings([task()] * 9 + [task(seconds=300)]), ["SLOW TASK"])

    def test_spill_memory_and_failures(self):
        self.assertEqual(self.findings([task(spill=600)] * 2), ["SPILL"])
        self.assertEqual(self.findings([task(gc=3)] * 2), ["MEMORY"])
        self.assertEqual(self.findings([task(), task(failed=True)]), ["FAILED TASKS"])

    def test_killed_copies_are_not_failures(self):
        self.assertEqual(self.findings([task(), task(seconds=900, killed=True)]), [])

    def test_exit_codes(self):
        self.assertEqual(self.run_main(self.write([task(), DONE]))[0], 0)
        self.assertEqual(self.run_main(self.write([task(failed=True), DONE]))[0], 1)
        self.assertEqual(self.run_main(self.write(["{}"]))[0], 2)
        self.assertEqual(self.run_main(self.write([task(), "{broken"]))[0], 3)
        self.assertEqual(self.run_main("missing-file")[0], 2)

    def test_name_is_shown(self):
        self.assertIn("save at job.py:40", self.run_main(self.write([task(), DONE]))[1])

    def test_compressed_log(self):
        path = self.write([])
        path.write_bytes(b"\x28\xb5\x2f\xfd\x00\x80\xff")
        self.assertEqual(self.run_main(path)[0], 2)

    def test_rolled_files_in_order(self):
        first = self.write([task()], "events_10_app")
        (first.parent / "events_2_app").write_text("", encoding="utf-8")
        (first.parent / "appstatus_app").write_text("", encoding="utf-8")
        self.assertEqual([p.name for p in log_files(first.parent)], ["events_2_app", "events_10_app"])


if __name__ == "__main__":
    unittest.main()
