"""Write the doomsday one-liner to the output file."""
import hashlib
import os
import tempfile

LINE = "The world ends on Groundhog Day 2028 — it already did six times, we just keep reliving it."

def main():
    # Gate: 1 to 200 UTF-8 characters, not only whitespace.
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        raise SystemExit("entry line fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(LINE)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    with open(path, "rb") as f:
        data = f.read()
    assert data.decode("utf-8") == LINE, "read-back mismatch"
    print("wrote", path, len(data), "bytes, md5", hashlib.md5(data).hexdigest())

if __name__ == "__main__":
    main()
