"""Tests for tools/scan_for_ai_keys.py. Full pattern fixtures are built at run
time in a temporary folder, so no real looking key is stored in the repository."""
from __future__ import annotations

import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import scan_for_ai_keys as scan  # noqa: E402

# Pieces joined at run time so the source does not hold a whole key shaped value.
ANTHROPIC_KEY = "sk-ant-api0" + "3-" + "A" * 40
OPENROUTER_KEY = "sk-or-v" + "1-" + "b" * 32
GOOGLE_GUESS = "AI" + "za" + "C" * 35
GROQ_GUESS = "gs" + "k_" + "D" * 24
AWS_GUESS = "AK" + "IA" + "E" * 16


class MaskTests(unittest.TestCase):
    def test_mask_shows_start_and_length_only(self):
        masked = scan.mask(ANTHROPIC_KEY)
        self.assertIn("length %d" % len(ANTHROPIC_KEY), masked)
        self.assertNotIn(ANTHROPIC_KEY, masked)
        self.assertNotIn(ANTHROPIC_KEY[-6:], masked)

    def test_mask_short_value(self):
        self.assertTrue(scan.mask("abcdefgh").startswith("ab"))


class ScanTextTests(unittest.TestCase):
    def kinds(self, text):
        return [(f["kind"], f["vendor"]) for f in scan.scan_text(text)]

    def test_documented_prefix_anthropic(self):
        found = scan.scan_text("x = '%s'" % ANTHROPIC_KEY)
        self.assertEqual(found[0]["kind"], "prefix-documented")
        self.assertEqual(found[0]["vendor"], "anthropic")

    def test_documented_prefix_openrouter(self):
        found = scan.scan_text("key: %s" % OPENROUTER_KEY)
        self.assertEqual(found[0]["kind"], "prefix-documented")
        self.assertEqual(found[0]["vendor"], "openrouter")

    def test_guess_prefixes_are_labelled_as_guesses(self):
        for value, vendor in ((GOOGLE_GUESS, "google"), (GROQ_GUESS, "groq"), (AWS_GUESS, "aws")):
            found = scan.scan_text("v = %s" % value)
            self.assertEqual(found[0]["kind"], "prefix-guess", vendor)
            self.assertEqual(found[0]["vendor"], vendor)

    def test_name_with_literal_value_is_found(self):
        found = scan.scan_text('OPENAI_API_KEY = "somevaluehere123"')
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0]["kind"], "name")
        self.assertEqual(found[0]["vendor"], "convention-name")

    def test_documented_names(self):
        for name in ("ANTHROPIC_API_KEY", "AWS_BEARER_TOKEN_BEDROCK"):
            found = scan.scan_text("%s=abcdefgh12345" % name)
            self.assertEqual(found[0]["vendor"], "documented-name", name)

    def test_name_and_prefix_on_one_value_give_one_finding(self):
        found = scan.scan_text("ANTHROPIC_API_KEY=%s" % ANTHROPIC_KEY)
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0]["kind"], "prefix-documented")
        self.assertEqual(found[0]["name"], "ANTHROPIC_API_KEY")

    def test_placeholders_and_environment_reads_are_ignored(self):
        quiet = [
            "OPENAI_API_KEY=your_key_here",
            "ANTHROPIC_API_KEY=",
            "GEMINI_API_KEY=${GEMINI_API_KEY}",
            "OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')",
            "const k = process.env.ANTHROPIC_API_KEY;",
            "GROQ_API_KEY=<paste here>",
            "MISTRAL_API_KEY=xxxxxxxxxx",
            "OPENAI_API_KEY: null",
        ]
        for line in quiet:
            self.assertEqual(scan.scan_text(line), [], line)

    def test_unrelated_names_are_ignored(self):
        self.assertEqual(scan.scan_text("token: d41d8cd98f00b204e9800998ecf8427e"), [])
        self.assertEqual(scan.scan_text("api_key = 'abcdefghijkl'"), [])

    def test_json_style_name(self):
        found = scan.scan_text('{"groq_api_key": "abcd1234efgh"}')
        self.assertEqual(found[0]["kind"], "name")

    def test_line_numbers(self):
        found = scan.scan_text("one\ntwo\nOPENAI_API_KEY=abcd1234efgh\n")
        self.assertEqual(found[0]["line"], 3)

    def test_findings_never_hold_the_full_value(self):
        text = "ANTHROPIC_API_KEY=%s\nx=%s\ny=%s" % (ANTHROPIC_KEY, GOOGLE_GUESS, GROQ_GUESS)
        blob = json.dumps(scan.scan_text(text))
        for secret in (ANTHROPIC_KEY, GOOGLE_GUESS, GROQ_GUESS):
            self.assertNotIn(secret, blob)
            self.assertNotIn(secret[8:], blob)


class ScanPathsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, rel, data, mode="w"):
        path = os.path.join(self.dir, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, mode) as handle:
            handle.write(data)
        return path

    def test_finds_in_nested_files_including_dotfiles(self):
        self.write("a/b/.env", "OPENAI_API_KEY=%s\n" % ("sk-" + "F" * 30))
        findings, scanned, skipped = scan.scan_paths([self.dir])
        self.assertEqual(len(findings), 1)
        self.assertEqual(scanned, 1)

    def test_skips_git_node_modules_binary_and_big_files(self):
        self.write(".git/config", "OPENAI_API_KEY=abcdefgh12345\n")
        self.write("node_modules/x/y.js", "OPENAI_API_KEY=abcdefgh12345\n")
        self.write("bin.dat", b"\x00\x01OPENAI_API_KEY=abcdefgh12345", mode="wb")
        self.write("big.txt", "OPENAI_API_KEY=abcdefgh12345\n" + "x" * 5000)
        findings, scanned, skipped = scan.scan_paths([self.dir], max_bytes=1000)
        self.assertEqual(findings, [])
        self.assertGreaterEqual(skipped, 2)

    def test_single_file_path(self):
        path = self.write("one.txt", "GEMINI_API_KEY=abcdefgh12345\n")
        findings, scanned, _ = scan.scan_paths([path])
        self.assertEqual((len(findings), scanned), (1, 1))


class CommandLineTests(unittest.TestCase):
    def run_main(self, args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = scan.main(args)
        return code, buf.getvalue()

    def test_missing_path_returns_2(self):
        err = io.StringIO()
        old = sys.stderr
        sys.stderr = err
        try:
            code, _ = self.run_main(["/no/such/folder/anywhere"])
        finally:
            sys.stderr = old
        self.assertEqual(code, 2)

    def test_fail_on_find_and_clean_scan(self):
        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp, "a.env"), "w") as handle:
                handle.write("OPENAI_API_KEY=abcdefgh12345\n")
            code, out = self.run_main([tmp, "--fail-on-find"])
            self.assertEqual(code, 1)
            self.assertIn("found 1", out)
            code, _ = self.run_main([tmp])
            self.assertEqual(code, 0)
        with tempfile.TemporaryDirectory() as clean:
            with open(os.path.join(clean, "a.txt"), "w") as handle:
                handle.write("nothing here\n")
            code, out = self.run_main([clean, "--fail-on-find"])
            self.assertEqual(code, 0)
            self.assertIn("does not prove you are safe", out)

    def test_json_output_has_no_full_values(self):
        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp, "a.txt"), "w") as handle:
                handle.write("ANTHROPIC_API_KEY=%s\n" % ANTHROPIC_KEY)
            code, out = self.run_main([tmp, "--json"])
            data = json.loads(out)
            self.assertEqual(len(data["findings"]), 1)
            self.assertNotIn(ANTHROPIC_KEY, out)


class SampleProjectTests(unittest.TestCase):
    def test_sample_project_gives_the_documented_result(self):
        findings, scanned, _ = scan.scan_paths([os.path.join(ROOT, "sample-data", "sample-project")])
        self.assertEqual(scanned, 7)
        self.assertEqual(len(findings), 7)
        files = sorted(os.path.basename(f["path"]) for f in findings)
        self.assertEqual(files.count(".env"), 2)
        self.assertNotIn(".env.example", files)
        self.assertNotIn("lead-flow.json:3", [os.path.basename(f["path"]) + ":%s" % f["line"] for f in findings])

    def test_safe_files_stay_quiet(self):
        findings, _, _ = scan.scan_paths([os.path.join(ROOT, "sample-data", "sample-project", "config", ".env.example")])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
