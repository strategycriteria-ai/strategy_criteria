# Strategy Is Criteria

[한국어](README.md) | [English](README.en.md) | [简体中文](README.zh-CN.md) | [Español](README.es.md) | [Français](README.fr.md)

**Strategy Is Criteria helps you make a business decision with your AI agent.** Describe the choice and your constraints. The agent picks from 100 methods and explains its recommendation, what could change it and what to check next.

[Install the skill](#supported-agents) · [More examples](#more-examples) · [About the book](#about-the-book)

**Pick one tool.**

- [Claude](docs/installation.md#claude-hosted)
- [Cursor](docs/installation.md#cursor)
- [ChatGPT](docs/installation.md#chatgpt)

**Try this fictional question.** After setup, paste it into a new chat.

```text
Use Strategy Is Criteria.
Should I lease a second café?
I’ll sign only if my forecast of
90 cups a day covers costs.

Open 25 days a month.
Fixed costs: KRW 6 million/month.
Price: KRW 5,000 per cup.
Ingredients and packaging per cup:
KRW 2,000 or 2,500. The supplier
will confirm the price by Friday.
Give me a brief answer now.
```

**Sample answer · Wait for the quote before signing.**

At 90 cups a day, the price of ingredients and packaging makes the difference.

| Cost per cup | Daily break-even | At 90/day |
|---|---:|---:|
| KRW 2,000 | 80 | 10 to spare |
| KRW 2,500 | 96 | 6 short |

**By Friday**, get the price in writing from the supplier. At KRW 2,000, the lease meets your condition. At KRW 2,500, projected sales fall short.

## Before you start

**Quick start** · [Choose your agent](#supported-agents), then describe the decision, the deadline and what you already know. For Grok Bot or Muse, [attach the guide](docs/installation.md#chat-file) instead of installing it.

## How does the skill choose a framework?

The skill asks **what could change the decision**. From 100 frameworks, it picks only those that fit the question, work with the available evidence and add something new.

![The hypothesis tree tests whether a partner can start in time. A confirmed start within 28 days is required. A needs 45 days and B estimates 30, so the pilot goes on hold.](docs/images/framework-choice.en.svg)

**Why a hypothesis tree?** The question is whether either partner can start on time. Knowing which one is faster doesn’t answer that.

The three methods are alternatives, not steps. The skill uses up to three per reply and flags missing criteria or evidence before scoring.

## Quick start

Try this fictional example in a new chat. In Codex, start with `$strategy-is-criteria`.

> Use Strategy Is Criteria. Four buyers signed letters of intent, but none has committed to pay. We have six weeks to test a new market and need a partner to sell there. Should we launch now? Answer with what we know.

![June 30. Four letters of intent, no commitments to pay. Wait on a full launch. Ask the partner to confirm whether a pilot can start within six weeks.](docs/images/decision-flow.en.svg)

“Answer with what we know” gets you a first take. Otherwise, the agent may ask for missing details first.

## From question to approval

Two weeks later, send this update in the same chat.

> July 14 update. Two buyers withdrew. We need a confirmed start within 28 days. Partner A needs 45 days. Partner B estimates 30. Should we still run the pilot? Answer now.

![July 14. Put the pilot on hold. Partner A would miss the deadline by 17 days. Even Partner B’s estimate runs 2 days over.](docs/images/harborlight.en.svg)

**When should we reconsider?** When a partner confirms it can start by the deadline. [See the full Harborlight case](docs/use-case-market-entry.md).

## How to use it

When a fact changes, give the agent the new evidence and ask which options still qualify. To present the same decision to someone else, ask for a different format. The numbers and ranking stay the same unless the evidence changes.

## Choose a written report or a slide deck

Name the format in your request. Otherwise, the agent asks once, unless you say “answer now.” The default is a report.

- **Written report (Recommended)** · “Should we open a second café this quarter? Write a report with what we know now.”
- **Slide deck** · “Show the case for a small pilot in 5–7 slides. Start with an outline.” The agent waits for approval unless you request the full deck now.
- **Same decision, new audience** · “Convert it into a slide deck. Keep the figures, sources and ranking.”

The written report and the slide deck share the exact same verdict (**Proceed, Hold or Stop**) and condition. Missing evidence means wait, not reject. Do not title the slide “No” or “Do not open.” When numbers are missing, use `Hold — verify [2 key numbers] before deciding`. If only one check matters, the title names just that check.

> **Hold — decide after checking daily paid orders and monthly fixed costs**
>
> Paid orders per day: [To verify] · Monthly fixed costs: [To verify]
>
> Next step: Ask the landlord for a quote separating rent from fixed monthly fees. Due: [To verify]

A `.pptx` file is available only if the host can create one. [Output formats](references/output-formats.md)

## More examples

Open a question to see a fictional exchange. For the café follow-up, continue the [first chat](#strategy-is-criteria).

<details>
<summary>Research before investing: Revenue grew 20%. Did sales to customers other than the largest one grow too?</summary>

> Use Strategy Is Criteria. Compare Gaon Tech’s 2024 and 2025 annual reports. Consolidated revenue rose from KRW 100 billion to 120 billion. Sales to Customer A, the largest customer in both years, rose from KRW 20 billion to 40 billion. I’ll only research this investment further if sales to the other customers grew in total. Did they? Cite the filing date and table for each figure you can verify. Flag anything you can’t check.

**Sample answer: No. Sales to all other customers totaled KRW 80 billion in both years.** Customer A accounts for the entire net increase of KRW 20 billion. The company doesn’t meet your condition for further research.

| Revenue (KRW billions) | 2024 | 2025 | Change |
|---|---:|---:|---:|
| Total | 100 | 120 | +20 |
| Customer A | 20 | 40 | +20 |
| All other customers | 80 | 80 | 0 |

I used your figures. Without the reports, I can’t verify the filing dates or tables. Check the major customer disclosures in both reports to confirm they cover the same customer on the same basis.

**Why an issue tree (F089)?** To find the source of growth, split revenue into two parts: Customer A and everyone else. Compare each part across years.

**Don’t have the figures yet?** Attach the two public reports or link to them and ask:

> Find consolidated revenue and sales to the largest customer in [company]’s two annual reports. Compare the figures by year. If you can’t tell whether the largest customer was the same in both years, tell me what’s missing instead of assuming it was.

</details>

<details>
<summary>Second café: what changes with Friday’s quote?</summary>

> The supplier confirmed on Friday that ingredients and packaging cost KRW 2,500 per cup. Everything else stays the same. At 90 cups a day, how much would we be short each month? Answer now.

**You’d be KRW 375,000 short each month.** Each cup leaves KRW 2,500. Over 25 days, sales of 90 cups a day contribute KRW 5,625,000 toward KRW 6 million in fixed costs.

**Break-even analysis (F077)** now gives one answer: 96 cups a day. The shortfall is 6 cups × KRW 2,500 × 25 days = KRW 375,000 per month.

</details>

<details>
<summary>Choosing a supplier: What if the cheaper one misses the deadline?</summary>

> Use Strategy Is Criteria. Two suppliers have confirmed prices and delivery times for the same order. A quotes KRW 9 million and 14 days. B quotes KRW 10 million and 8 days. We need delivery within 10 calendar days. Which supplier offers the lowest total price among those that meet the deadline?

**Sample answer: Only B can deliver on time.** A costs KRW 1 million less but would arrive four days late. Ask A to confirm whether it can deliver within 10 days for the same price. If it can, switch to A.

**Why a decision matrix (F097)?** Both offers face the same two tests. Delivery is mandatory, so check it first. Compare prices only among suppliers that qualify.

</details>

## Supported agents

[Download the ZIP](https://github.com/strategycriteria-ai/strategy_criteria/archive/refs/heads/main.zip) without signing in to GitHub. Extract it and rename `strategy_criteria-main` to `strategy-is-criteria`.

**Pick just the tool you use.**

- [Claude](docs/installation.md#claude-hosted) · Compress the renamed folder as a ZIP and upload it via **Plugins → Add → Upload plugin**.
- [Cursor](docs/installation.md#cursor) · Place the `strategy-is-criteria` folder in your project’s `.cursor/skills/`.
- [ChatGPT](docs/installation.md#chatgpt) · If uploads are enabled, go to **Plugins → Skills → Add → Upload**.

**Grok Bot or Muse (Meta)?** Skip the local install. Attach `strategy-is-criteria.txt` in a chat and try the prompt below. If you only have the ZIP, extract it and [prepare the attachment](docs/installation.md#chat-file).

> Use Strategy Is Criteria from the attachment to answer this question: [your question]. If you can’t read the relevant framework, tell me what’s missing.

**Already have the ZIP?** [Check the folder structure](docs/installation.md#install-from-a-zip) and [set up your agent](docs/installation.md#platform-setup). To get a fresh copy on GitHub, select **Code → Download ZIP**.

<details>
<summary>Install with Git on macOS or Linux</summary>

Run these commands once. For Windows, see the [PowerShell instructions](docs/installation.md#shared-checkout).

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/strategycriteria-ai/strategy_criteria.git ~/.agents/skills/strategy-is-criteria
test -f ~/.agents/skills/strategy-is-criteria/SKILL.md
```

</details>

**Keep sensitive details out of prompts.** Anonymize personal data and use ranges for confidential figures. Leave out trade secrets, unpublished financials, and contract text.

| Agent | [How to start](docs/installation.md) |
|---|---|
| Claude Code | [`/strategy-is-criteria`](docs/installation.md#claude-code) |
| Claude hosted | Enable the [uploaded skill](docs/installation.md#claude-hosted) and ask your question. |
| ChatGPT | Use [Skills → Add → Upload](docs/installation.md#chatgpt) if enabled in your workspace. |
| Codex | [`$strategy-is-criteria`](docs/installation.md#codex) |
| Cursor | Ask Agent to use [`strategy-is-criteria`](docs/installation.md#cursor). |
| Gemini CLI | [`/skills list`](docs/installation.md#gemini-cli), then ask for `strategy-is-criteria`. |
| OpenClaw | [`/skill strategy-is-criteria`](docs/installation.md#openclaw) |
| OpenCode | Ask for [`strategy-is-criteria`](docs/installation.md#opencode). |
| Hermes Agent | [`/strategy-is-criteria`](docs/installation.md#hermes-agent) |
| Grok Bot | [Try the file in chat](docs/installation.md#grok-bot). You can then ask the Bot to save the workflow as a private skill called `strategy-is-criteria`. |
| Muse | [Attach the file in chat](docs/installation.md#muse) and ask Muse to apply it to your question. No skill installation needed. |

OpenClaw · `openclaw skills check` · [Custom `OPENCLAW_STATE_DIR`](docs/installation.md#openclaw)

## About the book

In *CRITERIA: 비즈니스 판단의 기준* (Korean for “Criteria for business decisions”), Joonmo Park and Eungang Choi introduce 100 ways to analyze a business decision. Strategy Is Criteria picks a method that fits your question and puts it to work with your numbers.

Take the [second café example](#strategy-is-criteria). Will 90 cups a day cover costs? At KRW 2,000 per cup in ingredients and packaging, the café breaks even at 80 cups. At KRW 2,500, it needs 96. The sales forecast hasn’t changed, but the supplier’s quote can change the decision.

You can use the entire skill without buying the book.

## Six decision stages, six framework domains

You can ask about one step, such as comparing suppliers, or work through a decision over several replies. To resume later, ask for the compact decision record, `strategy_state`, and include it with your next update.

<details>
<summary>How the skill uses its 100 frameworks</summary>

The six stages describe the work. Define the question, check the evidence, identify constraints, compare options, test the numbers, and set conditions for approval.

The six domains group the [100 frameworks](references/tool-index.md) by topic. Each framework has a short guide called a card. The skill uses up to three per reply.

| Domain | Cards |
|---|---|
| External environment and industry | [F001–F015](references/domain-1-external-industry.md) |
| Customers and markets | [F016–F035](references/domain-2-customer-market.md) |
| Capabilities and operations | [F036–F055](references/domain-3-capability-operations.md) |
| Organization and change | [F056–F070](references/domain-4-organization-change.md) |
| Finance and investment | [F071–F085](references/domain-5-finance-investment.md) |
| Problem solving and decisions | [F086–F100](references/domain-6-problem-decision.md) |

</details>

## Further reading

- [How the skill handles incomplete information](references/lay-path.md) · [Full instructions](SKILL.md)
- [Maintenance and tests](docs/maintaining.md)

<details>
<summary>Source, credits, and original example wording</summary>

The frameworks come from `criteria-business-judgment-frameworks-100-v2.55.pdf`. The repository excludes the PDF.

- Page count: 288
- `PDF viewer page = printed footer + 2`
- SHA-256 `ed3d001b685b1fb05f2c7878b0ea83f15ea0aaf8fb6f08fd494a33908289eb59`

The evaluation used synthetic personas from NVIDIA’s [Nemotron-Personas-Korea](https://huggingface.co/datasets/nvidia/Nemotron-Personas-Korea) and [Nemotron-Personas-USA](https://huggingface.co/datasets/nvidia/Nemotron-Personas-USA) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The datasets are available from those links.

The following excerpt summarizes Harborlight’s initial choice and the condition that would change it.

```text
Preferred: bounded pilot within the approved limit.
Reversal threshold: prefer hold if no confirmed activation path fits the six-week limit.
```

</details>

## License

Copyright (c) 2026 Joonmo Park, Eungang Choi

The [MIT License](LICENSE) covers the project's original skill instructions, framework guides, code, documentation and diagrams. You may use them commercially, modify, redistribute or sell them. Keep the copyright and permission notices in all copies or substantial portions.

The book is a separate work. Its manuscript, PDF, cover and page layout are not covered by this license. All rights in the book are reserved. See [book rights and third-party credits](NOTICE).
