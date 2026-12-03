import shutil
import subprocess
from pathlib import Path


def clone_repo(repo_url: str, target_dir: str = "/tmp/clone-practice") -> bool:
    dest = Path(target_dir)

    # Remove existing target folder if present so the clone starts fresh
    if dest.exists():
        print(f"Removing existing directory: {dest}")
        shutil.rmtree(dest)

    print(f"Cloning {repo_url} into {dest}...")
    result = subprocess.run(
        ["git", "clone", repo_url, str(dest)],
        capture_output=True,
        text=True,
    )

    if result.returncode == 0:
        print("Clone succeeded.")
        return True

    print("Clone failed.")
    if result.stdout:
        print(result.stdout.strip())
    if result.stderr:
        print(result.stderr.strip())
    return False


if __name__ == "__main__":
    REPO_URL = "https://github.com/ShubhamKumar7061/sdp-demo-app.git"
    clone_repo(REPO_URL)