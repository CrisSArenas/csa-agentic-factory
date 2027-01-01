# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import unittest

import service_check


def texts(code):
    return [f[2] for f in service_check.check(code)]


class ServiceCheck(unittest.TestCase):
    def test_blocking_in_async(self):
        code = "import time, requests\nasync def f():\n    time.sleep(1)\n    requests.get('x', timeout=3)\n"
        self.assertEqual(texts(code), ["time.sleep blocks the event loop in async def f", "requests.get blocks the event loop in async def f"])
        self.assertEqual(texts("import time\ndef f():\n    time.sleep(1)\n"), [])

    def test_function_inside_async_runs_elsewhere(self):
        self.assertEqual(texts("import time\nasync def f():\n    def g():\n        time.sleep(1)\n    return g\n"), [])

    def test_other_names(self):
        self.assertEqual(texts("from time import sleep as s\nasync def f():\n    s(1)\n"), ["time.sleep blocks the event loop in async def f"])

    def test_timeout(self):
        self.assertEqual(texts("import requests\nrequests.get('x')\n"), ["requests.get has no timeout"])
        self.assertEqual(texts("import requests\nrequests.get('x', **options)\n"), [])

    def test_shared_default(self):
        self.assertEqual(texts("def f(a, b=[], *, c={}):\n    pass\n"), ["default value of 'b' is shared by all calls", "default value of 'c' is shared by all calls"])
        self.assertEqual(texts("def f(a, b=None, c=()):\n    pass\n"), [])

    def test_swallowed(self):
        self.assertEqual(len(texts("try:\n    f()\nexcept Exception:\n    pass\n")), 1)
        self.assertEqual(texts("try:\n    f()\nexcept KeyError:\n    pass\n"), [])

    def test_time_zone(self):
        self.assertEqual(len(texts("from datetime import datetime\na = datetime.now()\nb = datetime.utcnow()\n")), 2)
        self.assertEqual(texts("from datetime import datetime, timezone\na = datetime.now(timezone.utc)\n"), [])

    def test_danger(self):
        self.assertEqual(len(texts("import yaml, pickle\nyaml.load(t)\nyaml.load(t, Loader=yaml.SafeLoader)\nyaml.safe_load(t)\npickle.loads(b)\n")), 2)
        self.assertEqual(len(texts("import subprocess\nsubprocess.run('ls ' + x, shell=True)\nsubprocess.run('ls', shell=True)\n")), 1)

    def test_reason_in_the_line(self):
        self.assertEqual(texts("import requests\nrequests.get('x')  # ok: local test server\n"), [])


if __name__ == "__main__":
    unittest.main()
