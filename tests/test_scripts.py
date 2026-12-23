"""Tries the two scripts with answers that are written here, so no site is asked.

usage: python3 tests/test_scripts.py        (needs requests, like the scripts themselves)
"""
import contextlib
import io
import os
import pathlib
import runpy
import socket
import sys
import tempfile
import unittest
from unittest import mock

import requests

HERE = pathlib.Path(__file__).resolve().parent.parent


def run(script, *arguments, web, address="192.0.2.10"):
    """What the script printed and the message it ended with. web is what each address answers, or the error it gives."""
    out, end, limits = io.StringIO(), None, []

    def get(url, timeout=None):
        limits.append(timeout)
        answer = web.get(url, requests.ConnectionError())
        if isinstance(answer, Exception):
            raise answer
        return mock.Mock(headers=answer, json=lambda: answer)

    lookup = mock.Mock(side_effect=[address] if address else socket.gaierror)
    with mock.patch.object(sys, "argv", [script, *arguments]), mock.patch("requests.get", get), \
            mock.patch("socket.gethostbyname", lookup), contextlib.redirect_stdout(out):
        try:
            runpy.run_path(str(HERE / script), run_name="__main__")
        except SystemExit as stop:
            end = stop.code
    return out.getvalue(), end, limits


class Inforecon(unittest.TestCase):
    SITE = {"https://lab.example": {"Server": "nginx"}}
    PLACE = {"https://ipinfo.io/192.0.2.10/json": {"loc": "29.3697,47.9783", "city": "Kuwait City", "country": "KW"}}

    def test_prints_the_headers_and_the_place(self):
        for name in ("lab.example", "https://lab.example/"):
            out, end, limits = run("inforecon.py", name, web={**self.SITE, **self.PLACE})
            self.assertIsNone(end)
            self.assertIn("nginx", out)
            self.assertIn("The IP address of lab.example is: 192.0.2.10", out)
            self.assertIn("Region: not given", out)
            self.assertIn("Country: KW", out)
            self.assertEqual(limits, [10, 10])

    def test_help_names_what_it_takes(self):
        out, end, _ = run("inforecon.py", web={})
        self.assertEqual(end, 1)
        self.assertIn("inforecon.py <name of the site", out)

    def test_says_why_there_is_no_answer(self):
        for error, message in ((requests.ReadTimeout(), "did not answer within 10 seconds"),
                               (requests.exceptions.SSLError(), "certificate is not valid"),
                               (requests.ConnectionError(), "No answer from https://lab.example")):
            self.assertIn(message, run("inforecon.py", "lab.example", web={"https://lab.example": error})[1])
        self.assertIn("ipinfo.io did not answer", run("inforecon.py", "lab.example", web=self.SITE)[1])
        self.assertIn("was not found", run("inforecon.py", "lab.example", web=self.SITE, address=None)[1])


class DiscoverSubdomains(unittest.TestCase):
    def test_passes_over_a_name_that_does_not_answer_in_time(self):
        here = os.getcwd()
        with tempfile.TemporaryDirectory() as folder:
            pathlib.Path(folder, "subdomains-1000.txt").write_text("slow\nnone\nwww\n")
            os.chdir(folder)
            try:
                out, end, limits = run("discover_subdomains.py", "lab.example",
                                       web={"http://slow.lab.example": requests.ReadTimeout(), "http://www.lab.example": {}})
            finally:
                os.chdir(here)
        self.assertIsNone(end)
        self.assertEqual(out.split(), ["Valid", "domain:", "http://www.lab.example"])
        self.assertEqual(limits, [5, 5, 5])

    def test_says_what_is_missing(self):
        here = os.getcwd()
        with tempfile.TemporaryDirectory() as folder:
            os.chdir(folder)
            try:
                self.assertIn("discover_subdomains.py <domain", run("discover_subdomains.py", web={})[1])
                self.assertIn("subdomains-1000.txt", run("discover_subdomains.py", "lab.example", web={})[1])
            finally:
                os.chdir(here)


if __name__ == "__main__":
    unittest.main(warnings="ignore")
