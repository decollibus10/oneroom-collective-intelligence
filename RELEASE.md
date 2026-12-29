# Local review and proposed releases

No service, background process or installer is included. The demo is a one-entry feed with a synthetic source. Its pin travels with the kit and is useful only for testing. Trust the reviewer code separately before use.

1. Prepare a fresh folder. Include only reviewed files in the source map. Use synthetic fixtures. Check licensing and inspect every line, filename and archive member for personal data, private paths, links and secrets. Run a local credential scan and tests. Hold on any uncertainty.
2. For a future release, increment the integer version, set a UTC issue date and an exclusive expiry within 30 days, and record the exact SHA-256 of candidate.json in update-manifest.json. Preserve LF bytes. Announce the manifest SHA-256 separately through an authenticated channel already trusted by the recipient. Never take the pin from the candidate. Retire compromised pins immediately.
3. The recipient checks the latest version and revocations independently. Keep a private high-water mark of accepted versions. Place only the two JSON files in a separate local folder. Use a trusted reviewer and trusted clock. Substitute the independently confirmed values below.

```
python3 -I -B review.py FOLDER PIN CURRENT_VERSION fewer-omissions
```

Only the example source, goal and two inert field orders are supported. Other sources or formats require a separately reviewed policy revision. Never relax checks based on a feed message. REVIEW_ONLY still requires a human fit assessment and the SKILL.md trial. BLOCK means stop. No candidate can supply instructions.

4. Review is off unless requested. A preference for periodic updates grants no scheduling rights. For optional low-risk adoption the recipient may say “Allow manual adoption of this verified field order for version ___, digest ___, in project ___ until ___, after my successful trial. No other changes.” Missing values mean off. Reconfirm scope before use. “Revoke CIX” or expiry ends consent immediately. Discard pending approvals and offer rollback. Never run updates automatically. Installation or execution needs separate explicit approval each time.

## Source and license map

All files are original, MIT licensed under LICENSE. README.md, AGENTS.md, SKILL.md, RELEASE.md and PROMPT.md are guidance. review.py and test_review.py use only the Python standard library. candidate.json and update-manifest.json are synthetic data. LICENSE contains the license terms.
