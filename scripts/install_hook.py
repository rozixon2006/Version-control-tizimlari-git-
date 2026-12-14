"""Pre-commit hookni mahalliy repositoryga o‘rnatadi."""
from pathlib import Path
import shutil
import subprocess
import sys

def main():
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run(["git", "-C", str(root), "rev-parse", "--show-toplevel"],
                            capture_output=True, text=True)
    if result.returncode:
        print("Avval loyiha papkasida git init buyrug‘ini bajaring.")
        return 1
    hooks_dir = Path(result.stdout.strip()) / ".git" / "hooks"
    hooks_dir.mkdir(parents=True, exist_ok=True)
    source = root / "hooks" / "pre-commit"
    target = hooks_dir / "pre-commit"
    shutil.copy2(source, target)
    if sys.platform != "win32":
        target.chmod(0o755)
    print(f"Pre-commit hook o‘rnatildi: {target}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
