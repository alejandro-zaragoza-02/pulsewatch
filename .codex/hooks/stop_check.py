import json
import subprocess

def check_diff():
    for args in (["git", "diff", "--check"], ["git", "diff", "--cached", "--check"]):
        try:
            result = subprocess.run(args, capture_output=True, text=True, timeout=5, check=False)
        except (OSError, subprocess.TimeoutExpired):
            return {"systemMessage": "Whitespace check could not run. Verify manually."}
        if result.returncode:
            return {"systemMessage": "Git diff whitespace check reported an issue. Run git diff --check and git diff --cached --check; inspect before fixing."}
    return {}

if __name__ == "__main__":
    # Advisory only; no automatic edits, networking, or endless continuation.
    print(json.dumps(check_diff()))
