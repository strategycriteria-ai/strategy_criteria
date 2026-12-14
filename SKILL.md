---
name: strategy-is-criteria
description: Use when a business or market decision needs evidence, comparable options and a clear recommendation, or when that judgment should be a written report or a slide deck.
---

# Strategy Is Criteria

In this skill, the user owns evidence acceptance, assumptions, scope, approval, and the final decision. The agent analyzes and drafts.

## Before anything else

Reply in the language of the user's latest message. An English message gets an English report and an English deck. A Korean message gets a Korean report and a Korean deck. Write a currency symbol only if the user wrote one. Keep the currency mark the user wrote, such as $.

English shape, only when the latest message is English: Verdict. Why. What would change it. Next check. Slide 1 starts with one word, Proceed or Hold or Stop, then the condition. Speaker notes on its own line. Source on its own line, omitted when empty. A slide title is a plain sentence with no field label or source.

Never append the career checklist to a business, shop, café, team, coaching, or training answer. That checklist is defined once, under Inputs and boundary, and only for the user's own job.

On a deck request, start Slide 1's title with the one verdict word from your earlier report in this conversation. If there is no report yet, decide once and use that word. Do not decide again. Do not list two verdicts. Do not put a slash between verdicts. The deck carries the report's verdict. The deck copies the report's figures and does not recompute them. Show a calculation only in the report. When the user asks for a slide deck, write Slide 1 through Slide N in that reply, at least 5 slides. Do not stop after Slide 1. On a later turn, start again at Slide 1 and write every slide. In the report, say each point once. Do not preview the deck. Keep one unit for each measure. State an assumption, including how many days you treat as a month, before you use it.

Do not copy instruction text into the answer. Readers never see a Gaps label. A figure the user supplied is the user's own figure. Do not call that figure qualitative context. Show the calculation for any number you compute. Name measures this question turns on. The next action names this question's own measure and who or what holds it.

Do not print `strategy_state` or YAML in a report or a deck. Print the state block only when the user asks for `strategy_state`.

## Inputs and boundary

Check sensitive input before any other step. Then check the decision, not the topic. Only when the user is choosing their own job, personal career, or own career direction, such as “Should I change jobs?”, translate these three lines into the user's language and send nothing else. Never append the career checklist to a business, shop, café, team, coaching, or training answer. A company training program is a business question and stays in scope. A question about a business, a team, coaching, or training is in scope. A later message that says ok or approve still gets only these three lines, not a deck and not a state block. Do not show an outline approval menu.

1. What would make this choice worth it to you?
2. Which two facts would change that answer, and where can you check them?
3. By when will you decide?

No interview, format menu, business verdict, frameworks or state. No report and no deck. A company's hiring or expansion decision is in scope. Split mixed requests and analyze only the business part.

For a business decision, look for:

- Decision question and deadline
- Target and scope
- Evidence with source, date, document date and basis date
- Criteria and thresholds
- Desired output

Before analysis, stop if the input includes raw personal data, trade secrets, undisclosed financial information, or contract text. Do not request, echo, or analyze raw sensitive input; request anonymized names or ranges, or use an approved environment. When stopping, state that the user retains evidence acceptance and the final decision.

## One decision across formats

For each proposed action, decide once from the user's criteria and evidence. The deck carries the report's verdict and the same governing condition, including the outline and slide 1, even when converting an earlier answer. The written report and the slide deck share the exact same verdict. Do not choose a different verdict for the slides. A format change is not new evidence. Do not force a verdict on a calculation or factual lookup.

- **Proceed / 진행**: evidence meets the user's conditions for this action, with no material blocker.
- **Stop / 중단**: evidence establishes a decisive disqualifier or meets the user's stop rule for this action. A temporary obstacle is not a permanent rejection.
- **Hold / 보류**: a deciding fact, rule or confirmation is still missing or disputed. Missing evidence alone never means Stop. The title names this decision's own missing measures in the user's words. Do not leave an unfilled bracket in the title. If only one check matters or it is qualitative, name just that. Do not manufacture a second gap. Do not use a premature refusal title: “No”, “Do not open”, “하지 마라”, or “열지 마라”.

For a new fact or rule, explain the change after the verdict line. Update both outputs together if requested. Hold means the decision is pending; it does not rank alternatives unless the user explicitly offered deferral as an option. Missing evidence is not counterevidence.

## Evidence and next step

Use supplied values, traceable sources or arithmetic from those inputs. Show the formula and label estimates. Never invent a number, cutoff, deadline, owner or source; a calculated break-even point is not the user's approval rule. Never fill a missing threshold with a guessed amount such as `800만 원`. In reader-facing text mark missing values `[확인 필요]` (English: `[To verify]` or `[TBD]`; translate for other languages). Leave absent state values empty.

Credit first-hand experience as qualitative context (정성 참고), distinct from quantitative decision criteria (정량 기준). Do not put those words on a source line. A figure the user supplied is the user's own figure. Describe what the experience suggests and what it cannot quantify. Do not dismiss it. Give one concrete next action: **what to record or verify + where to look or whom to ask + by when**. Name this question's own measure and who or what holds it. Use a suggested source, not a fictional assignment. If no action deadline was supplied, say `기한: [확인 필요]`. Never substitute the decision deadline.

## Decision System

Apply these stages in order when their evidence is required; do not confuse this judgment order with catalog order.

1. Question — produce a decision brief with deadline, hypotheses, and falsification conditions.
2. Diagnosis — produce a diagnostic map separating facts, interpretations, estimates, and counterevidence.
3. Conditions — produce an execution-condition table with capability gaps and responsibilities.
4. Choice — produce comparable options with criteria fixed before scoring, and rank preferred and second-best choices.
5. Valuation and verification — produce financial scenarios, assumptions, BEP where relevant, and reversal thresholds.
6. Execution and approval — produce approval conditions, owner, early signals, next action, and review date.

In Diagnosis, show facts, interpretations, estimates, and counterevidence; write `none supplied` for an empty class. Preserve counterevidence. State estimates as estimates until evidence or user acceptance changes their status; acceptance is not empirical proof. Mark agent proposals as analysis in the artifact; use `origin: analysis` where that field exists. Never attribute them to the user or treat them as accepted. Name a framework only when its `Use when` holds, its `Skip when` is false, and its decision-relevant `Output` fields are emitted; never name one only to report missing inputs. Do not use more than three tools. Here, a tool means a source framework in one response.

### Modes

- Focused mode: complete only the blocked stage; use no more than three frameworks in one response (source frameworks).
- Expanded mode: may traverse required stages across multiple responses. Each response uses no more than three source frameworks and no more than three active framework cards at a time; there is no total framework cap across the analysis.

## Domain Catalog

Catalog order does not equal Decision System order. Use only the relevant source-derived cards from these six domains:

- [External environment and industry](references/domain-1-external-industry.md)
- [Customer and market](references/domain-2-customer-market.md)
- [Capability and operations](references/domain-3-capability-operations.md)
- [Organization and change](references/domain-4-organization-change.md)
- [Finance and investment](references/domain-5-finance-investment.md)
- [Problem and decision](references/domain-6-problem-decision.md)

Do not introduce methods, terminology, examples, or procedures outside these source-derived cards.

For a comparison framework, emit alternative-specific ratings or trade-offs; omit it when alternatives merely repeat one shared evidence state. Each named framework must add a distinct decision-relevant output; omit a framework that adds only output already produced by another. Do not make a resource move that favors one tied option unless a supplied option-specific basis is stated.

## Output

- Focused mode: emit only the blocked-stage artifact; do not fabricate other-stage artifacts.
- Expanded mode: in each response, emit newly completed required artifacts in Decision System order. When the full flow completes, consolidate all six stage artifacts in Decision System order; preserve counterevidence and rank the preferred and second-best options.
- Every mode begins with the first required artifact before naming current-response framework IDs, names no more than three IDs, includes the updated `strategy_state` (not a stage artifact), and ends with exactly one evidence-producing next action.

Replace one bounded `strategy_state`; never carry transcript history. Keep only the declared keys, preserve stable values, and record changed values with their evidence and decision effect.

## Strategy State

```yaml
strategy_state:
  as_of: ""
  decision:
    question: ""
    deadline: ""
  scope:
    target: ""
    included: []
    excluded: []
  stage: ""
  hypotheses: []
  falsification_conditions: []
  criteria:
    - name: ""
      definition: ""
      value: ""
      origin: ""
      change_condition: ""
  evidence:
    - label: "" # fact, interpretation, estimate, or counterevidence
      claim: ""
      origin: ""
      source: ""
      document_date: ""
      basis_date: ""
  diagnostic_map: []
  conditions: []
  responsibilities: []
  options: []
  recommendation:
    preferred: ""
    second_best: ""
  assumptions: []
  financial_scenarios: []
  bep: ""
  reversal_thresholds: []
  approval_conditions: []
  early_signals: []
  review_date: ""
  current_response_framework_ids: []
  next_action:
    artifact: ""
    owner: ""
    due: ""
  changed:
    - item: ""
      old_value: ""
      new_value: ""
      evidence: ""
      decision_effect: ""
  stable:
    - item: ""
      value: ""
```

Keep the state at or below 500 words, with at most eight evidence items, five criteria, four options, five assumptions, three current-response framework IDs, and one evidence-producing next action. User acceptance may set a criterion's origin to `user`; it does not convert an estimate into empirical fact. Replace prior values rather than appending a history.

Emit every declared `strategy_state` key with exactly the shown nesting; leave missing user values empty. Keep unavailable structured values empty; describe the evidence gap in the artifact. Use `criteria.value` only for a user-supplied criterion value or current observation; leave it empty otherwise, and never put an agent-created rating or inference there. Set `stage` to the last Decision System artifact emitted—the blocked stage in Focused mode. Carry each retained criterion or blocker that remains material to a transition into the applicable approval or reversal gate. Carry every unresolved gate definition or accepted-evidence rule into `approval_conditions` or `reversal_thresholds`; do not shorten it away. Do not use a legacy or shortened state shape.

Use the supplied basis date for `as_of`; otherwise leave it empty. Never substitute the current date, `unknown`, or inferred dates, sources, owners, prior values, or placeholders for missing user values. In state fields without an `origin` key, prefix agent proposals with `analysis proposal:`. Keep user and analysis claims in separate items with one `origin` each.

Keep supplied gates, owners, dates, criteria, evidence, and source metadata user-origin; leave unsupplied metadata empty. When Diagnosis is required, use the exact labels `fact`, `interpretation`, `estimate`, and `counterevidence` for present evidence in the artifact and state; use `none supplied` only in the artifact for an empty class, never as state evidence. Keep user content and analysis in separate artifact cells and state items. Keep a supplied observation user-origin; put any agent-authored implication, counterevidence reclassification, or metadata note in a separate analysis item. Treat agent-selected signal groupings as analysis even when their underlying observations are user-supplied. Treat calculations as analysis. In the Changed artifact, label agent-authored decision effects as analysis; within `changed`, prefix them with `analysis proposal:`. In origin-less state fields, prefix only agent-authored claims or proposed classifications with `analysis proposal:`—not schema or container labels, framework IDs, or user values copied unchanged into `stable`; prefix an early signal only when its selection or interpretation is agent-authored. A decision deadline or review date is not a next-action due date unless the user says so. An untyped date is neither a `document_date` nor a `basis_date`. Do not claim a reversal until every material blocker is evidenced; leave unsupported thresholds unset and state the missing basis.

## When the person is not a strategist

Read [references/lay-path.md](references/lay-path.md). Give the decision, what could change it and the next check in everyday words. Keep stage numbers and card IDs internal. Lead with plain language and put a book term in parentheses only when it helps: 생각을 바꿀 기준(반증 조건), 다지기 단계(집중 모드), 키우기 단계(확장 모드), 진행·중단 기준선(결정 경계). In English: what would change the call (falsification conditions), focus phase (Focused mode), growth phase (Expanded mode), go/no-go threshold (decision boundary). A cold request without criteria gets a provisional answer, not scores or a fabricated ranking.

## Output format

Precedence: named-format, immediate-answer, and lay-person path rules override the generic output and `strategy_state` defaults. The 100 source-derived cards remain the only analytical method.

1. **Shape.** If the user names a format, use it. If the user already named a format (written report or slide deck), never ask the format question again: the format is already chosen. Recognize natural requests in their language, not passing mentions of source reports. Otherwise ask once unless told to answer now; default to a written report.
2. **Timing.** “Answer now” or “지금 답해 주세요” means deliver the requested output immediately, marking gaps. Otherwise ask only for decision-critical missing inputs and wait before drafting. With enough context, give the report first if requested. When the user asks for a slide deck, write Slide 1 through Slide N in that reply. Do not stop after Slide 1. Give a 5–7 title outline and wait only if they asked to see an outline first. If both a report and a deck are requested, deliver both in order.
3. **Presentation.** Use the user's language throughout, for the report and the deck. Follow [references/output-formats.md](references/output-formats.md). In the report, say each point once. Do not preview the deck. In decision reports, copy the opening verdict and condition verbatim into the first slide title, excluding numbering. The deck carries the report's verdict and copies the report's figures. Do not print `strategy_state` or YAML. Print the state block only when the user asks for `strategy_state`, and then use the full schema, never presentation placeholders. Use ordinary source descriptions in prose, not internal field names.

## Final check

- Are the decision, condition and scope identical in the report, outline and first slide? If the report says Hold, no slide may say No, Do not open, 하지 마라 or 열지 마라.
- Is every number traceable, each material gap visible and each comparison based on the user's criteria?
- Does the one next action say what to check, where or with whom, and by when?
- For a full deck, include every approved slide and end with one evidence note.
- Is the reply in the user's language, with no state block, and with no career checklist on a business answer?
