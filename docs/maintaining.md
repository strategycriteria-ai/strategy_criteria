# Maintaining the Skill

Keep each change with its owner, run the standard-library checks, and publish only a clean tracked tree.

## Contents

- [Ownership map](#ownership-map)
- [Source and catalog invariants](#source-and-catalog-invariants)
- [Safe change loop](#safe-change-loop)
- [Validation commands](#validation-commands)
- [Documentation contract](#documentation-contract)
- [Localized READMEs](#localized-readmes)
- [Release checks](#release-checks)

## Ownership map

| Change | Owning path |
|---|---|
| Runtime workflow, evidence rules, output order, bounded state | `SKILL.md` |
| Card identity, domain routing, role, source page | `references/tool-index.md` |
| Card definition, question, gates, output, verification | Owning `references/domain-*.md` file |
| Codex display metadata | `agents/openai.yaml` |
| Hermes external-directory example | `adapters/hermes-config.yaml` |
| Optional plain-text attachment for Grok Bot and Muse | [scripts/export_chat.py](../scripts/export_chat.py) |
| Human setup, story, maintenance | `README*.md` and `docs/` |
| Behavioral scenarios | `evals/cases.json` |
| Deterministic repository invariants | `scripts/validate.py` and `scripts/test_validate.py` |
| Plain-language work order for non-experts | `references/lay-path.md` |
| Written report or slide deck | `references/output-formats.md` and the Output format section of `SKILL.md` |
| MIT terms for the skill | [`LICENSE`](../LICENSE) |
| Book rights and third-party attribution | [`NOTICE`](../NOTICE) |

The Decision System orders judgment; the six framework domains are a catalog. Do not map their numbers to each other. Do not copy the runtime workflow into an adapter or turn a walkthrough into runtime instructions.

## Source and catalog invariants

The sole semantic source is the supplied book script:

- Edition filename: `criteria-business-judgment-frameworks-100-v2.55.pdf`
- SHA-256: `ed3d001b685b1fb05f2c7878b0ea83f15ea0aaf8fb6f08fd494a33908289eb59`
- Page count: 288
- Page convention: citations use printed footer pages; `PDF viewer page = printed footer + 2`

The source PDF is not stored in the repository. [`references/tool-index.md`](../references/tool-index.md) is the source ledger.

The verified catalog has 100 cards across six domains. Every card has these nine ordered, nonempty fields: Role, Source, Definition, Question, Use when, Skip when, Caution, Output, and Verify. Exactly 30 cards have the `recommended` role; the rest are `reference`.

The validator also pins the Decision System, output and state contracts, five evaluation cases, card ledger digest, Decision System digest, output digest, state-schema digest, and evaluation digest. If a source-backed change is correct, regenerate the affected digest from the reviewed canonical content; never edit a digest merely to accept a drift.

If the source edition changes, treat it as a new verification exercise.

## Safe change loop

1. Edit the owning file.
2. Add the smallest mutation test that fails without the change.
3. Run the validator and unit suite.
4. Inspect the diff for stale language, unsupported terminology, broken links, and generated artifacts.
5. Commit and publish only after the release gates pass.

For runtime changes, preserve the declared contract unless the supplied source requires a change. For documentation changes, keep the README short and move setup detail, story depth, and maintenance detail to their owning documents.

## Validation commands

Run from the repository root.

macOS/Linux:

```bash
python3 -B scripts/validate.py
python3 -B -m unittest -q scripts.test_validate
```

PowerShell:

```powershell
py -B scripts/validate.py
py -B -m unittest -q scripts.test_validate
```

Optional development checks:

```bash
python3 -m pip install pytest ruff mypy
python3 -m ruff check scripts
python3 -m mypy
python3 -m pytest -q
```

Expected validator output:

```text
OK: strategy-is-criteria skill is valid
```

The unit suite copies the repository into temporary directories and mutates one invariant at a time. A good test rejects a real structural or semantic drift, not an implementation detail.

## Documentation contract

Human guidance has these entry points:

- [`README.md`](../README.md) (Korean) and [`README.en.md`](../README.en.md) (English): question, sample answer, setup, output formats and decision examples.
- [`references/output-formats.md`](../references/output-formats.md): written report or slide deck, including Korean wording.
- [`LICENSE`](../LICENSE) and [`NOTICE`](../NOTICE): project license, separate book rights and third-party credits.
- [`docs/installation.md`](installation.md): platform setup, update, uninstall, and troubleshooting.
- [`docs/use-case-market-entry.md`](use-case-market-entry.md): one fictional two-turn story with state replacement.
- `docs/maintaining.md`: ownership, source ledger, validation, and release checks.

When documentation changes:

- keep all supported agents visible from the README;
- keep one shared checkout as the default;
- keep hosted Claude packaging based on `git archive` so only tracked files enter the ZIP;
- label every story name, date, amount, observation, and threshold fictional or user-supplied;
- show Changed and Stable values in the second story turn;
- keep relative Markdown links valid;
- keep internal execution notes out of the product tree.

## Localized READMEs

`README.md` is the Korean landing page and the source for `README.en.md`, `README.zh-CN.md`, `README.es.md`, and `README.fr.md`. Translate by meaning, with natural rhythm in each language; do not translate line by line.

All five pages share the [wordmark](images/logo.svg) and the [report and slide illustration](images/report-and-slides.webp). Keep the `strategy-is-criteria` anchor on the title so older links still work. Use the project name as the logo’s alt text and describe the illustration in each page’s language.

`README.ko.md` is a short link for people who bookmarked the previous Korean page. Keep Korean first in all five language selectors. Open with the ad budget example. Keep the copyable request, one-page report and five-slide outline consistent. KRW 3 million divided by 50 first-time buyers gives KRW 60,000 per buyer. All 10 pending payments must be first purchases to meet the KRW 50,000 limit. Check them by Friday. Put setup instructions after the example, with a link near the top.

Keep the book introduction and MIT license section in every language. Keep the language selector reciprocal and preserve commands, code blocks, paths, filenames, product names, tool IDs, URLs, and the source checksum exactly. Run the validator and unit suite, then review each language as prose; structural parity cannot judge fluency.

Keep the report-or-slides diagram, the framework selector and both Harborlight replies in [docs/images](images/). Each README uses its own language suffix (`en`, `ko`, `zh-CN`, `es`, or `fr`). Update the SVG labels, title, description, and Markdown alt text together. Keep only the report excerpt and the comparison on slide 4 as `outputs/report.<lang>.png` and `outputs/slide-4.<lang>.png` under that directory. Capture the rendered examples without private information or app controls. Check the images at phone and desktop widths.

The selector illustrates three alternatives from [the decision frameworks](../references/domain-6-problem-decision.md), not a required sequence. In [Harborlight](use-case-market-entry.md), the first review uses F090. The second checks new evidence against the existing deadline without adding another framework.

## Release checks

For chat distribution, [export a fresh attachment](installation.md#chat-file) separately from the ZIP. Include the guide, output formats, index and six domains. Both the ZIP and the chat file must include the unmodified `LICENSE` and `NOTICE`. Keep the manuscript, book PDF, cover artwork and page layout outside the repository. Never commit the generated text file.

The validator pins the MIT text and project copyright in `LICENSE` and checks the separate MIT attribution in `NOTICE`. Only update `LICENSE_SHA256` after reviewing an authorized license change.

Inspect the exact diff and tracked tree:

```bash
git diff --check
git status --short --branch
git ls-files
```

Check tracked files for manuscripts and generated artifacts:

```bash
git ls-files | rg '\.(pdf|txt|zip|tar|png|jpe?g)$'
```

Expect only the ten localized README captures listed above. The validator rejects other PNG paths. Keep the PDF, extracted text, temporary renders, caches, generated ZIPs, credentials, and raw behavioral transcripts outside version control.

After an authorized release, check the public repository:

```bash
gh repo view strategycriteria-ai/strategy_criteria --json visibility,defaultBranchRef,url
git ls-remote --heads origin main
git rev-parse HEAD
```

Verify that visibility is public, the default branch is `main`, and the remote SHA matches the local release commit.

Return to the [README](../README.en.md), review [installation](installation.md), or replay the [two-turn story](use-case-market-entry.md).
