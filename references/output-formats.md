# Output formats

Precedence: named-format, immediate-answer, and lay-person path rules override the generic output and `strategy_state` defaults.

The six-stage decision system and the 100 source-derived cards stay the only analysis. This page only chooses how to present artifacts that analysis already produced. It adds no card, no score, and no number. Attribution is in [NOTICE](../NOTICE). Do not import an outside renderer, brand system, or slide schema.

Always answer in the user's language. Follow [SKILL.md](../SKILL.md) for timing and [the plain-language path](lay-path.md) for wording.

- English request: English report and English deck. Proceed, Hold, or Stop. `Speaker notes:`, `Source:`. Gaps: `[To verify]` or `[TBD]`. Do not write `원` unless the user wrote Korean or used 원.
- Korean request: Korean report and Korean deck. 진행, 보류, or 중단. `발표자 노트:`, `출처:`. Gaps: `[확인 필요]`.

Do not print `strategy_state`, YAML, schema field names, or `analysis proposal:` in a report or a deck. `analysis proposal:` is not a source. A source is a real document, or `[확인 필요]` / `[To verify]` / `[TBD]`. A personal career question gets only the three-line checklist in SKILL.md, on the report turn and the deck turn.

## One verdict, two formats

For each decision, reuse one line: **verdict — condition**. The written report and the slide deck share the exact same verdict: Proceed, Hold or Stop (진행, 보류 or 중단). The report opening, outline title 1 and first slide title must convey the exact same decision for the same action. In the same language copy the line verbatim, apart from slide numbering. For slides alone, decide once before writing titles.

- Proceed / 진행: identify the satisfied condition. Stop / 중단: name the demonstrated reason that rules out this action.
- Hold / 보류: when required data is missing, Slide 1 uses a Hold action title, `Hold — verify [2 key numbers] before deciding` or `보류 — [핵심 수치 2개] 확인 후 결정`. Replace the slots with this decision's own missing measures, not guessed values and not a sample from these instructions. For one gap, name only that check. Never turn missing data into “No”, “Do not open”, “하지 마라”, “열지 마라”, or “열지 마세요”. This title overrides the full-sentence rule.
- Keep that verdict in the summary, notes and closing slide too. Do not recommend a different course just to sound decisive.

## Format selection

If the user names a format, use it. If the user already named a format (written report or slide deck), never ask the format question again. Otherwise, when a choice is needed:

```text
Which output do you want?
1. Written report (Recommended)
2. Slide deck
```

Do not stop at “not enough data” when asked for an immediate answer. Show the requested format now, identify consequential gaps and leave unsupported rankings empty.

## Written report

Start the one-page memo with the verdict line. Explain why, what would change the decision, and one specific next check. Include only supported analysis. For a combined request put the report before the outline or full deck, as applicable. Changing format is not a reason to redo the analysis.

## Slide deck

### Slide deck checklist

1. When the user asks for a slide deck, write Slide 1 through Slide N in that reply. Show 5–7 numbered titles and wait only if they asked for an outline first. Do not collapse the deck to 1 slide.
2. In the full deck, write Slide 1 through Slide N in one reply. Keep every approved slide. If evidence is missing, say what to check, not what you guess.
3. Use a concise action title and short bullets. The first slide is the executive summary: the shared verdict, the decisive evidence or gap, what could change the answer and the next action. Use implications for later titles. A heading, question or approval choice is not a conclusion.
4. Give attribution on each slide, even when speaker notes are omitted by request. Name the source, pick one tag for each supported claim in the user's language. English: `Speaker notes:`, `Source:`; fact, interpretation, estimate or counterevidence. Korean: `발표자 노트:`, `출처:`; 사실, 해석, 추정 or 반증. Use a brief speaker note unless asked to leave it empty. An observation is not a measured fact. A gap is not contrary evidence.
5. End with a single evidence note in the user's language: what the judgment rests on and what is unverified. Do not end with an internal label such as `충실도 확인:`.

### Gaps and next action

Use `[확인 필요]` in Korean, `[To verify]` or `[TBD]` in English, or the localized equivalent. Do not substitute `?`, zero or a plausible amount such as `800만 원`. This also applies to a date that is still 미정. Keep unsupplied state values empty. Preserve estimates as estimates with a formula and sourced inputs.

Specify one check: what to obtain, where or from whom, and by when. An unset action date stays visible. Name this decision's own measure. English: “Count [the missing measure] in [the record, or ask the person who has it]. Due: [TBD].” Korean: “그 수치가 있는 기록이나 담당자에게 확인하세요. 기한: [확인 필요].” Use the same action throughout.

### Comparison and decision conditions

When supported, show the strongest skeptic alternative, the base case and stress case. For each decision rule keep the metric, threshold, check timing and action if crossed. Never invent a cutoff, target, ranking or scenario to fill a slide.

### Before sending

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
