"""Consistency checks for the plugin files."""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
PREFIX = PLUGIN["name"] + ":"
SKILLS = {p.parent.name: p for p in (ROOT / "skills").glob("*/SKILL.md")}
AGENTS = {p.stem: p for p in (ROOT / "agents").glob("*.md")}
PERMISSIONS = json.loads((ROOT / "settings.permissions.json").read_text(encoding="utf-8"))["permissions"]
MARKDOWN = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts]


def text(path):
    return path.read_text(encoding="utf-8")


def frontmatter(path):
    return re.match(r"---\n(.*?\n)---\n", text(path), re.S)[1]


class WorkflowTest(unittest.TestCase):
    def test_plugin_has_agents_and_skills(self):
        self.assertTrue(AGENTS)
        self.assertTrue(SKILLS)

    def test_names_match_paths(self):
        for name, path in {**SKILLS, **AGENTS}.items():
            self.assertIn(f"name: {name}\n", frontmatter(path))

    def test_preloaded_skills_exist_and_can_be_preloaded(self):
        for path in AGENTS.values():
            for skill in re.findall(r"^  - (\S+)$", frontmatter(path), re.M):
                self.assertTrue(skill.startswith(PREFIX), skill)
                target = SKILLS[skill.removeprefix(PREFIX)]
                # Claude Code cannot preload skills with this flag.
                self.assertNotIn("disable-model-invocation", frontmatter(target))

    def test_references_with_prefix_exist(self):
        known = set(SKILLS) | set(AGENTS)
        for path in MARKDOWN:
            for name in re.findall(rf"\b{PREFIX}([a-z][a-z-]*)", text(path)):
                self.assertIn(name, known, path)

    def test_relative_links_exist(self):
        for path in MARKDOWN:
            for link in re.findall(r"\]\(([^)#]+)\)", text(path)):
                if not link.startswith("http"):
                    self.assertTrue((path.parent / link).exists(), f"{path}: {link}")

    def test_plugin_version_is_latest_changelog_version(self):
        latest = re.search(r"^## \[(\d[^\]]*)\]", text(ROOT / "CHANGELOG.md"), re.M)[1]
        self.assertEqual(latest, PLUGIN["version"])

    def test_always_loaded_instruction_stays_short(self):
        self.assertLess(len(text(ROOT / "AI_Instructions.md").splitlines()), 200)

    def test_german_files_use_swiss_spelling(self):
        for path in MARKDOWN:
            self.assertNotIn("\u00df", text(path), path)

    def test_command_rules_cover_bash_and_powershell(self):
        # Claude Code applies Bash(...) rules only to Bash.
        for kind, rules in PERMISSIONS.items():
            bash = {r.removeprefix("Bash") for r in rules if r.startswith("Bash(")}
            powershell = {r.removeprefix("PowerShell") for r in rules if r.startswith("PowerShell(")}
            self.assertEqual(bash, powershell, kind)

    def test_rules_with_two_wildcards_have_a_form_without_arguments(self):
        # A trailing " *" matches the bare command only if it is the only wildcard.
        for kind, rules in PERMISSIONS.items():
            for rule in rules:
                if rule.endswith(" *)") and rule.count("*") > 1:
                    self.assertIn(rule.removesuffix(" *)") + ")", rules, kind)


if __name__ == "__main__":
    unittest.main()
