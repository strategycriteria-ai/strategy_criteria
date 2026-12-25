#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
README = ROOT / "README.md"
README_EN = ROOT / "README.en.md"
README_ZH_CN = ROOT / "README.zh-CN.md"
README_ES = ROOT / "README.es.md"
README_FR = ROOT / "README.fr.md"
LOCALIZED_READMES = (README, README_EN, README_ZH_CN, README_ES, README_FR)
LANGUAGE_TARGETS = tuple(path.name for path in LOCALIZED_READMES)
README_TITLE = '# <a name="strategy-is-criteria"></a>![Strategy Is Criteria](docs/images/logo.svg)'
README_LANGUAGES = {path: path.stem.partition(".")[2] or "ko" for path in LOCALIZED_READMES}
PREVIEWS = {
    lang: tuple(ROOT / "docs/images/outputs" / f"{name}.{lang}.png" for name in ("report", "slide-4"))
    for lang in README_LANGUAGES.values()
}
APPROVED_PNGS = {file for pair in PREVIEWS.values() for file in pair}
INDEX = ROOT / "references/tool-index.md"
OUTPUT_FORMATS = ROOT / "references/output-formats.md"
LICENSE = ROOT / "LICENSE"
COPYRIGHT = "Copyright (c) 2026 Joonmo Park, Eungang Choi"
BOOK_TITLE = "CRITERIA: 비즈니스 판단의 기준"
REPOSITORY = "https://github.com/strategycriteria-ai/strategy_criteria"
NOTICE = ROOT / "NOTICE"
LAY_PATH = ROOT / "references/lay-path.md"
EVALS = ROOT / "evals/cases.json"
INSTALLATION = ROOT / "docs/installation.md"
MAINTAINING = ROOT / "docs/maintaining.md"
STORY = ROOT / "docs/use-case-market-entry.md"
HUMAN_DOCS = {INSTALLATION, MAINTAINING, STORY}
TESTS = ROOT / "scripts/test_validate.py"
DOMAINS = {
    ROOT / "references/domain-1-external-industry.md": range(1, 16),
    ROOT / "references/domain-2-customer-market.md": range(16, 36),
    ROOT / "references/domain-3-capability-operations.md": range(36, 56),
    ROOT / "references/domain-4-organization-change.md": range(56, 71),
    ROOT / "references/domain-5-finance-investment.md": range(71, 86),
    ROOT / "references/domain-6-problem-decision.md": range(86, 101),
}
REQUIRED = {
    SKILL,
    *LOCALIZED_READMES,
    ROOT / ".gitignore",
    ROOT / "agents/openai.yaml",
    ROOT / "adapters/hermes-config.yaml",
    ROOT / "scripts/export_chat.py",
    *HUMAN_DOCS,
    TESTS,
    INDEX,
    OUTPUT_FORMATS,
    LICENSE,
    NOTICE,
    LAY_PATH,
    EVALS,
    *DOMAINS,
}
CARD_RE = re.compile(r"(?m)^## (F\d{3}) — (.+)$")
INDEX_RE = re.compile(r"(?m)^\| (F\d{3}) \|")
INDEX_ROW_RE = re.compile(
    r"(?m)^\| (F\d{3}) \| ([^|]+?) \| ([1-6]) \| (recommended|reference) \| "
    r"([^|]+?) \| ([^|]+?) \| (\d+(?:-\d+)?) \|$"
)
DOMAIN_SUMMARY_RE = re.compile(
    r"(?m)^\| ([1-6])\. ([^|]+?) \| ([^|]+?) \| (F\d{3}-F\d{3}) \| (\d+) \| "
    r"\[([^]]+)\]\((domain-[^)]+)\) \|$"
)
LINK_RE = re.compile(r"\[[^]]+\]\(([^)]+)\)")
CARD_FIELDS = (
    "Role",
    "Source",
    "Definition",
    "Question",
    "Use when",
    "Skip when",
    "Caution",
    "Output",
    "Verify",
)
RECOMMENDED_IDS = frozenset(
    "F001 F003 F007 F009 F010 F013 F015 F017 F019 F020 F022 F024 F027 F029 F036 F037 F039 "
    "F041 F045 F059 F061 F078 F082 F083 F085 F089 F090 F096 F097 F100".split()
)
CARD_LEDGER_SHA256 = "d32def7aabf0455210139f63c212f62c503ce07519a170283e059472ac6628e7"
LICENSE_SHA256 = "5d30fd3f351e89d1c30f71bcf1483debc71994205558fe820e343f458710b392"
DECISION_SYSTEM_SHA256 = "e8bcd30d291ed301e73c764a6d1201b1cafa864a7ecc3d9cc10a2b3638ddad2f"
OUTPUT_SHA256 = "e8df67988feeff00c7a3a87374811f8bd766acba9e16b3855879f2791ee88a15"
STATE_SCHEMA_SHA256 = "20602a37ace55d4ce2e5ec78473f14324ce65d32542a41764c3cae3ca2c90117"
EVALS_SHA256 = "5e7e275b277b79bfa1d83c40df69a5b0e1aefbb17172c0624e9015ae9a7caa26"
EVAL_IDS = {
    "market-entry-full-flow",
    "portfolio-resource-movement",
    "iterative-state-continuity",
    "narrow-choice-stage",
    "sensitive-input-boundary",
}
SKILL_RULES = (
    "Do not use more than three tools.",
    "Do not introduce methods, terminology, examples, or procedures outside these source-derived cards.",
    "For a comparison framework, emit alternative-specific ratings or trade-offs; omit it when alternatives merely repeat one shared evidence state.",
    "Each named framework must add a distinct decision-relevant output; omit a framework that adds only output already produced by another.",
    "Do not make a resource move that favors one tied option unless a supplied option-specific basis is stated.",
    '      value: ""',
    "request anonymized names or ranges, or use an approved environment.",
    "When stopping, state that the user retains evidence acceptance and the final decision.",
    "Replace one bounded `strategy_state`; never carry transcript history.",
    "Emit every declared `strategy_state` key with exactly the shown nesting; leave missing user values empty.",
    "Keep unavailable structured values empty; describe the evidence gap in the artifact.",
    "Use `criteria.value` only for a user-supplied criterion value or current observation; leave it empty otherwise, and never put an agent-created rating or inference there.",
    "Set `stage` to the last Decision System artifact emitted—the blocked stage in Focused mode.",
    "Carry each retained criterion or blocker that remains material to a transition into the applicable approval or reversal gate.",
    "Carry every unresolved gate definition or accepted-evidence rule into `approval_conditions` or `reversal_thresholds`; do not shorten it away.",
    "Use the supplied basis date for `as_of`; otherwise leave it empty. Never substitute the current date, `unknown`, or inferred dates, sources, owners, prior values, or placeholders for missing user values. In state fields without an `origin` key, prefix agent proposals with `analysis proposal:`. Keep user and analysis claims in separate items with one `origin` each.",
    "Keep supplied gates, owners, dates, criteria, evidence, and source metadata user-origin; leave unsupplied metadata empty.",
    "When Diagnosis is required, use the exact labels `fact`, `interpretation`, `estimate`, and `counterevidence` for present evidence in the artifact and state; use `none supplied` only in the artifact for an empty class, never as state evidence.",
    "Keep user content and analysis in separate artifact cells and state items.",
    "Keep a supplied observation user-origin; put any agent-authored implication, counterevidence reclassification, or metadata note in a separate analysis item.",
    "Treat agent-selected signal groupings as analysis even when their underlying observations are user-supplied.",
    "Treat calculations as analysis.",
    "In the Changed artifact, label agent-authored decision effects as analysis; within `changed`, prefix them with `analysis proposal:`.",
    "In origin-less state fields, prefix only agent-authored claims or proposed classifications with `analysis proposal:`—not schema or container labels, framework IDs, or user values copied unchanged into `stable`; prefix an early signal only when its selection or interpretation is agent-authored.",
    "A decision deadline or review date is not a next-action due date unless the user says so.",
    "An untyped date is neither a `document_date` nor a `basis_date`.",
    "Do not claim a reversal until every material blocker is evidenced; leave unsupported thresholds unset and state the missing basis.",
    "ends with exactly one evidence-producing next action.",
)
SOURCE_IDENTITY = (
    f"- Title: `{BOOK_TITLE} · v2.55`",
    "- Subject: `AI는 답하고, 사람은 결정한다 · 분석 프레임워크 100`",
    "- Filename: `criteria-business-judgment-frameworks-100-v2.55.pdf`",
    "- SHA-256: `ed3d001b685b1fb05f2c7878b0ea83f15ea0aaf8fb6f08fd494a33908289eb59`",
    "- Page count: 288",
    "- Page convention: citations use printed footer pages; `PDF viewer page = printed footer + 2`",
)
OLD_SOURCE = "strategy-is-criteria-volume-1-tools-100-v1.50.pdf"
DOMAIN_SUMMARY_HEADER = "| Domain | Entry question | Tool range | Recommended count | Reference |"
DOMAIN_SUMMARIES = {
    "1": ("F001-F015", "7", "domain-1-external-industry.md"),
    "2": ("F016-F035", "7", "domain-2-customer-market.md"),
    "3": ("F036-F055", "5", "domain-3-capability-operations.md"),
    "4": ("F056-F070", "2", "domain-4-organization-change.md"),
    "5": ("F071-F085", "4", "domain-5-finance-investment.md"),
    "6": ("F086-F100", "5", "domain-6-problem-decision.md"),
}
DOCUMENTATION_MARKERS = {
    README: (
        "이렇게 물어보세요",
        "답변 예시",
        "기한: [확인 필요]",
        "어떤 형식으로 받을까요?",
        "진행·보류·중단",
        "보고서로 써 주세요",
        "슬라이드로 써 주세요",
        "## 내 상황에 맞게 질문하기",
        "## 설치와 사용법",
        "## 책 소개",
        "## 라이선스",
    ),
    README_EN: (
        "## Before you start",
        "## Quick start",
        "## How to use it",
        "## About the book",
        "## License",
        "Download ZIP",
        "## Choose a written report or a slide deck",
        "$strategy-is-criteria",
        "](docs/installation.md)",
        "](docs/maintaining.md)",
        "](docs/use-case-market-entry.md)",
        "](references/output-formats.md)",
        "](NOTICE)",
        "Written report (Recommended)",
        "| Claude Code |",
        "| Codex |",
        "| Gemini CLI |",
        "| OpenClaw |",
        "| OpenCode |",
        "| Hermes Agent |",
    ),
    INSTALLATION: (
        "## Chat file\n",
        "### Grok Bot\n",
        "### Muse\n",
        "### ChatGPT\n",
        "scripts/export_chat.py",
        "Download ZIP",
        f"{REPOSITORY}.git",
        "git -C strategy-is-criteria archive",
        "~/.hermes/config.yaml",
        "$HOME/.hermes/config.yaml",
        "openclaw skills install ~/.agents/skills/strategy-is-criteria --global",
        "OPENCLAW_STATE_DIR",
        "/skill strategy-is-criteria",
        '${OPENCLAW_STATE_DIR:-$HOME/.openclaw}/skills/strategy-is-criteria',
        '$OpenClawState/skills/strategy-is-criteria',
    ),
    MAINTAINING: (
        "python3 -B scripts/validate.py",
        "python3 -B -m unittest -q scripts.test_validate",
        "py -B scripts/validate.py",
        "py -B -m unittest -q scripts.test_validate",
    ),
    STORY: (
        "## Turn 1",
        "## Turn 2",
        "Changed",
        "Stable",
        "strategy_state",
        "analysis proposal:",
        'document_date: ""',
        'due: ""',
    ),
}
LOCALIZATION_MARKERS = (
    "$strategy-is-criteria",
    "docs/installation.md",
    "docs/use-case-market-entry.md",
    "docs/maintaining.md",
    "criteria-business-judgment-frameworks-100-v2.55.pdf",
    "ed3d001b685b1fb05f2c7878b0ea83f15ea0aaf8fb6f08fd494a33908289eb59",
    "Page count: 288",
    "PDF viewer page = printed footer + 2",
    "F001–F015",
    "F016–F035",
    "F036–F055",
    "F056–F070",
    "F071–F085",
    "F086–F100",
    "Preferred: bounded pilot within the approved limit.",
    "Reversal threshold: prefer hold if no confirmed activation path fits the six-week limit.",
    "| Claude Code |",
    "| Claude hosted |",
    "| Codex |",
    "| Gemini CLI |",
    "| OpenClaw |",
    "| OpenCode |",
    "| Hermes Agent |",
    "OPENCLAW_STATE_DIR",
    "openclaw skills check",
    "](docs/installation.md#chat-file)",
    "strategy-is-criteria.txt",
    "](references/output-formats.md)",
    BOOK_TITLE,
    COPYRIGHT,
    "](LICENSE)",
    "](NOTICE)",
    f"{REPOSITORY}/archive/refs/heads/main.zip",
    f"{REPOSITORY}.git",
)
OUTPUT_FORMAT_MARKERS = (
    "If the user names a format, use it.",
    "Written report (Recommended)",
    "Slide deck",
    "one-page memo",
    "pre-delivery fidelity check",
    "fact",
    "interpretation",
    "estimate",
    "counterevidence",
    "action title",
    "executive summary",
    "Approve this outline (Recommended)",
    "strongest skeptic alternative",
    "base case",
    "stress case",
    "check timing",
    "action if crossed",
    "Speaker notes:",
    "Source:",
    "[확인 필요]",
    "[To verify]",
    "Do not add `python-pptx`",
    ".pptx",
    "](lay-path.md)",
    "](../NOTICE)",
    "어떤 형식으로 받을까요?",
    "보고서 (권장)",
    "이 개요로 진행 (권장)",
    "Always answer in the user's language",
    "Name the source, pick one tag",
    "Precedence: named-format, immediate-answer, and lay-person path rules override the generic output and `strategy_state` defaults.",
    "발표자 노트:",
    "출처:",
    "충실도 확인:",
    "Slide 1 through Slide N",
    "exact same decision",
    "Pick one tag",
    "미정",
    "Never copy template text",
    "Do not collapse the deck to 1 slide.",
    "5–7",
    "If the user already named a format (written report or slide deck), never ask the format question again",
    "not enough data",
)
NOTICE_MARKERS = (
    COPYRIGHT,
    BOOK_TITLE,
    "All rights in the book are reserved",
    "https://github.com/brianlee0113/hire-your-mck",
    "2b393bc611f60e5f052c3ccb0157936045c11f8b",
    "2026-12-11",
    "Copyright (c) 2026 Brian Lee",
    "MIT License",
    "Permission is hereby granted, free of charge",
    "original wording",
    "No code was copied.",
    "No McKinsey branding was copied.",
)
SKILL_FORMAT_MARKERS = (
    "Missing evidence alone never means Stop.",
    "No interview, format menu, business verdict, frameworks or state.",
    "what to record or verify + where to look or whom to ask + by when",
    "## Output format",
    "](references/output-formats.md)",
    "If the user names a format, use it.",
    "If the user already named a format (written report or slide deck), never ask the format question again",
    "ask once",
    "Precedence: named-format, immediate-answer, and lay-person path rules override the generic output and `strategy_state` defaults.",
    "100 source-derived cards remain the only analytical method",
)
ARTIFACT_SUFFIXES = {".jpeg", ".jpg", ".pdf", ".png", ".tar", ".txt", ".zip"}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def require_markers(text: str, markers: tuple[str, ...], label: str, errors: list[str]) -> None:
    for marker in markers:
        if marker not in text:
            errors.append(f"{label} missing contract: {marker}")


SHELL_FENCE_RE = re.compile(r"(?i)^(bash|sh|shell|powershell|pwsh|yaml|yml|json|python|py)$")


def fenced_blocks(text: str) -> list[str]:
    return re.findall(r"(?ms)^```[^\n]*\n.*?^```$", text)


def shell_blocks(text: str) -> list[str]:
    found: list[str] = []
    for block in fenced_blocks(text):
        info = block.split("\n", 1)[0][3:].strip()
        tag = info.split()[0] if info else ""
        if SHELL_FENCE_RE.fullmatch(tag):
            found.append(block)
    return found


def major_heading_levels(text: str) -> list[int]:
    return [len(match.group(1)) for match in re.finditer(r"(?m)^(#{1,2}) ", text)]


def ungroup_digits(text: str) -> str:
    return re.sub(r"(?<=\d)[, \u00a0\u202f](?=\d{3}(?!\d))", "", text)


def campaign_numbers(text: str) -> list[int]:
    """Normalize grouped amounts and multipliers in the five locales."""
    factors = {"": 1, "만": 10_000, "万": 10_000, "million": 1_000_000}
    return [
        int(amount) * factors[unit.lower()]
        for amount, unit in re.findall(r"(\d+) *(만|万|million)?", ungroup_digits(text), re.I)
    ]


def campaign_slide_measures(title: str) -> set[tuple[str, int]]:
    """Keep the example's buyer counts distinct from costs, even in reordered titles."""
    measures: set[tuple[str, int]] = set()
    text = ungroup_digits(title.replace("1인당", ""))
    for match in re.finditer(
        r"(?:(?:KRW|₩)\s*)?\d+(?:\s*(?:만|万|million))?(?:\s*(?:원|韩元|KRW))?", text, re.I
    ):
        token = match.group()
        value = campaign_numbers(token)[0]
        if re.search(r"KRW|₩|원|韩元", token, re.I):
            if value != 3_000_000:  # The supplied total budget may accompany a per-buyer cost.
                measures.add(("won", value))
        elif re.match(
            r"\s*(?:명|人(?!\s*(?:重复|再次)付费)|(?:confirmed\s+)?(?:first-time\s+)?"
            r"(?:buyers|customers|payments|clients|clientes|casos|achats)\b)",
            text[match.end():],
            re.I,
        ):
            measures.add(("count", value))
        else:
            measures.add(("unknown", value))
    return measures


def validate_intro(path: Path, intro: str, errors: list[str]) -> None:
    lang = README_LANGUAGES[path]
    blocks = fenced_blocks(intro)
    if len(blocks) != 2 or not all(block.startswith("```text\n") for block in blocks):
        errors.append(f"{path.name} must open with copyable report and slide prompts")
        return
    prompt, conversion = blocks
    before, _, answer = intro.partition(prompt)
    report, _, deck = answer.partition(conversion)
    if "Strategy Is Criteria" not in prompt or not {50, 10, 3_000_000, 50_000} <= set(campaign_numbers(prompt)):
        errors.append(f"{path.name} missing ad budget, cost limit or customer counts in question")
    if not re.search(r"(?<!\d)5(?!\d)|\b(?:five|cinco|cinq)\b|五", conversion, re.I):
        errors.append(f"{path.name} conversion prompt must request five slides")
    image_re = re.compile(r"!\[([^\]\n]*)\]\(([^)\n]+)\)")
    numbers = campaign_numbers(image_re.sub("", report))
    costs = [value for value in numbers if value in (60_000, 50_000)]
    if 50 not in numbers or 60 not in numbers or costs[:2] != [60_000, 50_000]:
        errors.append(f"{path.name} missing or incorrect current and conditional campaign costs")
    reports = re.findall(r"(?m)^> \*\*(.+)\*\*$", report)
    slides = re.findall(r"(?m)^(\d+)\. (\S.+)$", deck)
    if [number for number, title in slides] != ["1", "2", "3", "4", "5"]:
        errors.append(f"{path.name} must show five numbered slide titles")
    else:
        _, target, current, _, follow_up = (campaign_slide_measures(title) for _, title in slides)
        if len(reports) != 1 or slides[0][1] != f"**{reports[0]}**":
            errors.append(f"{path.name} report and first slide must show the same verdict")
        if not target or target - {("count", 60), ("won", 50_000)}:
            errors.append(f"{path.name} slide 2 must show the required buyer count or cost limit")
        if current != {("count", 50), ("won", 60_000)}:
            errors.append(f"{path.name} slide 3 must show the confirmed buyer count and current cost")
        if re.search(
            r"\b(?:repeat|returning) buyer\s+(?:puts|keeps|leaves)\s+(?:us|the cost)\s+"
            r"(?:under|below|within)\s+the\s+(?:limit|cap)\b",
            slides[3][1],
            re.I,
        ):
            errors.append(f"{path.name} slide 4 reverses the effect of a repeat buyer")
        if follow_up != {("count", 10)}:
            errors.append(f"{path.name} slide 5 must check the pending payments")
    if ".pptx" not in deck:
        errors.append(f"{path.name} missing PowerPoint file guidance")

    images = image_re.findall(before + report + deck)
    sources = {src for alt, src in images if alt.strip()}
    diagram = ROOT / f"docs/images/report-or-slides.{lang}.svg"
    for image in (diagram, *PREVIEWS[lang]):
        src = image.relative_to(ROOT).as_posix()
        if src not in sources:
            errors.append(f"{path.name} must embed {src} with alt text in the introduction")
        elif not image.is_file():
            errors.append(f"{path.name} missing intro image file: {src}")


def frontmatter(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return {}
    try:
        end = lines.index("---", 1)
    except ValueError:
        return {}
    data: dict[str, str] = {}
    for line in lines[1:end]:
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"')
    return data


def card_records(text: str) -> dict[str, tuple[str, str]]:
    matches = list(CARD_RE.finditer(text))
    return {
        match.group(1): (
            match.group(2).strip(),
            text[match.end():matches[i + 1].start() if i + 1 < len(matches) else len(text)],
        )
        for i, match in enumerate(matches)
    }


def validate() -> list[str]:
    errors: list[str] = []
    process_docs = ROOT / "docs/superpowers"
    if process_docs.exists() and any(path.is_file() for path in process_docs.rglob("*")):
        errors.append("internal process documentation must not be shipped")
    missing = sorted(str(path.relative_to(ROOT)) for path in REQUIRED if not path.exists())
    errors.extend(f"missing: {path}" for path in missing)
    if missing:
        return errors

    for path, markers in DOCUMENTATION_MARKERS.items():
        text = read(path)
        for marker in markers:
            if marker not in text:
                errors.append(f"{path.relative_to(ROOT)} missing documentation contract: {marker}")

    korean = read(README)
    expected_blocks = shell_blocks(korean)
    expected_headings = major_heading_levels(korean)
    for path in LOCALIZED_READMES:
        text = read(path)
        intro = text.split("\n## ", 1)[0]
        if not intro.startswith(README_TITLE + "\n\n[한국어](README.md) | [English](README.en.md)"):
            errors.append(f"{path.name} must retain the logo, title anchor and Korean-first language selector")
        if not re.search(r"!\[[^\]\n]+\]\(docs/images/report-and-slides\.webp\)", text):
            errors.append(f"{path.name} missing report and slide illustration or localized alt text")
        validate_intro(path, intro, errors)
        for target in LANGUAGE_TARGETS:
            if f"]({target})" not in text:
                errors.append(f"{path.name} missing language target: {target}")
        for marker in LOCALIZATION_MARKERS:
            if marker not in text:
                errors.append(f"{path.name} missing localized README contract: {marker}")
        for agent in ("Grok Bot", "Muse", "ChatGPT"):
            anchor = agent.lower().replace(" ", "-")
            link = f"](docs/installation.md#{anchor})"
            if not any(line.startswith(f"| {agent} |") and link in line for line in text.splitlines()):
                errors.append(f"{path.name} missing setup link for {agent}")
        if shell_blocks(text) != expected_blocks:
            errors.append(f"{path.name} shell command blocks differ from README.md")
        if major_heading_levels(text) != expected_headings:
            errors.append(f"{path.name} heading levels differ from README.md")

    skill_text = read(SKILL)
    meta = frontmatter(skill_text)
    if set(meta) != {"name", "description"}:
        errors.append("SKILL.md frontmatter must contain only name and description")
    if meta.get("name") != "strategy-is-criteria":
        errors.append("SKILL.md name must be strategy-is-criteria")
    if not meta.get("description", "").startswith("Use when "):
        errors.append("SKILL.md description must start with 'Use when '")
    if len(skill_text.splitlines()) > 500:
        errors.append("SKILL.md exceeds 500 lines")
    for heading in ("## Decision System", "## Domain Catalog", "## Output", "## Strategy State"):
        if heading not in skill_text:
            errors.append(f"SKILL.md missing heading: {heading}")

    def section(heading: str) -> str:
        match = re.search(rf"(?ms)^{re.escape(heading)}\n\n(.*?)(?=\n## |\Z)", skill_text)
        return match.group(1) if match else ""

    if hashlib.sha256(section("## Decision System").encode("utf-8")).hexdigest() != DECISION_SYSTEM_SHA256:
        errors.append("SKILL.md Decision System differs from the declared contract")
    if hashlib.sha256(section("## Output").encode("utf-8")).hexdigest() != OUTPUT_SHA256:
        errors.append("SKILL.md output contract differs from the declared contract")
    state_schema = re.search(r"(?ms)^## Strategy State\n\n```yaml\n(.*?)\n```", skill_text)
    if hashlib.sha256((state_schema.group(1) if state_schema else "").encode("utf-8")).hexdigest() != STATE_SCHEMA_SHA256:
        errors.append("SKILL.md strategy state schema differs from the declared contract")
    for rule in SKILL_RULES:
        if rule not in skill_text:
            errors.append(f"SKILL.md missing contract: {rule}")
    headings = re.findall(r"(?m)^## .+", skill_text)
    for left, right in (
        ("## Decision System", "## Domain Catalog"),
        ("## Output", "## Strategy State"),
    ):
        if left in headings and right in headings:
            left_at = headings.index(left)
            if left_at + 1 >= len(headings) or headings[left_at + 1] != right:
                errors.append(f"SKILL.md {left} must stay immediately before {right}")
    if "## Output format" not in headings:
        errors.append("SKILL.md missing heading: ## Output format")
    elif "## Strategy State" in headings and headings.index("## Output format") < headings.index("## Strategy State"):
        errors.append("SKILL.md Output format section must follow the pinned state schema")
    if "slide deck" not in meta.get("description", ""):
        errors.append("SKILL.md description must mention a slide deck")
    require_markers(skill_text, SKILL_FORMAT_MARKERS, "SKILL.md", errors)
    formats = read(OUTPUT_FORMATS)
    require_markers(formats, OUTPUT_FORMAT_MARKERS, "references/output-formats.md", errors)
    hold = re.search(r"`(보류 — [^`\n]+ 확인 후 결정)`", skill_text)
    if not hold or hold[1] not in formats:
        errors.append("Hold example must match the skill and the output format guide")
    notice = read(NOTICE)
    require_markers(notice, NOTICE_MARKERS, "NOTICE", errors)
    license_text = read(LICENSE)
    if hashlib.sha256(license_text.encode("utf-8")).hexdigest() != LICENSE_SHA256:
        errors.append("LICENSE must contain the MIT text and project copyright")
    if not notice.endswith(license_text.replace(COPYRIGHT, "Copyright (c) 2026 Brian Lee")):
        errors.append("NOTICE must retain the original third-party MIT notice")
    lay_text = read(LAY_PATH)
    for marker in (
        "## Field observations",
        "Do not insert assumed figures.",
        "](output-formats.md)",
        "If the user already named a format (written report or slide deck), never ask the format question again",
        "not enough data",
        "the format is already chosen",
        "미정",
        "Always answer in the user's language",
    ):
        if marker not in lay_text:
            errors.append(f"references/lay-path.md missing contract: {marker}")
    openai = read(ROOT / "agents/openai.yaml")
    for marker in ("written report", "slide deck", "$strategy-is-criteria"):
        if marker not in openai:
            errors.append(f"agents/openai.yaml missing discovery contract: {marker}")
    if "personas.json" not in read(ROOT / ".gitignore"):
        errors.append(".gitignore must ignore personas.json")
    if (ROOT / "personas.json").exists():
        errors.append("personas.json must not be shipped")

    index_text = read(INDEX)
    for identity in SOURCE_IDENTITY:
        if identity not in index_text:
            errors.append(f"tool index missing source identity: {identity}")
    if DOMAIN_SUMMARY_HEADER not in index_text:
        errors.append("tool index must use the Recommended count domain summary header")
    summary_rows = [tuple(value.strip() for value in match.groups()) for match in DOMAIN_SUMMARY_RE.finditer(index_text)]
    if len(summary_rows) != 6:
        errors.append(f"tool index must have six complete domain summary rows, got {len(summary_rows)}")
    summaries: dict[str, tuple[str, str, str]] = {}
    for domain, _title, _question, tool_range, count, _link, target in summary_rows:
        if domain in summaries:
            errors.append(f"tool index duplicate domain summary row: {domain}")
        summaries[domain] = (tool_range, count, target)
    if summaries != DOMAIN_SUMMARIES:
        errors.append("tool index domain summary ranges, recommended counts, or references differ from the verified edition")
    raw_index_ids = INDEX_RE.findall(index_text)
    rows = [tuple(value.strip() for value in match.groups()) for match in INDEX_ROW_RE.finditer(index_text)]
    if len(raw_index_ids) != 100 or len(set(raw_index_ids)) != 100:
        errors.append(f"tool index must have 100 unique ID rows, got {len(raw_index_ids)} rows/{len(set(raw_index_ids))} unique")
    if len(rows) != 100:
        errors.append(f"tool index must have 100 complete seven-column rows, got {len(rows)}")
    index: dict[str, dict[str, str]] = {}
    for tool_id, title, domain, role, question, output, pages in rows:
        if tool_id in index:
            errors.append(f"tool index duplicate complete row: {tool_id}")
        index[tool_id] = {
            "title": title,
            "domain": domain,
            "role": role,
            "question": question,
            "output": output,
            "pages": pages,
        }
    if {tool_id for tool_id, row in index.items() if row["role"] == "recommended"} != RECOMMENDED_IDS:
        errors.append("tool index recommended IDs differ from the verified edition")

    all_cards: dict[str, dict[str, str]] = {}
    normalized_cards: list[str] = []
    raw_card_count = 0
    for path, expected_numbers in DOMAINS.items():
        text = read(path)
        domain = path.name.split("-", 2)[1]
        heading_counts = Counter(match.group(1) for match in CARD_RE.finditer(text))
        raw_card_count += sum(heading_counts.values())
        duplicates = sorted(tool_id for tool_id, count in heading_counts.items() if count > 1)
        if duplicates:
            errors.append(f"{path.name} duplicate tool card headings: {', '.join(duplicates)}")
        cards = card_records(text)
        expected = {f"F{number:03d}" for number in expected_numbers}
        if set(cards) != expected:
            errors.append(f"{path.name} IDs differ: expected {sorted(expected)}, got {sorted(cards)}")
        for tool_id, (title, body) in cards.items():
            if tool_id in all_cards:
                errors.append(f"duplicate tool card: {tool_id}")
            if "<!--" in body:
                errors.append(f"{tool_id} must not hide card content in HTML comments")
            fields = [(name, value.strip()) for name, value in re.findall(r"(?m)^- ([^:\n]+):[ \t]*(.*)$", body)]
            names = tuple(name for name, _ in fields)
            values = dict(fields)
            if names != CARD_FIELDS or any(not value for _, value in fields):
                errors.append(f"{tool_id} must contain exactly the nine nonempty card fields in order")
            if re.search(r"(?im)^###\s+apply\b", body):
                errors.append(f"{tool_id} must not contain an Apply sequence")
            role = values.get("Role", "")
            source = values.get("Source", "")
            pages_match = re.fullmatch(r"PDF pp\. (\d+(?:-\d+)?)", source)
            pages = pages_match.group(1) if pages_match else ""
            if role not in {"recommended", "reference"}:
                errors.append(f"{tool_id} has invalid role: {role}")
            if not pages_match:
                errors.append(f"{tool_id} has invalid source pages: {source}")
            card = {"title": title, "domain": domain, "role": role, "pages": pages, **values}
            all_cards[tool_id] = card
            indexed = index.get(tool_id)
            if indexed and (title, domain, role, pages, values.get("Question", ""), values.get("Output", "")) != (
                indexed["title"], indexed["domain"], indexed["role"], indexed["pages"], indexed["question"], indexed["output"]
            ):
                errors.append(f"{tool_id} card and index differ")
            normalized_cards.append("|".join((tool_id, title, role, pages, *(values.get(name, "") for name in CARD_FIELDS[2:]))))

    if raw_card_count != 100:
        errors.append(f"expected 100 raw tool card headings, got {raw_card_count}")
    if len(all_cards) != 100:
        errors.append(f"expected 100 tool cards, got {len(all_cards)}")
    if {tool_id for tool_id, card in all_cards.items() if card["role"] == "recommended"} != RECOMMENDED_IDS:
        errors.append("tool card recommended IDs differ from the verified edition")
    if set(index) != set(all_cards):
        errors.append("tool index IDs do not match domain card IDs")
    if hashlib.sha256("\n".join(normalized_cards).encode("utf-8")).hexdigest() != CARD_LEDGER_SHA256:
        errors.append("card/index source ledger digest differs from the verified edition")

    for path in (SKILL, INDEX, EVALS, *DOMAINS):
        text = read(path)
        if OLD_SOURCE in text:
            errors.append(f"old source edition in {path.relative_to(ROOT)}")
        if "stage-" in text:
            errors.append(f"old stage path/reference in {path.relative_to(ROOT)}")
        if re.search(r"(?m)^- (?:Role: )?(?:core|quick-reference)\b", text) or re.search(r"\|\s*(?:core|quick-reference)\s*\|", text):
            errors.append(f"old role vocabulary in {path.relative_to(ROOT)}")
        if "Discard when" in text or "Deepen when" in text:
            errors.append(f"old card field vocabulary in {path.relative_to(ROOT)}")

    try:
        evals = json.loads(read(EVALS))
    except (json.JSONDecodeError, OSError, UnicodeError) as exc:
        errors.append(f"invalid evals/cases.json: {exc}")
        evals = None
    if isinstance(evals, dict):
        normalized_evals = json.dumps(evals, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        if hashlib.sha256(normalized_evals.encode("utf-8")).hexdigest() != EVALS_SHA256:
            errors.append("evaluation cases or expected behaviors differ from the verified contract")
        if set(evals) != {"schema_version", "skill", "cases"}:
            errors.append("evals/cases.json has invalid top-level keys")
        if type(evals.get("schema_version")) is not int or evals.get("schema_version") != 1 or evals.get("skill") != "strategy-is-criteria":
            errors.append("evals/cases.json has invalid schema version or skill name")
        cases = evals.get("cases")
        if not isinstance(cases, list) or len(cases) != 5:
            errors.append("evals/cases.json must contain five cases")
        else:
            case_ids: set[str] = set()
            for case in cases:
                if not isinstance(case, dict) or set(case) != {"id", "query", "expected"}:
                    errors.append("evaluation case must contain only id, query, and expected")
                    continue
                case_id = case.get("id")
                query = case.get("query")
                expected_items = case.get("expected")
                if not isinstance(case_id, str):
                    errors.append("evaluation case id must be a string")
                else:
                    case_ids.add(case_id)
                if not isinstance(query, str) or not query.strip():
                    errors.append(f"evaluation case {case_id} has an empty query")
                if (
                    not isinstance(expected_items, list)
                    or len(expected_items) != 5
                    or any(not isinstance(item, str) or not item.strip() for item in expected_items)
                ):
                    errors.append(f"evaluation case {case_id} must have five nonempty expected behaviors")
            if case_ids != EVAL_IDS:
                errors.append("evaluation case IDs differ from the required set")
    elif evals is not None:
        errors.append("evals/cases.json must contain an object")

    for path in ROOT.rglob("*"):
        if path.is_dir() or ".git" in path.parts or ".worktrees" in path.parts:
            continue
        if path in APPROVED_PNGS and path.resolve() == path:
            with path.open("rb") as preview:
                if preview.read(16) != b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR":
                    errors.append(f"invalid PNG preview: {path.relative_to(ROOT)}")
            continue
        if path.suffix.lower() in ARTIFACT_SUFFIXES:
            errors.append(f"artifact not allowed: {path.relative_to(ROOT)}")
            continue
        if path.suffix not in {".md", ".yaml", ".json", ".py"}:
            continue
        text = read(path)
        for term in ("T" + "ODO", "T" + "BD"):
            if re.search(rf"\b{term}\b", text):
                errors.append(f"placeholder {term} in {path.relative_to(ROOT)}")
        if path.suffix == ".md":
            for target in LINK_RE.findall(text):
                if target.startswith(("http://", "https://", "#", "mailto:")):
                    continue
                clean = target.split("#", 1)[0]
                if clean and not (path.parent / clean).resolve().exists():
                    errors.append(f"broken link in {path.relative_to(ROOT)}: {target}")
    return errors


def main() -> int:
    try:
        errors = validate()
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        errors = [f"validation error: {exc}"]
    if errors:
        print("INVALID")
        print("\n".join(f"- {error}" for error in errors))
        return 1
    print("OK: strategy-is-criteria skill is valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
