"""Houseplant review entry.

A tiny program that writes the houseplant's one-line review
to /output/entry.txt and verifies the result byte-for-byte.
"""

ENTRY = "Three stars: he waters me like he's apologizing to a plant he forgot he owned \u2014 which, to be fair, he did."


def main():
    import os
    import tempfile

    os.makedirs("/output", exist_ok=True)
    payload = (ENTRY + "\n").encode("utf-8")
    # Atomic write: build the file in a temp file in the same directory,
    # then replace, so a reader never sees a half-written entry.
    fd, tmp_path = tempfile.mkstemp(dir="/output", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(payload)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, "/output/entry.txt")
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise

    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data == payload, "entry.txt mismatch"
    assert len(data) == len(payload), "entry.txt length mismatch"
    print("verified: /output/entry.txt matches ENTRY exactly (%d bytes)" % len(data))


if __name__ == "__main__":
    main()
