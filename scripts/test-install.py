"""Test the public Skills installer in an empty consumer workspace without global installation.

Supply --source with the sealed release tree during candidate verification. Omit it
to verify klozon-ai/klozon-skills through the public installer after publication.
"""
import argparse
import json
import os
from pathlib import Path
import subprocess as sp
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
ROLES = ["klozon", "klozon-fullstack", "klozon-growth", "klozon-orchestrator"]


def run(source, directory, roles):
    env = {key: value for key, value in os.environ.items()
           if not key.startswith(("KLZ_", "KLOZON_", "GITHUB_TOKEN", "GH_TOKEN"))}
    env.update(HOME=str(directory), USERPROFILE=str(directory), DISABLE_TELEMETRY="1",
               DO_NOT_TRACK="1", CI="1", CODEX_HOME=str(directory/".codex"))
    sp.run(["npx", "--yes", "skills", "add", source, "--skill", *roles, "--agent", "codex",
            "--copy", "--yes"], cwd=directory, env=env, stdout=sp.DEVNULL, check=True, timeout=180)
    installed = directory / ".agents/skills"
    assert sorted(p.name for p in installed.iterdir() if (p/"SKILL.md").exists()) == sorted(roles)
    for file in installed.rglob("*"):
        assert not file.is_symlink(), "installed content depends on a source checkout"
    result = sp.run([sys.executable, ROOT/"verify-cli.py", "--installed", installed],
                    cwd=directory, env=env, capture_output=True, text=True, timeout=180)
    report = json.loads(result.stdout)
    if len(roles) == 1:
        assert result.returncode and not report["installedVerified"]
        assert any(issue.startswith("INSTALLED_DRIFT") for issue in report["issues"])
        return
    assert result.returncode == 0 and report["ok"] and report["installedVerified"], report["issues"]
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Python assertions required")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default="klozon-ai/klozon-skills")
    args = parser.parse_args()
    for selected in (["klozon-fullstack"], ROLES):
        with tempfile.TemporaryDirectory(prefix="klz-skills-") as tmp:
            run(args.source, Path(tmp), selected)
