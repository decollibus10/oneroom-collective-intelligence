#!/usr/bin/env python3
"""Validate the example intake crate with the OFFICIAL libraries.

Our intake pipeline (validate_manifest.py + package_crate.py) is a
small purpose-built slice of two standards. This script proves the
crate it produces is readable by the standards' own tooling:
  pip install rocrate frictionless
Run from this folder:  python3 validate_with_official_tools.py
"""
from rocrate.rocrate import ROCrate
from frictionless import Package

crate = ROCrate("crate")
entities = list(crate.get_entities())
root = crate.root_dataset
print(f"rocrate-py: parsed OK, {len(entities)} entities")
print(f"  root name: {root.get('name')}")
print(f"  hasPart entries: {len(root.get('hasPart') or [])}")

pkg = Package.from_descriptor("crate/datapackage.json")
report = pkg.validate()
print(f"frictionless: valid = {report.valid}")
assert report.valid, "frictionless validation failed"
print("VERDICT: crate accepted by both official validators")
