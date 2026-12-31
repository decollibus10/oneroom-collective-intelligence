# Example: an evidence intake crate

A minimal, fully synthetic worked example of the OneRoom Academy
intake pattern: a submission arrives as **manifest + payload**, a
deterministic validator checks the manifest (hashes, required
fields, privacy attestation) without opening the payload's content,
and the accepted submission is packaged as an **RO-Crate** with a
**Frictionless** data package descriptor — so any researcher can
verify it with the standards' own tools, not ours.

Contents (`crate/`):
- `manifest.json` — the submission manifest (format v1, frozen)
- `payload.csv` — 3 fictional invoice records, nothing real
- `result.json` — the validator's receipt (verdict + hashes)
- `datapackage.json` — Frictionless descriptor for the CSV
- `ro-crate-metadata.json` — RO-Crate 1.1 metadata

Check it yourself:
```
pip install rocrate frictionless
python3 validate_with_official_tools.py
```
Expected: the crate parses under rocrate-py and the data package
validates under frictionless with zero errors.

Honest status: this proves format compatibility of one synthetic
crate. It is not evidence for any collective-intelligence effect;
the research program behind it claims protocol, not an effect, and
publishes its nulls alongside its results.
