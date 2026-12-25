import json
from pathlib import Path
import shutil
import tempfile
import unittest

from scripts.validate_template import ROOT, REQUIRED, SKILLS, validate, validate_skill

class TemplateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "template"
        # Copy only the documented contract. This works even when the
        # environment puts temporary directories inside the repository.
        fixture_files = REQUIRED | {f".agents/skills/{name}/SKILL.md" for name in SKILLS}
        for rel in fixture_files:
            destination = self.root / rel
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / rel, destination)

    def test_valid_template(self):
        self.assertEqual(validate(self.root), [])

    def test_missing_required_file(self):
        (self.root / "AGENTS.md").unlink()
        self.assertIn("Missing file: AGENTS.md", validate(self.root))

    def test_skill_name_mismatch(self):
        skill = self.root / ".agents/skills/architect/SKILL.md"
        skill.write_text("---\nname: incorrect\ndescription: Test\n---\n\nReview.\n", encoding="utf-8")
        self.assertTrue(any("invalid name" in error for error in validate_skill(skill)))

    def test_missing_skill_description(self):
        skill = self.root / ".agents/skills/architect/SKILL.md"
        skill.write_text("---\nname: architect\n---\nReview.\n", encoding="utf-8")
        self.assertTrue(any("missing description" in error for error in validate_skill(skill)))

    def test_disallowed_network_default(self):
        config = self.root / ".codex/config.toml"
        config.write_text(config.read_text().replace("network_access = false", "network_access = true"))
        self.assertIn("Network must be disabled by default", validate(self.root))

    def test_invalid_hook_reference(self):
        path = self.root / ".codex/hooks.json"
        config = json.loads(path.read_text())
        config["hooks"]["Stop"][0]["hooks"][0]["command"] = "python3 .codex/hooks/missing.py"
        path.write_text(json.dumps(config))
        self.assertTrue(any("Stop: hook" in error for error in validate(self.root)))

    def test_flags_potential_secret_filename(self):
        (self.root / ".env.local").write_text("EXAMPLE=placeholder\n")
        self.assertIn("Potential secret file: .env.local", validate(self.root))

if __name__ == "__main__":
    unittest.main()
