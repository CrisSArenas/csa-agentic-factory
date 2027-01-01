# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
"""Uses only servers on this computer."""
import socket
import threading
import unittest
from unittest import mock
from http.server import BaseHTTPRequestHandler, HTTPServer

import netcheck


class Answer(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(503 if self.path == "/busy" else 200)
        self.end_headers()

    def log_message(self, *args):
        pass


class NetCheck(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), Answer)
        cls.port = cls.server.server_port
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def problem(self, target, **options):
        steps, _, _ = netcheck.check(target, timeout=1.0, **options)
        return next((step[4] for step in steps if not step[0]), None)

    def test_everything_works(self):
        steps, good, total = netcheck.check(f"http://127.0.0.1:{self.port}/")
        self.assertEqual([step[1] for step in steps], ["name", "connect", "answer"])
        self.assertEqual((good, total), (1, 1))

    def test_server_error(self):
        self.assertEqual(self.problem(f"http://127.0.0.1:{self.port}/busy"), "server error")

    def test_port_that_does_not_speak_tls(self):
        self.assertEqual(self.problem(f"127.0.0.1:{self.port}", force_tls=True), "no tls")

    def test_connected_but_silent(self):
        with socket.create_server(("127.0.0.1", 0)) as silent:
            self.assertEqual(self.problem(f"http://127.0.0.1:{silent.getsockname()[1]}/"), "no answer")

    def test_open_port_where_encryption_never_finishes(self):
        with socket.create_server(("127.0.0.1", 0)) as silent:
            self.assertEqual(self.problem(f"127.0.0.1:{silent.getsockname()[1]}", force_tls=True), "tls timeout")

    def test_name_that_does_not_exist(self):
        with mock.patch("socket.getaddrinfo", side_effect=socket.gaierror(-2, "Name or service not known")):
            self.assertEqual(self.problem("missing.example:443"), "not found")

    def test_refused_and_timeout_are_different(self):
        self.assertEqual(netcheck.connect_problem(ConnectionRefusedError()), "refused")
        self.assertEqual(netcheck.connect_problem(socket.timeout()), "timeout")

    def test_bad_targets(self):
        for target in ("example.com", "ftp://example.com", ":443"):
            with self.assertRaises(ValueError):
                netcheck.parse(target, False)


if __name__ == "__main__":
    unittest.main()
