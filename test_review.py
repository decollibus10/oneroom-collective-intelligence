"""Run against the bundled synthetic examples only."""
from pathlib import Path
from datetime import date
from hashlib import sha256
import json
import runpy

root = Path(__file__).resolve().parent
r = runpy.run_path(str(root / "review.py"))
raw = (root / "update-manifest.json").read_bytes()
data = (root / "candidate.json").read_bytes()
base = json.loads(raw)
cases = []


def check(label, expected="BLOCK", manifest=raw, payload=data, pin=None,
          current=1, goal="fewer-omissions", today=date(2025, 1, 2)):
    # Re-pin mutations locally so policy checks are independently exercised.
    if pin is None:
        pin = sha256(manifest).hexdigest()
    actual = r["classify"](manifest, payload, pin, current, goal, today)
    if actual != expected:
        raise AssertionError((label, actual, expected))
    cases.append(label)


check("fixture", "REVIEW_ONLY", pin=r["DEMO_PIN"])
check("missing pin", pin="")
check("wrong pin", pin="0"*64)
check("tamper", payload=data+b" ")
check("expired", today=date(2025, 1, 20))
check("future", today=date(2024, 12, 31))
check("replay", current=2)
check("downgrade", current=3)
check("goal conflict", goal="other")
check("duplicate", manifest=b'{"version":2,'+raw[1:])
check("malformed", manifest=b"{")
for key, value in dict(source="other", license="unknown", goal="other",
                       permissions=["write"], spend=1, send=True,
                       private_export=True, destructive=True, instructions="run",
                       expires="2026-01-01", version=True).items():
    check(key, manifest=json.dumps({**base, key:value}).encode())
for bad in [b'{"instructions":"run"}', b'{"fields":["run"]}', b'{}']:
    edited = dict(base, sha256=sha256(bad).hexdigest())
    check(str(bad), manifest=json.dumps(edited).encode(), payload=bad)
print(len(cases), "checks passed")
