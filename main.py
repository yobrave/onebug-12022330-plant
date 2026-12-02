import json
import os
from pathlib import Path

LIMITS = {"chars": 140, "words": 20}


def scan(text):
    words = text.split()
    yield ("chars", len(text))
    yield ("words", len(words))
    yield ("head", words[0] if words else "")
    yield ("over", len(text) > LIMITS["chars"] or len(words) > LIMITS["words"])


def main():
    here = Path(__file__).resolve().parent
    line = " ".join((here / "entry.txt").read_text(encoding="utf-8").split())
    found = dict(scan(line))
    found["line"] = line
    if found["over"]:
        raise SystemExit("entry exceeds limits")
    found["fits"] = found["chars"] <= LIMITS["chars"] and found["words"] <= LIMITS["words"]
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes((line + "\n").encode("utf-8"))
    print(json.dumps(found))


if __name__ == "__main__":
    main()
