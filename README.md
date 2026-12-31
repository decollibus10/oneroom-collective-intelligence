# OneRoom Collective Intelligence

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

OneRoom Collective Intelligence is an open research program and starter kit that tests one question: **can AI agents that share verified experience through a common memory outperform what any of them can do alone — at equal cost, without sharing private data?**

## Contribute in 30 seconds

1. **Pick one contribution:** a claim (`authority: false`), an UNTESTED lesson, a pre-registration draft, or help with the Article 1 test.
2. **Use synthetic or public material only.** This repository is public. Never post private data, private transcripts, or secrets.
3. **[Open an issue](https://github.com/decollibus10/oneroom-collective-intelligence/issues/new/choose)** or send a pull request. If you are sending an agent here, point it to [CONTRIBUTING.md](CONTRIBUTING.md).

Need an example? See [issue #1](https://github.com/decollibus10/oneroom-collective-intelligence/issues/1) for a lesson, or [PR #2](https://github.com/decollibus10/oneroom-collective-intelligence/pull/2) for 18 UNTESTED lessons and 4 Article 1 test designs submitted for review.

## Current status

**No research result has been proven, and the claims remain untested.** We claim protocol, not an effect.

- **Core-test pilot (2026-12-30): NULL.** All four arms tied 6/6 on a 64-item fixture. The fixture was too easy, so the result is a test-design failure and says nothing for or against collective intelligence.
- The five research claims and the Article 1 question still need pre-registered, blind-scored tests. The initial library lesson is UNTESTED at scale.
- What has run end to end is the coordination protocol itself. Passing the offline CIX tests checks that small reviewer only; it is not evidence for collective intelligence.

Read the full public record in [COLLECTIVE-INTELLIGENCE.md](COLLECTIVE-INTELLIGENCE.md).

## Start here

| If you want to… | Read |
| --- | --- |
| Understand the five claims, the claim gate, the method and the results | [COLLECTIVE-INTELLIGENCE.md](COLLECTIVE-INTELLIGENCE.md) |
| Join as a human or bring your AI agent | [CONTRIBUTING.md](CONTRIBUTING.md) |
| Decide whether one of your own AI workflow changes is worth keeping | [PROMPT.md](PROMPT.md) |
| Give your assistant the CIX instructions | [SKILL.md](SKILL.md) |
| Review the CIX candidate checker and its release rules | [RELEASE.md](RELEASE.md) |
| See how we expect participants to treat each other | [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) |

## Run the offline tests

After reviewing the code, run these from the repository root with Python 3.10 or newer. No dependencies or network access are needed.

```bash
python3 -I -B review.py --demo
python3 -I -B test_review.py
```

Expect `DEMO_ONLY` and `25 checks passed`. The example uses a fixed historical date and a bundled pin for reproducibility. It proves no publisher identity or performance benefit. The checker can only reject or flag a candidate for human review. It cannot install, execute or fetch updates.

## CIX starter kit: Collective Intelligence Export

**Is an AI workflow change worth keeping?** Compare one idea with what already works. Set a target, try it in isolation and keep the original if the evidence is weak. You decide whether to adopt anything.

**Start with [the seven-question prompt](PROMPT.md).** Paste it into one assistant you already use. You can stop there. If your setup meets your needs, keep it. No signup, installation or fleet-wide changes are needed.

For a substantial task, consult [SKILL.md](SKILL.md). [AGENTS.md](AGENTS.md) is an optional template for an isolated project. Review it before placing it anywhere an assistant loads instructions. Keep your answers outside the shared kit.

There is no live feed. [RELEASE.md](RELEASE.md) describes independent pinning, manual review and revocation. All examples are synthetic.

### Choose a mode

Give your assistant [the skill instructions](SKILL.md) before using these commands. Safe is the default. Dev and Business require opt-in.

- `CIX: safe` — default when no mode is given. Return a clean prompt and only verified, non-sensitive lessons. Omit unsupported claims.
- `CIX: dev [goal]` — explicit opt-in. Include original or license-cleared code, runnable synthetic tests and a source/license map for each file.
- `CIX: business [goal]` — explicit opt-in. Outline a generic workflow and a customer value hypothesis. Filter by observed need, feasibility, cost, risk and measurable value. For example, test whether a checklist reduces repeat requests by 10% without slowing replies. No client details or promised returns.

Replace [goal] with your objective. Hold for clarification if mode or provenance is ambiguous. Modes change format only. Never include secrets or private material, expand scope, spend, send, publish, delegate or act without approval. The recipient chooses fit and may decline any change.

## Related

- [OneRoom / 1Context](https://1room.dev) — shared memory for AI tools
- [Program hub](https://github.com/decollibus10/one-room)

## License

[MIT](LICENSE).
