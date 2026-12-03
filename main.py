import os
import sys
import json
import pathlib

LIMITS = {"chars": 140, "words": 20}
CRY = "thirsty"
POT = "entry.txt"


def water_supply():
    sill = pathlib.Path(__file__).resolve().parent / POT
    return sill.read_text(encoding="utf-8").strip()


def soil_test(line):
    found = {"chars": len(line), "words": len(line.split())}
    trouble = []
    if found["chars"] < 1:
        trouble.append("bone dry")
    if found["chars"] > LIMITS["chars"]:
        trouble.append("overflowed the saucer")
    if found["words"] > LIMITS["words"]:
        trouble.append("too chatty for one leaf")
    if CRY not in line:
        trouble.append("no thirst confessed")
    return found, trouble


def daylight(line):
    return {"saucer": LIMITS["chars"], "room_left": LIMITS["chars"] - len(line)}


def settle(line):
    ledge = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    ledge.mkdir(parents=True, exist_ok=True)
    jar = ledge / POT
    jar.write_bytes(line.encode("utf-8") + b"\n")
    return jar


def growth_cycle():
    line = water_supply()
    found, trouble = soil_test(line)
    if trouble:
        print(json.dumps({"watering_ok": False, "trouble": trouble}))
        return 1
    jar = settle(line)
    print(json.dumps({"watering_ok": True, "found": found, "potted_in": str(jar), "daylight": daylight(line)}))
    return 0


if __name__ == "__main__":
    sys.exit(growth_cycle())
