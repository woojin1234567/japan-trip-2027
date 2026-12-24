"""Commit index.html only and publish the same revision to both GitHub branches."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

def git(*args, read=False):
    result = subprocess.run(["git", *args], cwd=ROOT, check=True,
                            stdout=subprocess.PIPE if read else None)
    if read:
        return result.stdout.decode("utf-8", "replace").strip()

def publish():
    if git("branch", "--show-current", read=True) != "main":
        raise SystemExit("main 브랜치에서 실행하세요.")
    message = " ".join(sys.argv[1:]).strip()
    if not message:
        raise SystemExit('사용법: python publish.py "변경 내용"')
    if not (ROOT / "index.html").is_file():
        raise SystemExit("index.html 파일이 없습니다.")
    if git("status", "--porcelain", "--", "index.html", read=True):
        git("commit", "--only", "-m", message, "--", "index.html")
    # A failed push can be retried without creating another commit.
    git("push", "--atomic", "origin", "HEAD:refs/heads/main", "HEAD:refs/heads/gh-pages")

if __name__ == "__main__":
    try:
        publish()
    except subprocess.CalledProcessError as error:
        sys.exit(error.returncode)
