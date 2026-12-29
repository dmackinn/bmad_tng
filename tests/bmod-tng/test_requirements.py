"""Tests that the crew only relies on BMad skills that exist.

Run from the repository root:  python3 -m unittest discover -s tests/bmod-tng

Set BMAD_METHOD_ROOT to a BMAD-METHOD checkout to also check the requirements, and render the
borrowed workflows, against that version of BMad.
"""

import os
import re
import subprocess
import tempfile
import tomllib
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[2] / "src" / "skills"
MANIFEST = tomllib.loads((SKILLS / "bmod-tng" / "bmod.toml").read_text())["bmod"]
REQUIRED = {entry["skill"]: entry for entry in MANIFEST["required_skills"]}
UPSTREAM = os.environ.get("BMAD_METHOD_ROOT")

# Officer -> the BMad skill whose workflow they run as themselves, and their overrides for it.
BORROWED = {
    "picard": ("bmad-agent-po", "ticket-workflow.toml"),
    "riker": ("bmad-agent-po", "ticket-workflow.toml"),
    "data": ("bmad-agent-dev", "dev-workflow.toml"),
    "wesley": ("bmad-agent-dev", "dev-workflow.toml"),
    "crusher": ("bmad-agent-dev", "dev-workflow.toml"),
    "worf": ("bmad-agent-dev", "dev-workflow.toml"),
}
GONE = ("bmad-build", "bmad-qa-generate-e2e-tests")


class RequirementsTest(unittest.TestCase):
    def test_menus_name_only_required_skills(self):
        for path in SKILLS.glob("*/customize.toml"):
            for item in tomllib.loads(path.read_text())["agent"].get("menu", []):
                # A template owner (`bmad-agent-pm`) is a label, not a skill the item runs.
                named = {item["skill"]} if "skill" in item else set(re.findall(r"bmad-[a-z0-9-]+", item["prompt"]))
                named = {name for name in named if not name.startswith("bmad-agent-")}
                with self.subTest(officer=path.parent.name, item=item["code"]):
                    self.assertLessEqual(named, set(REQUIRED))

    def test_no_skill_file_names_a_retired_or_deprecated_skill(self):
        for path in SKILLS.rglob("*"):
            if path.suffix in (".md", ".toml"):
                for name in GONE:
                    with self.subTest(file=str(path.relative_to(SKILLS)), skill=name):
                        self.assertNotIn(name, path.read_text())

    def test_borrowed_workflows_are_required_and_have_their_overrides(self):
        for officer, (skill, overrides) in BORROWED.items():
            folder = SKILLS / f"bmad-agent-tng-{officer}"
            with self.subTest(officer=officer):
                self.assertIn(skill, REQUIRED)
                self.assertTrue((folder / "assets" / overrides).is_file())
                self.assertIn(f'--overrides "{{skill-root}}/assets/{overrides}"', (folder / "SKILL.md").read_text())


@unittest.skipUnless(UPSTREAM, "set BMAD_METHOD_ROOT to a BMAD-METHOD checkout")
class UpstreamTest(unittest.TestCase):
    def folder(self, skill):
        module = REQUIRED[skill]["source"].split("BMAD-METHOD/", 1)[1]
        return Path(UPSTREAM).resolve() / module / skill

    def test_required_skills_exist(self):
        for skill in REQUIRED:
            with self.subTest(skill=skill):
                self.assertTrue((self.folder(skill) / "SKILL.md").is_file())

    def test_borrowed_workflows_render(self):
        with tempfile.TemporaryDirectory() as tmp:
            bmad = Path(tmp) / "_bmad"
            bmad.mkdir()
            (bmad / "config.toml").write_text('[core]\noutput_folder = "{project-root}/_bmad-output"\n')
            for officer, (skill, overrides) in BORROWED.items():
                modes = ["agent.icon=x"]
                if skill == "bmad-agent-dev":
                    modes.append("workflow.interactive=false")
                for mode in modes:
                    with self.subTest(officer=officer, mode=mode):
                        result = subprocess.run(
                            [
                                "uv", "run", "--no-cache", str(self.folder("bmad") / "scripts" / "render_skill.py"),
                                "--project-root", tmp, "--skill", str(self.folder(skill)), "--require-version", "2",
                                "--overrides", str(SKILLS / f"bmad-agent-tng-{officer}" / "assets" / overrides),
                                "--set", mode,
                            ],
                            capture_output=True,
                            text=True,
                        )
                        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                        self.assertIn(f"You are {officer.capitalize()}, not", result.stdout)


if __name__ == "__main__":
    unittest.main()
