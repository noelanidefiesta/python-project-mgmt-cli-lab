import subprocess, sys, os, json, tempfile, shutil, pathlib

# These tests execute the CLI in a temp directory so we don't touch real files.
def run(cli_args, cwd):
    cmd = [sys.executable, "main.py"] + cli_args
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr

def test_cli_flow(tmp_path):
    proj_dir = tmp_path
    # copy sources into tmp
    here = pathlib.Path(__file__).resolve().parents[1]
    for rel in ["main.py", "models", "storage", "requirements.txt"]:
        src = here / rel
        dst = proj_dir / rel
        if src.is_dir():
            shutil.copytree(src, dst)
        else:
            shutil.copy2(src, dst)

    code, out = run(["add-user", "--name", "Alex", "--email", "alex@example.com"], proj_dir)
    assert code == 0
    code, out = run(["add-project", "--user", "alex@example.com", "--title", "CLI Tool", "--description", "Build", "--due-date", "2025-12-31"], proj_dir)
    assert code == 0
    code, out = run(["add-task", "--project", "CLI Tool", "--title", "Implement add-task", "--assigned-to", "alex@example.com"], proj_dir)
    assert code == 0
    code, out = run(["complete-task", "--project", "CLI Tool", "--title", "Implement add-task"], proj_dir)
    assert code == 0
    code, out = run(["list-users"], proj_dir)
    assert "Users" in out
    code, out = run(["list-projects", "--user", "alex@example.com"], proj_dir)
    assert "CLI Tool" in out
    code, out = run(["list-tasks", "--project", "CLI Tool"], proj_dir)
    assert "complete" in out
