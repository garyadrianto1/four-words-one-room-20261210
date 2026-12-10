import os
from pathlib import Path

ENTRY = 'I raised my hand in class and twenty faces turned. I said, "Mom— sorry. Miss. Bathroom. Please."'


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        probe_path = out_dir / ".entry-write-probe"
        probe_path.write_bytes(b"ok")
        try:
            probe_path.unlink()
        except OSError:
            pass
    except OSError:
        out_dir = Path.cwd()
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
