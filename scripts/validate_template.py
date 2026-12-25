"""Validate the starter's documented file, config and skill contract."""
from pathlib import Path
import json
import re
import sys
import tomllib

ROOT = Path(__file__).resolve().parents[1]
SKILLS = {
    "architect", "implement-feature", "code-review", "security-audit",
    "e2e-testing", "database-review", "performance-audit",
    "release-manager", "portfolio-review",
}
REQUIRED = {
    "README.md", "LICENSE", "AGENTS.md", "PLANS.md", "Makefile",
    "CONTRIBUTING.md", "SECURITY.md", ".gitignore", ".editorconfig",
    ".env.example", ".codex/config.toml", ".codex/hooks.json",
    ".codex/hooks/session_start.py", ".codex/hooks/stop_check.py",
    ".github/workflows/ci.yml", ".github/pull_request_template.md",
    ".github/ISSUE_TEMPLATE/bug.md", ".github/ISSUE_TEMPLATE/feature.md",
    "docs/architecture.md", "docs/adr/template.md",
    "docs/adr/0001-stack-agnostic-template.md", "docs/integrations.md",
    "docs/quickstart.es.md", "docs/plans/README.md",
    "scripts/validate_template.py", "tests/test_validate_template.py",
    "tests/test_hooks.py",
}
IGNORED_DIRS = {".git", ".venv", "node_modules", "dist", "build", "target", "__pycache__", ".pytest_cache"}

def validate_skill(path: Path) -> list[str]:
    """The shipped skills use a deliberately simple YAML frontmatter subset."""
    errors: list[str] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        return [f"{path.name} in {path.parent.name}: missing frontmatter"]
    end = lines.index("---", 1)
    data = {}
    for line in lines[1:end]:
        if not line.strip():
            continue
        key, sep, value = line.partition(":")
        if not sep or key.strip() in data:
            errors.append(f"{path.parent.name}: invalid or duplicate metadata field")
            continue
        data[key.strip()] = value.strip().strip('"').strip("'")
    if data.get("name") != path.parent.name or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", data.get("name", "")):
        errors.append(f"{path.parent.name}: invalid name or directory mismatch")
    if not data.get("description"):
        errors.append(f"{path.parent.name}: missing description")
    if not any(line.strip() for line in lines[end + 1:]):
        errors.append(f"{path.parent.name}: missing instructions")
    return errors

def validate(root: Path) -> list[str]:
    errors: list[str] = []
    for rel in sorted(REQUIRED):
        if not (root / rel).is_file():
            errors.append(f"Missing file: {rel}")

    skill_root = root / ".agents" / "skills"
    for name in sorted(SKILLS):
        if not (skill_root / name / "SKILL.md").is_file():
            errors.append(f"Missing skill: {name}")
    if skill_root.is_dir():
        for path in sorted(skill_root.glob("*/SKILL.md")):
            try:
                errors.extend(validate_skill(path))
            except (OSError, UnicodeError) as exc:
                errors.append(f"Cannot read skill {path.parent.name}: {type(exc).__name__}")

    try:
        with (root / ".codex/config.toml").open("rb") as file:
            config = tomllib.load(file)
        if config.get("sandbox_mode") != "workspace-write":
            errors.append("Unexpected sandbox_mode for template")
        if config.get("approval_policy") != "on-request":
            errors.append("Unexpected approval_policy for template")
        if config.get("sandbox_workspace_write", {}).get("network_access") is not False:
            errors.append("Network must be disabled by default")
    except (OSError, tomllib.TOMLDecodeError, AttributeError) as exc:
        errors.append(f"Invalid config.toml: {type(exc).__name__}")

    try:
        hooks = json.loads((root / ".codex/hooks.json").read_text(encoding="utf-8"))
        for event in ("SessionStart", "Stop"):
            groups = hooks["hooks"][event]
            if not isinstance(groups, list) or not groups:
                raise ValueError(f"Missing {event} handler")
            for group in groups:
                for handler in group["hooks"]:
                    command = handler.get("command", "")
                    if handler.get("type") != "command" or not command:
                        errors.append(f"Invalid {event} handler")
                    refs = re.findall(r"\.codex/hooks/[a-z_]+\.py", command)
                    if len(refs) != 1 or not (root / refs[0]).is_file():
                        errors.append(f"{event}: hook must reference an existing local script")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        errors.append(f"Invalid hooks.json: {type(exc).__name__}")

    # Filename heuristic only: no content scanning, no secret values printed.
    for path in root.rglob("*"):
        rel = path.relative_to(root)
        if any(part in IGNORED_DIRS for part in rel.parts) or not path.is_file():
            continue
        name = path.name.lower()
        if (name == ".env" or (name.startswith(".env.") and name != ".env.example")
                or path.suffix.lower() in {".pem", ".key", ".p12", ".pfx"}):
            errors.append(f"Potential secret file: {rel.as_posix()}")
    return errors

def main() -> int:
    errors = validate(ROOT)
    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors), file=sys.stderr)
        return 1
    print(f"Template validation passed ({len(SKILLS)} required skills).")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
