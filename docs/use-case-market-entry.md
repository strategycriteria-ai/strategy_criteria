# A Market-Entry Decision Across Two Turns

This walkthrough is fictional. The prompts identify user-supplied inputs and metadata; the responses keep those inputs separate from agent-authored analysis.

## Turn 1 — A launch question becomes a bounded decision

The commercial lead needs an answer before the next board review, not another market summary.

### Prompt

```text
Use $strategy-is-criteria to decide whether Harborlight Systems should enter the
North Coast market.

Evidence source: fictional user briefing.
Basis date: 2026-06-30.
Document date: not supplied.
Decision and next-action owner: fictional commercial lead.
Decision deadline: before the fictional board review after the six-week pilot.
Review date: the fictional board review after the six-week pilot.
Next-action due date: not supplied.

Fictional, user-supplied evidence:
- Eight buyer interviews and four signed letters of intent.
- No paid commitments.
- A channel partner estimates activation at 10–14 weeks.
- The board allows at most $60,000, two people, and six weeks for a pilot.
- The board will consider scaling after five paid commitments and verified delivery
  within 15 business days.

Use these user-supplied criteria:
- Paid demand: signed paid commitments; current value is four letters of intent
  and zero paid commitments; update when a commitment is signed or a letter is withdrawn.
- Channel readiness: confirmed channel activation time; current value is the
  10–14 week estimate; update when a partner confirms activation.
- Investment exposure: remain within $60,000, two people, and six weeks; update
  only if the board changes the limit.

Channel readiness is checked before authorization. The 15-business-day delivery
gate is measured during the pilot for a later scaling decision.

Compare a full launch, a bounded pilot, and a hold. Preserve counterevidence,
then return the required decision artifacts and compact strategy_state.
```

The agent uses F090 to turn the supplied options and board gates into an explicit, falsifiable pilot hypothesis. That construction is analysis, not user evidence. The figures and metadata remain user-supplied.

### Abbreviated response

#### Question

Analysis proposal: decide whether to authorize a North Coast entry by the supplied deadline. Test whether a bounded pilot can obtain paid-demand and delivery evidence within the board limit. Falsify the hypothesis if five paid commitments or delivery within 15 business days cannot be achieved.

#### Diagnosis

- `fact` — user: four letters of intent and zero paid commitments.
- `estimate` — user: channel activation will take 10–14 weeks.
- `counterevidence` — analysis: the estimate conflicts with the six-week learning window.
- `interpretation` — analysis: demand and delivery remain unresolved, so neither supports a full launch.

#### Conditions

Analysis proposal: confirm a channel activation path and measure delivery. Treat the supplied $60,000, two-person, six-week limit as the execution boundary.

#### Choice

Analysis proposal:

| Option | Position | Reason |
|---|---|---|
| Bounded pilot | Preferred | Creates paid-demand and delivery evidence within the supplied limit. |
| Hold | Second-best | Preserves resources if the evidence cannot be obtained in time. |
| Full launch | Not selected | Paid demand and delivery proof are absent. |

The three supplied criteria were fixed before comparison: paid demand, channel readiness, and investment exposure.

#### Valuation and verification

The supplied pilot ceiling is $60,000. No financial scenario or break-even value is populated because no revenue or unit-cost evidence was supplied. Reversal threshold — analysis proposal: prefer hold before authorization if no confirmed activation path fits the six-week limit. The supplied five-commitment and 15-business-day values remain scaling gates, not pilot-entry thresholds.

#### Execution and approval

- Analysis proposal: authorize the bounded pilot only after confirming an activation path within the six-week limit. Track paid commitments, partner activation, and measured delivery time.
- Owner and review values — supplied: the fictional commercial lead owns the decision and next action; review occurs at the fictional board review after the six-week pilot.
- Analysis proposal: produce one signed-customer evidence register. Its due date remains empty because none was supplied.

#### Replacement strategy state

```yaml
strategy_state:
  as_of: "2026-06-30"
  decision:
    question: "Whether to enter the fictional North Coast market."
    deadline: "Before the fictional board review after the six-week pilot."
  scope:
    target: "Harborlight North Coast entry"
    included: ["analysis proposal: buyer, channel, and board-gate evidence"]
    excluded: ["analysis proposal: unsupported market claims"]
  stage: "Execution and approval"
  hypotheses: ["analysis proposal: A bounded pilot can obtain paid-demand and delivery evidence."]
  falsification_conditions: ["analysis proposal: No confirmed activation path fits the six-week pilot limit.", "analysis proposal: At review, fewer than five paid commitments or delivery beyond 15 business days."]
  criteria:
    - name: "Paid demand"
      definition: "Signed paid commitments."
      value: "Four letters of intent; zero paid commitments."
      origin: "user"
      change_condition: "A commitment is signed or a letter is withdrawn."
    - name: "Channel readiness"
      definition: "Confirmed channel activation time."
      value: "10–14 week activation estimate."
      origin: "user"
      change_condition: "A partner confirms activation."
    - name: "Investment exposure"
      definition: "Remain within $60,000, two people, and six weeks."
      value: "$60,000, two people, six weeks."
      origin: "user"
      change_condition: "The board changes the limit."
  evidence:
    - label: "fact"
      claim: "Four fictional letters of intent and zero paid commitments."
      origin: "user"
      source: "fictional user briefing"
      document_date: ""
      basis_date: "2026-06-30"
    - label: "interpretation"
      claim: "Demand and delivery remain unresolved, so neither supports a full launch."
      origin: "analysis"
      source: "fictional user briefing"
      document_date: ""
      basis_date: "2026-06-30"
    - label: "estimate"
      claim: "Channel activation will take 10–14 weeks."
      origin: "user"
      source: "fictional user briefing"
      document_date: ""
      basis_date: "2026-06-30"
    - label: "counterevidence"
      claim: "The 10–14 week estimate conflicts with the six-week learning window."
      origin: "analysis"
      source: "fictional user briefing"
      document_date: ""
      basis_date: "2026-06-30"
  diagnostic_map: ["analysis proposal: Demand and delivery remain unresolved."]
  conditions: ["analysis proposal: Confirm partner activation and measure delivery."]
  responsibilities: ["Fictional commercial lead is the supplied next-action owner."]
  options: ["full launch", "bounded pilot", "hold"]
  recommendation:
    preferred: "analysis proposal: bounded pilot"
    second_best: "analysis proposal: hold"
  assumptions: ["analysis proposal: Letters of intent may convert during the fictional pilot."]
  financial_scenarios: []
  bep: ""
  reversal_thresholds: ["analysis proposal: Prefer hold if no confirmed activation path fits the six-week limit."]
  approval_conditions: ["Stay within $60,000, two people, and six weeks.", "analysis proposal: Confirm activation fits the six-week limit before release.", "Scale only after five paid commitments and verified delivery within 15 business days."]
  early_signals: ["analysis proposal: paid commitments", "analysis proposal: partner activation", "analysis proposal: measured delivery time"]
  review_date: "Fictional board review after the six-week pilot."
  current_response_framework_ids: ["F090"]
  next_action:
    artifact: "analysis proposal: Signed-customer evidence register"
    owner: "fictional commercial lead"
    due: ""
  changed: []
  stable:
    - item: "Investment exposure"
      value: "$60,000, two people, six weeks"
```

## Turn 2 — New evidence changes the decision

Two fictional weeks later, the commercial lead submits the replacement state with new user-supplied evidence.

### Prompt

```text
Update the decision using the attached strategy_state.

Evidence source: fictional user briefing.
Basis date: 2026-07-14.
Document date: not supplied.
Decision and next-action owner: fictional commercial lead.
Decision deadline: the fictional board review at the end of the original six-week window.
Review date: the same board review, four fictional weeks from this basis date.
Next-action due date: not supplied.

Fictional, user-supplied evidence:
- Two letters of intent were withdrawn after procurement review.
- The channel partner confirmed a 45-day activation time.
- An alternative partner estimates activation could take 30 days but has not made
  an offer.
- The $60,000, two-person, six-week limit is unchanged.
- Existing compliance approval remains valid.
- The three criteria retain their supplied definitions and change conditions from
  the state.

Show Changed and Stable values, the affected decision, and a replacement state.
```

### Abbreviated response

#### Diagnosis

- `fact` — user: two letters of intent were withdrawn, paid commitments remain zero, and the channel partner confirmed 45-day activation.
- `estimate` — user: an alternative partner estimates 30-day activation but has made no offer.
- `interpretation` — analysis: the withdrawals and confirmed 45-day activation favor hold.
- `counterevidence` — analysis: the unverified 30-day estimate weakens the claim that no feasible activation path exists.

#### Conditions

Analysis proposal: do not reopen the pilot until a confirmed activation path fits the supplied six-week limit.

#### Choice

##### Changed

- User evidence: paid demand changed from four to two fictional letters of intent; paid commitments remain zero.
- User evidence: activation moved from a 10–14 week estimate to a confirmed 45 days.
- Analysis: both changes weaken the pilot and favor hold.

##### Stable

- The supplied board limit remains $60,000, two people, and six weeks.
- The comparison set remains full launch, bounded pilot, and hold.
- Existing fictional compliance approval remains valid.

Analysis proposal: change the preferred choice from bounded pilot to hold. Keep a bounded pilot as second-best only if a confirmed activation path fits the unchanged limit.

#### Valuation and verification

No financial scenario or break-even value is populated because no revenue or unit-cost evidence was supplied. Reversal threshold — analysis proposal: reconsider hold if a confirmed activation path fits the six-week limit. No paid-demand threshold for pilot reentry is supplied, so none is added.

#### Execution and approval

- Analysis proposal: release no pilot resources while hold remains preferred.
- Owner and review values — supplied: the fictional commercial lead remains the decision and next-action owner; review occurs at the same fictional board review.
- Analysis proposal: produce one register of withdrawal reasons and alternative activation evidence. Its due date remains empty because none was supplied.

#### Replacement strategy state

```yaml
strategy_state:
  as_of: "2026-07-14"
  decision:
    question: "Whether to enter the fictional North Coast market."
    deadline: "Fictional board review at the six-week window end."
  scope:
    target: "Harborlight North Coast entry"
    included: ["analysis proposal: current decision evidence"]
    excluded: ["analysis proposal: unsupported claims"]
  stage: "Execution and approval"
  hypotheses: ["analysis proposal: A later bounded pilot remains possible."]
  falsification_conditions: ["analysis proposal: No confirmed activation path fits six weeks.", "analysis proposal: At review, fewer than five paid commitments or delivery beyond 15 business days."]
  criteria:
    - name: "Paid demand"
      definition: "Signed paid commitments."
      value: "Two letters of intent; zero paid commitments."
      origin: "user"
      change_condition: "A commitment is signed or a letter is withdrawn."
    - name: "Channel readiness"
      definition: "Confirmed channel activation time."
      value: "45-day confirmed activation."
      origin: "user"
      change_condition: "A partner confirms activation."
    - name: "Investment exposure"
      definition: "Remain within $60,000, two people, and six weeks."
      value: "$60,000, two people, six weeks."
      origin: "user"
      change_condition: "The board changes the limit."
  evidence:
    - label: "fact"
      claim: "Two letters were withdrawn; paid commitments remain zero; activation is 45 days."
      origin: "user"
      source: "fictional user briefing"
      document_date: ""
      basis_date: "2026-07-14"
    - label: "interpretation"
      claim: "The withdrawals and 45-day activation favor hold."
      origin: "analysis"
      source: "fictional user briefing"
      document_date: ""
      basis_date: "2026-07-14"
    - label: "estimate"
      claim: "An alternative partner estimates a 30-day activation but has made no offer."
      origin: "user"
      source: "fictional user briefing"
      document_date: ""
      basis_date: "2026-07-14"
    - label: "counterevidence"
      claim: "The 30-day estimate weakens the no-feasible-path claim."
      origin: "analysis"
      source: "fictional user briefing"
      document_date: ""
      basis_date: "2026-07-14"
  diagnostic_map: ["analysis proposal: Demand and timing favor hold."]
  conditions: ["analysis proposal: Confirm activation within six weeks before reopening."]
  responsibilities: ["Fictional commercial lead is the supplied next-action owner."]
  options: ["full launch", "bounded pilot", "hold"]
  recommendation:
    preferred: "analysis proposal: hold"
    second_best: "analysis proposal: bounded pilot if activation fits"
  assumptions: ["analysis proposal: The 30-day estimate may become a confirmed offer."]
  financial_scenarios: []
  bep: ""
  reversal_thresholds: ["analysis proposal: Reconsider hold if confirmed activation fits six weeks."]
  approval_conditions: ["Stay within $60,000, two people, and six weeks.", "analysis proposal: Release no resources while hold remains preferred.", "Scale only after five paid commitments and verified delivery within 15 business days."]
  early_signals: ["analysis proposal: withdrawal reasons", "analysis proposal: alternative activation offer"]
  review_date: "Fictional board review four weeks after the basis date."
  current_response_framework_ids: []
  next_action:
    artifact: "analysis proposal: Lost-intent and partner-delay evidence register"
    owner: "fictional commercial lead"
    due: ""
  changed:
    - item: "Paid demand"
      old_value: "Four letters of intent; zero paid commitments."
      new_value: "Two letters of intent; zero paid commitments."
      evidence: "Two fictional withdrawals after procurement review."
      decision_effect: "analysis proposal: Changes preferred choice to hold."
    - item: "Activation time"
      old_value: "10–14 week estimate."
      new_value: "45-day confirmed activation."
      evidence: "Fictional channel confirmation."
      decision_effect: "analysis proposal: Exceeds six weeks."
  stable:
    - item: "Investment exposure"
      value: "$60,000, two people, six weeks"
    - item: "Compliance approval"
      value: "Valid"
```

The replacement state contains current decision values only. Changed values explain the transition; Stable values preserve the governing conditions. It does not append a transcript.

Return to the [README](../README.en.md), install another runtime with the [installation guide](installation.md), or inspect the [maintenance contract](maintaining.md).
