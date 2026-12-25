# Output formats

Precedence: named-format, immediate-answer, and lay-person path rules override the generic output and `strategy_state` defaults.

The six-stage decision system and the 100 source-derived cards stay the only analysis. This page only chooses how to present artifacts that analysis already produced. It adds no card, no score, and no number. Attribution is in [NOTICE](../NOTICE). Do not import an outside renderer, brand system, or slide schema.

Always answer in the user's language. Follow [SKILL.md](../SKILL.md) for timing and [the plain-language path](lay-path.md) for wording. Show internal state only if requested.

Use the decision defaults below for decision requests only. For calculations, give the result without forcing a verdict. Deliver only what was requested.

## One verdict, two formats

For each decision, reuse one short line: **verdict — recommendation and binding reason**. State which condition is met, missing or failed without implying that anyone has granted or denied approval. Put supporting details in the body. The report opening, outline title 1 and first slide title must convey the exact same decision for the same action. In the same language copy the line verbatim, apart from slide numbering. For slides alone, decide once before writing titles.

- Proceed / 진행: identify the satisfied condition. Stop / 중단: name the demonstrated reason that rules out this action.
- Hold / 보류: use `보류 — [핵심 수치 1]와 [핵심 수치 2] 확인 후 결정`. Replace the slots with the actual missing measures, not guessed values. Example: `보류 — 하루 유료 주문 수와 월 고정비 확인 후 결정`. For one gap, name only that check, e.g. `보류 — 입점 허가 여부 확인 후 결정`. Never turn missing data into “열지 마세요”. This title overrides the full-sentence rule.
- Keep that verdict in the summary, notes and closing slide too. Do not recommend a different course just to sound decisive.

When translating or shortening, preserve what was measured, for whom and over what period. Keep the exact test for changing the decision: verifying a payment is not the same as verifying a first purchase. Preserve the source, units and uncertainty; a duration is not a calendar date.

## Format selection

Use the requested language, length and count instead of the defaults below, even for one slide. For titles only, stop after the titles: no menu, notes or body. An immediate request for an outline is not approval to expand it. For an approved outline or a complete deck requested now, skip the approval step.

If the user names a format, use it. If the user already named a format (written report or slide deck), never ask the format question again. Otherwise, when a choice is needed:

```text
Which output do you want?
1. Written report (Recommended)
2. Slide deck
```

Do not stop at “not enough data” when asked for an immediate answer. Show the requested format now, identify consequential gaps and leave unsupported rankings empty.

## Written report

Start a decision memo with the verdict line. In a one-page memo, show the decisive comparison, what would change the decision and one specific next check. Keep enough evidence to verify the recommendation without reopening the brief. For a combined request put the report before the outline or full deck, as applicable. Changing format is not a reason to redo the analysis.

## Slide deck

### Slide deck checklist

1. Once critical clarifications are resolved, show 5–7 numbered titles for approval. Do not expand the slides until approved unless asked for the complete deck now. Do not collapse the deck to 1 slide.
2. In the full deck, write Slide 1 through Slide N in one reply. Keep every approved slide. If evidence is missing, say what to check, not what you guess.
3. Use a concise action title and short bullets. The first slide is the executive summary: the shared verdict, decisive evidence or gap, what could change the answer and the next action. Later slides should demonstrate the deciding comparison or explain how to verify it, not repeat the summary. A heading, question or approval choice is not a conclusion.
4. Give attribution on each full slide, even when speaker notes are omitted. Name the source, pick one tag for each supported claim in the user's language, and group claims by tag on the source line, not as prefixes on bullets. English: `Speaker notes:`, `Source:`; fact, interpretation, estimate or counterevidence. Korean: `발표자 노트:`, `출처:`; 사실, 해석, 추정 or 반증. Use a brief speaker note unless asked to omit it.
5. End with a single evidence note in the user's language: what the judgment rests on and what is unverified. Do not end with an internal label such as `충실도 확인:`.

### Gaps and next action

Attribute inputs to their supplier. Identify exact calculations as derived, not independently verified; results based on estimates remain estimates. An observation is not a measured fact. A gap is not contrary evidence. A proposed action is not evidence.

Use `[확인 필요]` in Korean, `[To verify]` in English, or the localized equivalent. Do not substitute `?`, zero or a plausible amount. This also applies to a date that is still 미정. Keep unsupplied state values empty. Preserve estimates as estimates with a formula and sourced inputs.

Specify one check: what to obtain, where or from whom, and by when. An unset action date stays visible. Example: “매장 계산대의 결제 내역에서 취소분을 뺀 하루 주문 수를 집계하세요. 기한: [확인 필요].” Use the same action throughout.

### Comparison and decision conditions

When supported, show the strongest skeptic alternative, the base case and stress case. For each decision rule keep the metric, threshold, check timing and action if crossed. Distinguish a pending check from a confirmed failure. Never invent a cutoff, target, ranking or scenario to fill a slide.

### Before sending

Read just the titles in order. Can an executive tell what to do and why? Give each slide one distinct point. Move supporting arithmetic out of long headlines. Keep the evidence note on the last slide, separate from speaker notes.

Run a pre-delivery fidelity check. Compare the verdict and condition first, then the figures, sources, qualifiers, rankings and action. Check every slide for its source line. Correct drift against the analysis before delivery. If the underlying evidence conflicts, flag it rather than silently selecting a side. Never copy template text. A `.pptx` export is optional if the host supports it. Do not add `python-pptx` or another dependency.

### Outline approval

```text
Approve this outline before I write the slides.
1. Approve this outline (Recommended)
2. Reorder or drop a slide
3. Switch to a written report
```

## Korean

Number slides `슬라이드 1:`, `슬라이드 2:`, and so on. Pick one tag in Korean per claim. Use `근거 메모:` for the final evidence note. Only show the appropriate menu at the relevant step:

```text
어떤 형식으로 받을까요?
1. 보고서 (권장)
2. 슬라이드
```

```text
슬라이드를 쓰기 전에 이 개요를 확인해 주세요.
1. 이 개요로 진행 (권장)
2. 순서를 바꾸거나 장을 빼기
3. 보고서로 바꾸기
```
