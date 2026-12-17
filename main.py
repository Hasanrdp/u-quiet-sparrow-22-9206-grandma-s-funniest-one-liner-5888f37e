"""Grandma's funniest one-liner: one text, written exactly as Gran sent it."""

import hashlib
import os

LINE = "Dear, I accidentally liked your ex's 2019 photo. I've blamed the arthritis. Love, Gran x"
EXPECTED_BYTES = 88
EXPECTED_SHA256 = "b230a0ddb3c0cfc7d1b64ffc223afb72fa9ae095a6910e1a45cdf180f31a2cb6"


def main() -> None:
    payload = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 120, "the gate allows at most 120 characters"
    assert len(payload) == EXPECTED_BYTES, f"expected {EXPECTED_BYTES} bytes, got {len(payload)}"
    assert hashlib.sha256(payload).hexdigest() == EXPECTED_SHA256, "line changed since it was pinned"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(payload)


if __name__ == "__main__":
    main()
