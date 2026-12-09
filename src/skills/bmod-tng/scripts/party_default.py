#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Make the TNG crew party mode's default room, once per project.

Party mode reads `default_party` only from `_bmad/custom/bmad-party-mode.toml`
(team) and `bmad-party-mode.user.toml` (personal). When neither sets it, this
adds `default_party = "tng-crew"` to the team file. When either already sets
it, to any value including "", nothing changes: that is the user's choice, and
`default_party = ""` is how they turn the crew room off. In a linked git
worktree, the personal file falls back to the main checkout's, as BMad's own
resolver does.

The files are read directly rather than through resolve_customization.py,
because the merged value cannot tell a user's explicit `default_party = ""`
from the shipped default.

Prints one JSON object: {"status": "set" | "kept" | "skipped", "file": ..., ...}.

Usage:
  uv run party_default.py --project-root <folder holding _bmad/>
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import tomllib
from pathlib import Path

sys.dont_write_bytecode = True

GROUP = "tng-crew"
TEAM_FILE = "bmad-party-mode.toml"
USER_FILE = "bmad-party-mode.user.toml"
HEADER = re.compile(r"^\s*\[\s*workflow\s*\]\s*(#.*)?$")
NEW_FILE = (
    "# Set by the tng module: the TNG crew is party mode's default room.\n"
    '# Set default_party = "" to bring back every installed agent.\n'
    "[workflow]\n"
    f'default_party = "{GROUP}"\n'
)


def configured(path: Path) -> tuple[bool, object]:
    """(True, value) when the file sets workflow.default_party; raises on unreadable TOML."""
    if not path.is_file():
        return False, None
    data = tomllib.loads(path.read_text(encoding="utf-8-sig"))
    workflow = data.get("workflow")
    if isinstance(workflow, dict) and "default_party" in workflow:
        return True, workflow["default_party"]
    return False, None


def with_default(text: str) -> str:
    """The team file's text with default_party added to its [workflow] table."""
    line = f'default_party = "{GROUP}"'
    lines = text.splitlines(keepends=True)
    for index, current in enumerate(lines):
        if HEADER.match(current):
            lines.insert(index + 1, line + "\n")
            return "".join(lines)
    if text and not text.endswith("\n"):
        text += "\n"
    return f"{text}\n[workflow]\n{line}\n" if text else NEW_FILE


def personal_file(project_root: Path, custom: Path) -> Path:
    """The personal override BMad reads: the local one, else a linked worktree's main-checkout copy."""
    local = custom / USER_FILE
    if local.exists():
        return local
    scripts = project_root / "_bmad" / "scripts"
    if str(scripts) not in sys.path:
        sys.path.insert(0, str(scripts))
    try:
        from config_utils import worktree_fallback_custom_file_path
    except Exception:
        return local
    try:
        return worktree_fallback_custom_file_path(project_root, USER_FILE) or local
    except Exception:
        return local


def run(project_root: Path) -> dict[str, object]:
    custom = project_root / "_bmad" / "custom"
    team, user = custom / TEAM_FILE, personal_file(project_root, custom)
    for path in (user, team):
        try:
            found, value = configured(path)
        except (OSError, UnicodeError, tomllib.TOMLDecodeError) as error:
            return {"status": "skipped", "file": str(path), "reason": f"cannot read: {error}"}
        if found:
            return {"status": "kept", "file": str(path), "default_party": value}
    if not (project_root / "_bmad").is_dir():
        return {"status": "skipped", "file": str(team), "reason": "no _bmad folder: BMad is not set up here"}
    original = team.read_text(encoding="utf-8-sig") if team.is_file() else ""
    updated = with_default(original)
    try:
        parsed = tomllib.loads(updated)
    except tomllib.TOMLDecodeError as error:
        return {"status": "skipped", "file": str(team), "reason": f"would not be valid TOML: {error}"}
    if parsed.get("workflow", {}).get("default_party") != GROUP:
        return {"status": "skipped", "file": str(team), "reason": "workflow table is not a plain [workflow] header"}
    custom.mkdir(parents=True, exist_ok=True)
    team.write_text(updated, encoding="utf-8")
    return {"status": "set", "file": str(team), "default_party": GROUP}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--project-root", type=Path, required=True)
    args = parser.parse_args(argv)
    print(json.dumps(run(args.project_root.resolve())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
