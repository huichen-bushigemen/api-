import os
import subprocess
import time

class ChangeMonitorAgent:
    def watch_git(self):
        print("[Monitor] Checking for new PRs in 'origin/main'...")
        # Simulate checking Git
        try:
            result = subprocess.check_output(["git", "diff", "--name-only", "HEAD~1"], text=True)
            changed_files = result.strip().split('\n')
            return [f for f in changed_files if f.endswith('.py')]
        except Exception:
            return ["src/api_handler.py"] # Simulate a change

monitor = ChangeMonitorAgent()
changed_files = monitor.watch_git()
print(f"[Monitor] Detected changes in: {changed_files}")
