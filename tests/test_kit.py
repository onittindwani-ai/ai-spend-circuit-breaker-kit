"""Tests that the kit keeps the promises in its README, and that the validator
really catches a broken copy (negative controls)."""
from __future__ import annotations

import csv
import glob
import json
import os
import re
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import validate_kit as vk  # noqa: E402


def copy_kit(dest):
    target = os.path.join(dest, "kit")
    shutil.copytree(ROOT, target, ignore=shutil.ignore_patterns(".git", "__pycache__"))
    return target


class RealKitTests(unittest.TestCase):
    def test_validator_passes_on_the_real_kit(self):
        errors, warnings, info = vk.validate(ROOT)
        self.assertEqual(errors, [])
        self.assertEqual((info["checks"], info["limit_templates"], info["playbooks"]), (12, 8, 1))

    def test_counts_by_glob(self):
        self.assertEqual(len(glob.glob(os.path.join(ROOT, "checks", "[0-9][0-9]-*.md"))), 12)
        self.assertEqual(len(os.listdir(os.path.join(ROOT, "checks"))), 12)
        self.assertEqual(len(glob.glob(os.path.join(ROOT, "limit-templates", "[0-9][0-9]-*.md"))), 8)
        self.assertEqual(len(os.listdir(os.path.join(ROOT, "limit-templates"))), 8)
        self.assertEqual(len(os.listdir(os.path.join(ROOT, "playbook"))), 1)

    def test_contents_lists_every_counted_file(self):
        with open(os.path.join(ROOT, "CONTENTS.md"), encoding="utf-8") as handle:
            contents = handle.read()
        for folder in ("checks", "limit-templates"):
            for name in os.listdir(os.path.join(ROOT, folder)):
                self.assertIn("%s/%s" % (folder, name), contents)
        self.assertIn("playbook/key-rotation-playbook.md", contents)

    def test_readme_numbers_match(self):
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as handle:
            readme = handle.read()
        self.assertIn("12 lockdown checks, 8 limit templates and a key rotation playbook", readme)

    def test_sources_have_urls_and_the_date(self):
        with open(os.path.join(ROOT, "docs", "SOURCES.md"), encoding="utf-8") as handle:
            text = handle.read()
        rows = re.findall(r"^\| (S\d\d) \| .*https://[^\s|]+", text, re.M)
        self.assertEqual(len(rows), 22)
        self.assertIn("2026-11-30", text)

    def test_every_check_has_a_last_verified_date(self):
        for path in glob.glob(os.path.join(ROOT, "checks", "*.md")) + glob.glob(os.path.join(ROOT, "limit-templates", "*.md")):
            with open(path, encoding="utf-8") as handle:
                self.assertIn("Last verified: 2026-11-30", handle.read(), path)

    def test_the_reels_three_checks_exist_with_their_exact_screen_names(self):
        def text(name):
            with open(os.path.join(ROOT, "checks", name), encoding="utf-8") as handle:
                return handle.read()
        one = text("01-turn-on-the-hard-stops-openai-and-anthropic.md")
        self.assertIn("Enforce a hard limit", one)
        self.assertIn("Monthly spend limit", one)
        self.assertIn("Spend alerts do not enforce a cap", one)
        two = text("02-give-every-app-its-own-project-key-and-limit.md")
        self.assertIn("single workspace", two)
        three = text("03-create-a-spend-cap-enforcement-budget-on-google-gemini.md")
        self.assertIn("Spend cap enforcement", three)
        self.assertIn("generativelanguage.googleapis.com", three)

    def test_aws_policy_files_are_valid_json_and_deny_inference(self):
        with open(os.path.join(ROOT, "templates", "aws-bedrock-deny-policy.json")) as handle:
            policy = json.load(handle)
        statement = policy["Statement"][0]
        self.assertEqual(statement["Effect"], "Deny")
        for action in ("bedrock:InvokeModel", "bedrock:InvokeModelWithResponseStream", "bedrock:Converse", "bedrock:ConverseStream"):
            self.assertIn(action, statement["Action"])
        with open(os.path.join(ROOT, "templates", "aws-bedrock-deny-bearer-token.json")) as handle:
            token_policy = json.load(handle)
        self.assertIn("bedrock:CallWithBearerToken", token_policy["Statement"][0]["Action"])

    def test_template_json_matches_the_json_shown_in_the_limit_template(self):
        with open(os.path.join(ROOT, "limit-templates", "04-aws-budgets-action-for-bedrock.md"), encoding="utf-8") as handle:
            md = handle.read()
        blocks = re.findall(r"```json\n(.*?)```", md, re.S)
        self.assertEqual(len(blocks), 2)
        with open(os.path.join(ROOT, "templates", "aws-bedrock-deny-policy.json")) as handle:
            self.assertEqual(json.loads(blocks[0]), json.load(handle))
        with open(os.path.join(ROOT, "templates", "aws-bedrock-deny-bearer-token.json")) as handle:
            self.assertEqual(json.loads(blocks[1]), json.load(handle))

    def test_key_register_template_is_valid_csv(self):
        with open(os.path.join(ROOT, "templates", "key-register.csv"), newline="") as handle:
            rows = list(csv.reader(handle))
        width = len(rows[0])
        self.assertIn("monthly_limit_usd", rows[0])
        for row in rows:
            self.assertEqual(len(row), width)

    def test_python_files_have_no_python_310_syntax(self):
        # The README claims Python 3.9 or newer.
        paths = glob.glob(os.path.join(ROOT, "tools", "*.py")) + glob.glob(os.path.join(ROOT, "tests", "*.py"))
        for path in paths:
            if os.path.basename(path) == "__init__.py":
                continue
            with open(path, encoding="utf-8") as handle:
                source = handle.read()
            self.assertNotRegex(source, r"^\s*match\s+\w+:\s*$", path)
            self.assertIn("from __future__ import annotations", source, path)


class NegativeControlTests(unittest.TestCase):
    """Break a copy of the kit on purpose. The validator must notice."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.kit = copy_kit(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def errors(self):
        return vk.validate(self.kit)[0]

    def test_copy_is_clean(self):
        self.assertEqual(self.errors(), [])

    def test_missing_check_is_caught(self):
        os.remove(os.path.join(self.kit, "checks", "12-set-an-azure-budget-for-azure-openai-and-know-it-only-alerts.md"))
        self.assertTrue(any("expected 12" in e for e in self.errors()))

    def test_stray_readme_in_checks_changes_the_count_and_is_caught(self):
        with open(os.path.join(self.kit, "checks", "README.md"), "w") as handle:
            handle.write("# index\n")
        self.assertTrue(any("unexpected files" in e for e in self.errors()))

    def test_extra_template_is_caught(self):
        with open(os.path.join(self.kit, "limit-templates", "09-extra.md"), "w") as handle:
            handle.write("# extra\n")
        self.assertTrue(any("expected 8" in e for e in self.errors()))

    def test_long_dash_is_caught(self):
        path = os.path.join(self.kit, "docs", "00-START-HERE.md")
        with open(path, "a", encoding="utf-8") as handle:
            handle.write("\nA pause %s like this.\n" % chr(0x2014))
        self.assertTrue(any("long dash" in e for e in self.errors()))

    def test_private_path_and_link_are_caught(self):
        path = os.path.join(self.kit, "docs", "04-HONEST-LIMITS.md")
        with open(path, "a", encoding="utf-8") as handle:
            handle.write("\nsee " + "/Us" + "ers/someone/file and https://drive.goo" + "gle.com/x\n")
        errors = self.errors()
        self.assertTrue(any("forbidden text" in e for e in errors))

    def test_email_is_caught(self):
        path = os.path.join(self.kit, "README.md")
        with open(path, "a", encoding="utf-8") as handle:
            handle.write("\nwrite to someone" + "@" + "example.com\n")
        self.assertTrue(any("email" in e for e in self.errors()))

    def test_unknown_source_id_is_caught(self):
        path = os.path.join(self.kit, "checks", "01-turn-on-the-hard-stops-openai-and-anthropic.md")
        with open(path, "a", encoding="utf-8") as handle:
            handle.write("\n- S99 made up source.\n")
        self.assertTrue(any("S99" in e for e in self.errors()))

    def test_missing_section_is_caught(self):
        path = os.path.join(self.kit, "checks", "04-find-every-ai-key-in-your-code-and-tools.md")
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text.replace("## How you know it passed", "## Passed"))
        self.assertTrue(any("How you know it passed" in e for e in self.errors()))

    def test_real_looking_key_outside_sample_data_is_caught(self):
        path = os.path.join(self.kit, "docs", "01-HOW-TO-USE-WITH-CLAUDE-OR-CODEX.md")
        with open(path, "a", encoding="utf-8") as handle:
            handle.write("\nkey: " + "sk-ant-api0" + "3-" + "Z" * 40 + "\n")
        self.assertTrue(any("key-like value" in e for e in self.errors()))

    def test_wrong_github_link_is_caught(self):
        path = os.path.join(self.kit, "README.md")
        with open(path, "a", encoding="utf-8") as handle:
            handle.write("\nhttps://github" + ".com/onittindwani-ai/ai-spend-circuit-breaker-kit/releases/" + "latest\n")
        self.assertTrue(any("repo home page" in e for e in self.errors()))

    def test_readme_number_change_is_caught(self):
        path = os.path.join(self.kit, "README.md")
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text.replace("12 lockdown checks", "15 lockdown checks"))
        self.assertTrue(any("12 lockdown checks" in e for e in self.errors()))


if __name__ == "__main__":
    unittest.main()
