"""Tests for headers_check.py. Run: python test_headers_check.py"""
import subprocess
import sys
import unittest

import headers_check

GOOD = """HTTP/2 200
strict-transport-security: max-age=63072000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' 'nonce-abc'; base-uri 'none'; frame-ancestors 'none'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
set-cookie: __Host-s=1; Secure; HttpOnly; SameSite=Lax; Path=/
"""


def names(text):
    return [f[1] for f in headers_check.check(headers_check.last_answer(text))]


class HeadersCheck(unittest.TestCase):
    def test_good_page_is_quiet(self):
        self.assertEqual(names(GOOD), [])

    def test_empty_page(self):
        self.assertEqual(set(names("HTTP/1.1 200 OK\nserver: x\n")), {"strict-transport-security", "content-security-policy", "x-content-type-options", "frame-ancestors", "referrer-policy"})

    def test_weak_policy(self):
        text = GOOD.replace("'nonce-abc'", "'unsafe-inline' https:")
        self.assertEqual(names(text), ["content-security-policy", "content-security-policy"])
        self.assertEqual(names(GOOD.replace("'nonce-abc'", "'nonce-abc' 'unsafe-inline'")), [])  # browsers ignore it beside a nonce

    def test_report_only_is_not_on(self):
        found = headers_check.check(headers_check.last_answer(GOOD.replace("content-security-policy:", "content-security-policy-report-only:")))
        self.assertIn("only reports", found[-1][2] + found[0][2])

    def test_cookie_and_old_signs(self):
        self.assertEqual(names(GOOD.replace("HttpOnly; ", "") + "x-powered-by: Express\n"), ["cookie __Host-s", "x-powered-by"])

    def test_only_the_last_answer_counts(self):
        self.assertEqual(names("HTTP/1.1 301 Moved\nlocation: https://x\n\n" + GOOD), [])

    def test_exit_codes(self):
        def run(text):
            return subprocess.run([sys.executable, "-B", headers_check.__file__, "-"], input=text, capture_output=True, text=True).returncode
        self.assertEqual((run(GOOD), run("HTTP/1.1 200 OK\n"), run("hello")), (0, 1, 2))


if __name__ == "__main__":
    unittest.main()
