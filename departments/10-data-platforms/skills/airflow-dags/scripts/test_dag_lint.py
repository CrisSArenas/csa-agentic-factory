# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from dag_lint import lint, main

GOOD = '''
from airflow.sdk import DAG, Variable, task

with DAG("orders", schedule="@daily", default_args={"retries": 3}) as dag:
    @task
    def load(logical_date=None):
        import pandas
        return Variable.get("bucket")
    load()
'''


def levels(text):
    return [level for level, _, _ in lint(text)]


class Lint(unittest.TestCase):
    def test_good_file_is_quiet(self):
        self.assertEqual(lint(GOOD), [])

    def test_variable_at_the_top(self):
        self.assertEqual(levels('from airflow.sdk import Variable\nx = Variable.get("a")'), ["HIGH"])

    def test_variable_as_default_of_a_function(self):
        self.assertEqual(levels('def f(x=Variable.get("a")):\n    pass'), ["HIGH"])

    def test_body_of_a_dag_function_runs_at_parse_time(self):
        text = '@dag(schedule=None, default_args={"retries": 1})\ndef flow():\n    x = Variable.get("a")\n'
        self.assertEqual(levels(text), ["HIGH"])

    def test_task_inside_a_dag_function_does_not(self):
        text = ('@dag(schedule=None, default_args={"retries": 1})\ndef flow():\n    @task\n    def one():\n'
                '        return Variable.get("a")\n    one()\n')
        self.assertEqual(lint(text), [])

    def test_clock_in_a_task_and_at_the_top(self):
        self.assertEqual(levels("def one():\n    return datetime.now()"), ["MEDIUM"])
        self.assertEqual(levels('DAG("x", schedule=None, start_date=datetime.now(), default_args={"retries": 1})'), ["HIGH"])

    def test_network_call_and_heavy_import(self):
        self.assertEqual(levels('import pandas\nrows = requests.get("https://example.com")'), ["HIGH", "LOW"])

    def test_sensor_modes(self):
        self.assertEqual(levels('FileSensor(task_id="a", filepath="x")'), ["MEDIUM"])
        self.assertEqual(lint('FileSensor(task_id="a", filepath="x", deferrable=True)'), [])

    def test_dag_without_schedule_and_retries(self):
        self.assertEqual(sorted(levels('DAG("x")')), ["LOW", "MEDIUM"])
        self.assertEqual(lint('DAG("x", **settings)'), [])


class Program(unittest.TestCase):
    def run_main(self, **files):
        with tempfile.TemporaryDirectory() as folder:
            for name, text in files.items():
                (Path(folder) / f"{name}.py").write_text(text, encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                return main([folder])

    def test_exit_codes(self):
        self.assertEqual(self.run_main(a=GOOD), 0)
        self.assertEqual(self.run_main(a='DAG("x")'), 1)
        self.assertEqual(self.run_main(), 2)
        self.assertEqual(self.run_main(a=GOOD, b="def ("), 3)


if __name__ == "__main__":
    unittest.main()
