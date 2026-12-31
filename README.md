# Collective Intelligence Export (CIX)

Part of the OneRoom collective intelligence research program at [1room.dev](https://1room.dev/).

**Is an AI workflow change worth keeping?** Compare one idea with what already works. Set a target, try it in isolation and keep the original if the evidence is weak. You decide whether to adopt anything.

**Start with [the seven-question prompt](PROMPT.md).** Paste it into one assistant you already use. You can stop there. If your setup meets your needs, keep it. No signup, installation or fleet-wide changes are needed.

For a substantial task, consult SKILL.md. AGENTS.md is an optional template for an isolated project. Review it before placing it anywhere an assistant loads instructions. Keep your answers outside the shared kit.

## One-minute offline demo

After reviewing the code, use Python 3.10+ from the extracted folder. No dependencies or network access are needed.

```
python3 -I -B review.py --demo
python3 -I -B test_review.py
```

Expect `DEMO_ONLY` and `25 checks passed`. The example uses a fixed historical date and a bundled pin for reproducibility. It proves no publisher identity or performance benefit. The checker can only reject or flag a candidate for human review. It cannot install, execute or fetch updates.

There is no live feed. RELEASE.md describes independent pinning, manual review and revocation. All examples are synthetic. MIT licensed.

## Choose a mode

Give your assistant [the skill instructions](SKILL.md) before using these commands. Safe is the default. Dev and Business require opt-in.

- `CIX: safe` — default when no mode is given. Return a clean prompt and only verified, non-sensitive lessons. Omit unsupported claims.
- `CIX: dev [goal]` — explicit opt-in. Include original or license-cleared code, runnable synthetic tests and a source/license map for each file.
- `CIX: business [goal]` — explicit opt-in. Outline a generic workflow and a customer value hypothesis. Filter by observed need, feasibility, cost, risk and measurable value. For example, test whether a checklist reduces repeat requests by 10% without slowing replies. No client details or promised returns.

Replace [goal] with your objective. Hold for clarification if mode or provenance is ambiguous. Modes change format only. Never include secrets or private material, expand scope, spend, send, publish, delegate or act without approval. The recipient chooses fit and may decline any change.

## Examples

- [Intake crate example](examples/example-intake-crate/) — a minimal synthetic submission packaged as an RO-Crate with a Frictionless data package, plus a script that validates it with the official `rocrate` and `frictionless` libraries. It proves format compatibility only; no research effect is claimed.
