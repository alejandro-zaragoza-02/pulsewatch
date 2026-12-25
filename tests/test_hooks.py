import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("stop_check", ROOT / ".codex/hooks/stop_check.py")
STOP = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(STOP)

class HookTests(unittest.TestCase):
    def test_session_start_returns_context(self):
        completed = subprocess.run(
            [sys.executable, str(ROOT / ".codex/hooks/session_start.py")],
            check=True, capture_output=True, text=True,
        )
        output = json.loads(completed.stdout)
        self.assertEqual(output["hookSpecificOutput"]["hookEventName"], "SessionStart")
        self.assertIn("AGENTS.md", output["hookSpecificOutput"]["additionalContext"])

    @patch.object(STOP.subprocess, "run")
    def test_stop_success(self, run):
        run.return_value = subprocess.CompletedProcess("git", 0)
        self.assertEqual(STOP.check_diff(), {})
        self.assertEqual(run.call_count, 2)

    @patch.object(STOP.subprocess, "run")
    def test_stop_advises_on_failure(self, run):
        run.return_value = subprocess.CompletedProcess("git", 2)
        self.assertIn("systemMessage", STOP.check_diff())

    @patch.object(STOP.subprocess, "run", side_effect=OSError)
    def test_stop_handles_missing_git(self, _run):
        self.assertIn("could not run", STOP.check_diff()["systemMessage"])

if __name__ == "__main__":
    unittest.main()
