# Output formats

Precedence: named-format, immediate-answer, and lay-person path rules override the generic output and `strategy_state` defaults.

The six-stage decision system and the 100 source-derived cards stay the only analysis. This page only chooses how to present artifacts that analysis already produced. It adds no card, no score, and no number. Attribution is in [NOTICE](../NOTICE). Do not import an outside renderer, brand system, or slide schema.

Always answer in the user's language. Follow [SKILL.md](../SKILL.md) for timing and [the plain-language path](lay-path.md) for wording.

Reply in the language of the user's latest message. An English message gets an English report and an English deck. A Korean message gets a Korean report and a Korean deck. Write a currency symbol only if the user wrote one. Keep the currency mark the user wrote, such as $.

English shape, only when the latest message is English: Verdict. Why. What would change it. Next check. Slide 1 starts with one word, Proceed or Hold or Stop, then the condition. Speaker notes on its own line. Source on its own line, omitted when empty. A slide title is a plain sentence with no field label or source.

On a deck request, start Slide 1's title with the one verdict word from the report. If there is no report yet, decide once and use that word. Do not decide again. Do not list two verdicts. Do not put a slash between verdicts. The deck carries the report's verdict. The deck copies the report's figures and does not recompute them. Show a calculation only in the report. A deck reply writes at least 5 slides. Do not stop after Slide 1.

Do not copy instruction text into the answer. Readers never see a Gaps label. A figure the user supplied is the user's own figure. Show the calculation for any number you compute. Name measures this question turns on. Never append the career checklist to a business answer. That checklist is defined once in SKILL.md.

Do not print `strategy_state` or YAML in a report or a deck.

## One verdict, two formats

For each decision, reuse one line: **verdict — condition**. The deck carries the report's verdict. The written report and the slide deck share the exact same verdict. The report opening, outline title 1 and first slide title must convey the exact same decision for the same action. In the same language copy that one verdict line verbatim, apart from slide numbering. Do not choose a different verdict when you write the slides.

- Proceed / 진행: identify the satisfied condition. Stop / 중단: name the demonstrated reason that rules out this action.
- Hold / 보류: when required data is missing, the title names this decision's own missing measures in the user's words. Do not leave an unfilled bracket in the title. For one gap, name only that check. Never turn missing data into “No”, “Do not open”, “하지 마라”, “열지 마라”, or “열지 마세요”. This title overrides the full-sentence rule.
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

Start the one-page memo with the verdict line. Explain why, what would change the decision, and one specific next check. Include only supported analysis. In the report, say each point once. Do not preview the deck. For a combined request put the report before the full deck. Changing format is not a reason to redo the analysis.

## Slide deck

### Slide deck checklist

1. When the user asks for a slide deck, write Slide 1 through Slide N in that reply. Do not stop after Slide 1. Do not send only a title list. Show 5–7 numbered titles and wait only if they asked for an outline first. Do not collapse the deck to 1 slide.
2. In the full deck, write Slide 1 through Slide N in one reply. Keep every approved slide. If evidence is missing, say what to check, not what you guess.
3. Use a concise action title and short bullets. The first slide is the executive summary: the shared verdict, the decisive evidence or gap, what could change the answer and the next action. Use implications for later titles. A heading, question or approval choice is not a conclusion.
4. Give attribution on each slide, even when speaker notes are omitted by request. Name the source, pick one tag for each supported claim in the user's language. On an English note line only, write Speaker notes: and Source:. On a Korean note line only, write 발표자 노트: and 출처:. Never put those words in a title. Omit a source line when it would be empty. Use a brief speaker note unless asked to leave it empty. An observation is not a measured fact. A gap is not contrary evidence. The evidence tags remain fact, interpretation, estimate, and counterevidence in English, and 사실, 해석, 추정, or 반증 in Korean.
5. End with a single evidence note in the user's language: what the judgment rests on and what is unverified. Do not end with an internal label such as `충실도 확인:`.

### Missing numbers and the next check

Use `[확인 필요]` in Korean, `[To verify]` or `[TBD]` in English, or the localized equivalent. Do not substitute `?`, zero or a plausible amount such as `800만 원`. This also applies to a date that is still 미정. Keep unsupplied state values empty. Preserve estimates as estimates with a formula and sourced inputs.

Specify one check: what to obtain, where or from whom, and by when. An unset action date stays visible as a gap mark in the user's language. Name this question's own measure and who or what holds it. Do not copy a sentence from these instructions. Use the same action throughout.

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
