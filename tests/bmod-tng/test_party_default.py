"""Tests for src/skills/bmod-tng/scripts/party_default.py.

Run from the repository root:  python3 -m unittest discover -s tests/bmod-tng
"""

import importlib.util
import json
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

sys.dont_write_bytecode = True

SCRIPT = Path(__file__).resolve().parents[2] / "src" / "skills" / "bmod-tng" / "scripts" / "party_default.py"
spec = importlib.util.spec_from_file_location("party_default", SCRIPT)
party_default = importlib.util.module_from_spec(spec)
spec.loader.exec_module(party_default)


class PartyDefaultTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        (self.root / "_bmad").mkdir()
        self.custom = self.root / "_bmad" / "custom"
        self.team = self.custom / "bmad-party-mode.toml"
        self.user = self.custom / "bmad-party-mode.user.toml"

    def tearDown(self):
        self._tmp.cleanup()

    def default_in(self, path):
        return tomllib.loads(path.read_text())["workflow"]["default_party"]

    def test_creates_team_file_when_nothing_is_set(self):
        result = party_default.run(self.root)
        self.assertEqual(result["status"], "set")
        self.assertEqual(self.default_in(self.team), "tng-crew")

    def test_second_run_keeps_what_the_first_set(self):
        party_default.run(self.root)
        before = self.team.read_text()
        result = party_default.run(self.root)
        self.assertEqual(result["status"], "kept")
        self.assertEqual(self.team.read_text(), before)

    def test_adds_key_under_existing_workflow_table(self):
        self.custom.mkdir()
        self.team.write_text('# team\n[workflow]\nparty_mode = "subagent"\n\n[[workflow.party_groups]]\nid = "x"\nname = "X"\n')
        result = party_default.run(self.root)
        self.assertEqual(result["status"], "set")
        data = tomllib.loads(self.team.read_text())
        self.assertEqual(data["workflow"]["default_party"], "tng-crew")
        self.assertEqual(data["workflow"]["party_mode"], "subagent")
        self.assertEqual(data["workflow"]["party_groups"][0]["id"], "x")

    def test_appends_workflow_table_to_file_without_one(self):
        self.custom.mkdir()
        self.team.write_text('[[workflow.party_members]]\ncode = "vex"\nname = "Vex"')
        result = party_default.run(self.root)
        self.assertEqual(result["status"], "set")
        data = tomllib.loads(self.team.read_text())
        self.assertEqual(data["workflow"]["default_party"], "tng-crew")
        self.assertEqual(data["workflow"]["party_members"][0]["code"], "vex")

    def test_respects_an_explicit_empty_choice_in_the_team_file(self):
        self.custom.mkdir()
        self.team.write_text('[workflow]\ndefault_party = ""\n')
        result = party_default.run(self.root)
        self.assertEqual(result["status"], "kept")
        self.assertEqual(self.default_in(self.team), "")

    def test_respects_a_personal_choice_and_leaves_team_file_alone(self):
        self.custom.mkdir()
        self.user.write_text('[workflow]\ndefault_party = "code-review-crew"\n')
        result = party_default.run(self.root)
        self.assertEqual(result, {"status": "kept", "file": str(self.user), "default_party": "code-review-crew"})
        self.assertFalse(self.team.exists())

    def test_never_writes_invalid_toml(self):
        self.custom.mkdir()
        original = 'workflow.party_mode = "session"\n'
        self.team.write_text(original)
        result = party_default.run(self.root)
        self.assertEqual(result["status"], "skipped")
        self.assertEqual(self.team.read_text(), original)

    def test_skips_unreadable_toml_without_touching_it(self):
        self.custom.mkdir()
        self.team.write_text("[workflow\n")
        result = party_default.run(self.root)
        self.assertEqual(result["status"], "skipped")
        self.assertEqual(self.team.read_text(), "[workflow\n")

    def test_skips_when_bmad_is_not_set_up(self):
        (self.root / "_bmad").rmdir()
        result = party_default.run(self.root)
        self.assertEqual(result["status"], "skipped")
        self.assertFalse(self.custom.exists())

    def test_reads_a_linked_worktrees_personal_file_from_the_main_checkout(self):
        main = self.root / "main"
        (main / "_bmad" / "custom").mkdir(parents=True)
        (main / "_bmad" / "custom" / "bmad-party-mode.user.toml").write_text('[workflow]\ndefault_party = ""\n')
        worktree = self.root / "wt"
        (worktree / "_bmad" / "scripts").mkdir(parents=True)
        (worktree / "_bmad" / "scripts" / "config_utils.py").write_text(
            "from pathlib import Path\n"
            "def worktree_fallback_custom_file_path(project_root, filename):\n"
            f"    return Path({str(main)!r}) / '_bmad' / 'custom' / filename\n"
        )
        result = party_default.run(worktree)
        self.assertEqual(result["status"], "kept")
        self.assertEqual(result["default_party"], "")
        self.assertFalse((worktree / "_bmad" / "custom" / "bmad-party-mode.toml").exists())
        sys.modules.pop("config_utils", None)
        sys.path.remove(str(worktree / "_bmad" / "scripts"))

    def test_cli_prints_one_json_object(self):
        out = subprocess.run(
            [sys.executable, str(SCRIPT), "--project-root", str(self.root)],
            capture_output=True, text=True, check=True,
        ).stdout
        self.assertEqual(json.loads(out)["status"], "set")


if __name__ == "__main__":
    unittest.main()
