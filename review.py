"""Read-only CIX example. No update execution path."""
from datetime import date, datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import sys

DEMO_PIN = "9b40217a7f54830e495bd555226837070af7bff7ba89409a34c67bc9b5677514"
GOAL = "fewer-omissions"
POLICY = dict(source="example-local", license="MIT", goal=GOAL,
              permissions=[], spend=0, send=False, private_export=False,
              destructive=False)
FIELDS = [["goal", "check", "result"], ["goal", "result", "check"]]


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate")
    return obj


def parse(raw):
    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique)


def classify(raw, data, pin, current, goal, today):
    try:
        if sha256(raw).hexdigest() != pin or goal != GOAL:
            return "BLOCK"
        m = parse(raw)
        if type(m) is not dict or set(m) != set(POLICY) | {
                "version", "issued", "expires", "sha256"}:
            return "BLOCK"
        for k, v in POLICY.items():
            if type(m[k]) != type(v) or m[k] != v:
                return "BLOCK"
        if type(current) != int or type(m["version"]) != int or not 0 <= current < m["version"]:
            return "BLOCK"
        start, end = (date.fromisoformat(m[k]) for k in ("issued", "expires"))
        if not start <= today < end or (end - start).days > 30:
            return "BLOCK"
        if sha256(data).hexdigest() != m["sha256"]:
            return "BLOCK"
        if parse(data) not in [{"fields": order} for order in FIELDS]:
            return "BLOCK"
        return "REVIEW_ONLY"
    except (TypeError, ValueError, RecursionError, OverflowError):
        return "BLOCK"


def read(folder, name):
    path = folder / name
    if folder.is_symlink() or path.is_symlink() or not path.is_file():
        raise ValueError("regular files only")
    with path.open("rb") as f:
        data = f.read(8193)
    if len(data) > 8192:
        raise ValueError("size")
    return data


def main(args):
    demo = args == ["--demo"]
    try:
        if demo:
            folder = Path(__file__).resolve().parent
            pin, current, goal, today = DEMO_PIN, 1, GOAL, date(2025, 1, 2)
        else:
            name, pin, version, goal = args
            folder, current = Path(name), int(version)
            today = datetime.now(timezone.utc).date()
        outcome = classify(read(folder, "update-manifest.json"),
                           read(folder, "candidate.json"), pin, current, goal, today)
        return "DEMO_ONLY" if demo and outcome == "REVIEW_ONLY" else outcome
    except (ValueError, OSError):
        return "BLOCK"


if __name__ == "__main__":
    result = main(sys.argv[1:])
    print(result)
    sys.exit(2 if result == "BLOCK" else 0)
