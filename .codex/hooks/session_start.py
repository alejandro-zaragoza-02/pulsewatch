import json

def main():
    # Fixed guidance only: never read transcripts, credentials or environment.
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "SessionStart",
        "additionalContext": "Read AGENTS.md. Check git status before editing. Run relevant project tests and report the actual results."
    }}))

if __name__ == "__main__":
    main()
