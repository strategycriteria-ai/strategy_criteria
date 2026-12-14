#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from collections.abc import Callable
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HUMAN_DOCS = (
    ROOT / "docs/installation.md",
    ROOT / "docs/maintaining.md",
    ROOT / "docs/use-case-market-entry.md",
)
LOCALIZED_READMES = (
    ROOT / "README.md",
    ROOT / "README.en.md",
    ROOT / "README.zh-CN.md",
    ROOT / "README.es.md",
    ROOT / "README.fr.md",
)
LANGUAGE_TARGETS = tuple(path.name for path in LOCALIZED_READMES)
Mutation = Callable[[Path], None]


def replace(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    if old in text:
        path.write_text(text.replace(old, new, 1), encoding="utf-8")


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


class ValidatorTests(unittest.TestCase):
    def run_validator(
        self,
        mutation: Mutation | None = None,
        env: dict[str, str] | None = None,
    ) -> subprocess.CompletedProcess[str]:
        with tempfile.TemporaryDirectory() as tmp:
            checkout = Path(tmp) / "repo"
            shutil.copytree(
                ROOT,
                checkout,
                ignore=shutil.ignore_patterns(".git", ".superpowers", "__pycache__"),
            )
            if mutation:
                mutation(checkout)
            return subprocess.run(
                [sys.executable, "-B", "scripts/validate.py"],
                cwd=checkout,
                text=True,
                capture_output=True,
                check=False,
                env=env,
            )

    def assert_invalid(self, mutation: Mutation) -> None:
        baseline = self.run_validator()
        self.assertEqual(baseline.returncode, 0, baseline.stdout + baseline.stderr)
        result = self.run_validator(mutation)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue(result.stdout.startswith("INVALID\n"), result.stdout + result.stderr)

    def test_current_repository_is_valid(self) -> None:
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_validator_runs_without_python_on_path(self) -> None:
        env = dict(os.environ)
        env["PATH"] = ""
        result = self.run_validator(env=env)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_rejects_domain_caution_label_drift(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "references/domain-1-external-industry.md",
                "- Caution:",
                "- Altered caution:",
            )
        )

    def test_rejects_recommended_role_drift(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "references/domain-1-external-industry.md",
                "- Role: recommended",
                "- Role: reference",
            )
        )

    def test_rejects_f076_unsupported_capacity_trigger(self) -> None:
        trigger = "- Use when: Accounting profit must be tested against the capital charge on invested capital."
        self.assertIn(trigger, (ROOT / "references/domain-5-finance-investment.md").read_text(encoding="utf-8"))
        self.assert_invalid(
            lambda root: replace(
                root / "references/domain-5-finance-investment.md",
                trigger,
                "- Use when: Revenue and operating profit look healthy but committed capital, dedicated people, and service capacity must also be counted.",
            )
        )

    def test_rejects_old_core_count_header(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "references/tool-index.md",
                "| Domain | Entry question | Tool range | Recommended count | Reference |",
                "| Domain | Entry question | Tool range | Core count | Reference |",
            )
        )

    def test_rejects_old_stage_reference(self) -> None:
        def mutate(root: Path) -> None:
            path = root / "SKILL.md"
            path.write_text(path.read_text(encoding="utf-8") + "\nstage-legacy\n", encoding="utf-8")

        self.assert_invalid(mutate)

    def test_rejects_missing_sensitive_input_boundary(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "request anonymized names or ranges, or use an approved environment.",
                "",
            )
        )

    def test_rejects_missing_criterion_value(self) -> None:
        self.assert_invalid(
            lambda root: replace(root / "SKILL.md", '      value: ""\n', "")
        )

    def test_rejects_missing_workflow_step(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "1. Question — produce a decision brief with deadline, hypotheses, and falsification conditions.\n",
                "",
            )
        )

    def test_rejects_missing_state_key(self) -> None:
        self.assert_invalid(lambda root: replace(root / "SKILL.md", '    question: ""\n', ""))

    def test_rejects_missing_nested_evidence_key(self) -> None:
        self.assert_invalid(lambda root: replace(root / "SKILL.md", '      claim: ""\n', ""))

    def test_rejects_missing_runtime_method_boundary(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "Do not introduce methods, terminology, examples, or procedures outside these source-derived cards.\n",
                "",
            )
        )

    def test_rejects_missing_output_item(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "- Every mode begins with the first required artifact before naming current-response framework IDs, names no more than three IDs, includes the updated `strategy_state` (not a stage artifact), and ends with exactly one evidence-producing next action.\n",
                "",
            )
        )

    def test_rejects_empty_evaluation_cases(self) -> None:
        def mutate(root: Path) -> None:
            (root / "evals/cases.json").write_text(
                json.dumps({"schema_version": 1, "cases": [{}, {}, {}]}),
                encoding="utf-8",
            )

        self.assert_invalid(mutate)

    def test_rejects_evaluation_query_drift(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "evals/cases.json",
                "Produce a full decision-ready analysis.",
                "Return any answer.",
            )
        )

    def test_rejects_evaluation_rubric_drift(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "evals/cases.json",
                "Starts with the decision question before choosing frameworks",
                "Returns nonempty text",
            )
        )

    def test_rejects_missing_question_first_contract(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "Every mode begins with the first required artifact before naming current-response framework IDs",
                "",
            )
        )

    def test_rejects_missing_complete_state_contract(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "Emit every declared `strategy_state` key with exactly the shown nesting; leave missing user values empty.",
                "",
            )
        )

    def test_rejects_missing_unavailable_state_value_contract(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "Keep unavailable structured values empty; describe the evidence gap in the artifact.",
                "",
            )
        )

    def test_rejects_missing_criterion_value_semantics(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "Use `criteria.value` only for a user-supplied criterion value or current observation; leave it empty otherwise, and never put an agent-created rating or inference there.",
                "",
            )
        )

    def test_rejects_missing_state_provenance_contract(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "Use the supplied basis date for `as_of`; otherwise leave it empty. Never substitute the current date, `unknown`, or inferred dates, sources, owners, prior values, or placeholders for missing user values. In state fields without an `origin` key, prefix agent proposals with `analysis proposal:`. Keep user and analysis claims in separate items with one `origin` each.",
                "",
            )
        )

    def test_rejects_missing_user_origin_preservation_contract(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "Keep supplied gates, owners, dates, criteria, evidence, and source metadata user-origin; leave unsupplied metadata empty.",
                "",
            )
        )

    def test_rejects_missing_calculation_origin_contract(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "Treat calculations as analysis.",
                "",
            )
        )

    def test_rejects_missing_analysis_metadata_contract(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "leave unsupplied metadata empty.",
                "",
            )
        )

    def test_rejects_missing_next_action_due_contract(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "A decision deadline or review date is not a next-action due date unless the user says so.",
                "",
            )
        )

    def test_rejects_missing_analysis_scalar_contract(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "In origin-less state fields, prefix only agent-authored claims or proposed classifications with `analysis proposal:`—not schema or container labels, framework IDs, or user values copied unchanged into `stable`; prefix an early signal only when its selection or interpretation is agent-authored.",
                "",
            )
        )

    def test_rejects_missing_artifact_origin_contract(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "Keep user content and analysis in separate artifact cells and state items.",
                "",
            )
        )

    def test_rejects_missing_evidence_origin_scope(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "Keep a supplied observation user-origin; put any agent-authored implication, counterevidence reclassification, or metadata note in a separate analysis item.",
                "",
            )
        )

    def test_rejects_missing_changed_effect_provenance(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "In the Changed artifact, label agent-authored decision effects as analysis; within `changed`, prefix them with `analysis proposal:`.",
                "",
            )
        )

    def test_rejects_missing_untyped_date_contract(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "An untyped date is neither a `document_date` nor a `basis_date`.",
                "",
            )
        )

    def test_rejects_missing_exact_evidence_labels_contract(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "When Diagnosis is required, use the exact labels `fact`, `interpretation`, `estimate`, and `counterevidence` for present evidence in the artifact and state; use `none supplied` only in the artifact for an empty class, never as state evidence.",
                "",
            )
        )

    def test_rejects_missing_reversal_coverage_contract(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "Do not claim a reversal until every material blocker is evidenced; leave unsupported thresholds unset and state the missing basis.",
                "",
            )
        )

    def test_rejects_missing_framework_applicability_contract(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "Name a framework only when its `Use when` holds, its `Skip when` is false, and its decision-relevant `Output` fields are emitted; never name one only to report missing inputs.",
                "",
            )
        )

    def test_rejects_materially_empty_framework_output(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "For a comparison framework, emit alternative-specific ratings or trade-offs; omit it when alternatives merely repeat one shared evidence state.",
                "",
            )
        )

    def test_rejects_overlapping_framework_outputs(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "Each named framework must add a distinct decision-relevant output; omit a framework that adds only output already produced by another.",
                "",
            )
        )

    def test_rejects_tie_break_without_basis(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "Do not make a resource move that favors one tied option unless a supplied option-specific basis is stated.",
                "",
            )
        )

    def test_rejects_missing_stage_alignment(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "Set `stage` to the last Decision System artifact emitted—the blocked stage in Focused mode.",
                "",
            )
        )

    def test_rejects_missing_retained_gate_coverage(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "Carry each retained criterion or blocker that remains material to a transition into the applicable approval or reversal gate.",
                "",
            )
        )

    def test_rejects_missing_unresolved_gate_definition_coverage(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "Carry every unresolved gate definition or accepted-evidence rule into `approval_conditions` or `reversal_thresholds`; do not shorten it away.",
                "",
            )
        )

    def test_rejects_missing_selected_signal_provenance(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "Treat agent-selected signal groupings as analysis even when their underlying observations are user-supplied.",
                "",
            )
        )

    def test_rejects_missing_sensitive_user_authority_contract(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "When stopping, state that the user retains evidence acceptance and the final decision.",
                "",
            )
        )

    def test_reports_malformed_evaluation_json_without_traceback(self) -> None:
        def mutate(root: Path) -> None:
            (root / "evals/cases.json").write_text("{", encoding="utf-8")

        result = self.run_validator(mutate)
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue(result.stdout.startswith("INVALID\n"), result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_requires_human_facing_documentation(self) -> None:
        replacements = {
            "docs/installation.md": ("docs/installation.md", "installation.md"),
            "docs/maintaining.md": ("docs/maintaining.md", "maintaining.md"),
            "docs/use-case-market-entry.md": (
                "docs/use-case-market-entry.md",
                "use-case-market-entry.md",
            ),
        }

        for relative, (root_target, docs_target) in replacements.items():
            with self.subTest(relative=relative):
                def mutate(
                    root: Path,
                    path: str = relative,
                    readme_target: str = root_target,
                    docs_link: str = docs_target,
                ) -> None:
                    (root / path).unlink()
                    for markdown in root.rglob("*.md"):
                        text = markdown.read_text(encoding="utf-8")
                        if markdown == root / "README.md":
                            text = text.replace(readme_target, "README.md")
                        else:
                            text = text.replace(f"({docs_link})", "(../README.md)")
                        markdown.write_text(text, encoding="utf-8")

                self.assert_invalid(mutate)

    def test_requires_localized_readmes(self) -> None:
        for relative in LANGUAGE_TARGETS[1:]:
            with self.subTest(relative=relative):
                def mutate(root: Path, target: str = relative) -> None:
                    (root / target).unlink()
                    for markdown in root.rglob("*.md"):
                        text = markdown.read_text(encoding="utf-8")
                        markdown.write_text(text.replace(f"]({target})", "](README.md)"), encoding="utf-8")

                self.assert_invalid(mutate)

    def test_rejects_localization_contract_drift(self) -> None:
        cases = (
            ("README.md", "](README.fr.md)", "](README.md)"),
            ("README.md", "Page count: 288", "Page count: 287"),
            ("README.md", "| Codex |", "| C0dex |"),
            ("README.md", "](docs/installation.md#grok-bot)", "](docs/installation.md#muse)"),
            ("README.md", "[한국어](README.md)", "[English](README.md)"),
            ("README.md", "```text", "```"),
            ("README.fr.md", "](docs/installation.md#muse)", "](docs/installation.md#grok-bot)"),
            (
                "README.zh-CN.md",
                "Preferred: bounded pilot within the approved limit.",
                "Preferred: full launch.",
            ),
            (
                "README.zh-CN.md",
                "PDF viewer page = printed footer + 2",
                "PDF viewer page = printed footer + 3",
            ),
            ("README.es.md", "## Inicio rápido", "# Inicio rápido"),
            ("README.es.md", "F001–F015", "F001–F014"),
            (
                "README.fr.md",
                "ed3d001b685b1fb05f2c7878b0ea83f15ea0aaf8fb6f08fd494a33908289eb59",
                "0d3d001b685b1fb05f2c7878b0ea83f15ea0aaf8fb6f08fd494a33908289eb59",
            ),
        )
        for relative, old, new in cases:
            with self.subTest(relative=relative):
                def mutate(root: Path, p: str = relative, a: str = old, b: str = new) -> None:
                    replace(root / p, a, b)

                self.assert_invalid(mutate)

    def test_rejects_internal_process_documentation(self) -> None:
        def mutate(root: Path) -> None:
            path = root / "docs/superpowers/process.md"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("internal", encoding="utf-8")

        self.assert_invalid(mutate)

    def test_rejects_documentation_contract_drift(self) -> None:
        cases = (
            ("README.en.md", "## Quick start", "## Start"),
            ("docs/installation.md", "### Muse", "### Another app"),
            (
                "docs/installation.md",
                "git -C strategy-is-criteria archive",
                "zip strategy-is-criteria",
            ),
            (
                "docs/maintaining.md",
                "python3 -B scripts/validate.py",
                "python scripts/validate.py",
            ),
            ("docs/use-case-market-entry.md", "## Turn 2", "## Follow-up"),
        )
        for relative, old, new in cases:
            with self.subTest(relative=relative):
                def mutate(root: Path, p: str = relative, a: str = old, b: str = new) -> None:
                    replace(root / p, a, b)

                self.assert_invalid(mutate)

    def test_rejects_source_artifact(self) -> None:
        def mutate(root: Path) -> None:
            (root / "source.pdf").write_bytes(b"%PDF")

        self.assert_invalid(mutate)

    def test_rejects_missing_notice(self) -> None:
        self.assert_invalid(lambda root: (root / "NOTICE").unlink())

    def test_rejects_missing_license(self) -> None:
        self.assert_invalid(lambda root: (root / "LICENSE").unlink())

    def test_rejects_changed_project_copyright(self) -> None:
        self.assert_invalid(lambda root: replace(root / "LICENSE", "Joonmo Park, Eungang Choi", "Other"))

    def test_rejects_changed_mit_permissions(self) -> None:
        self.assert_invalid(lambda root: replace(root / "LICENSE", "and/or sell", "but not sell"))

    def test_rejects_missing_book_rights(self) -> None:
        self.assert_invalid(lambda root: replace(root / "NOTICE", "All rights in the book are reserved", ""))

    def test_rejects_missing_local_book_intro(self) -> None:
        self.assert_invalid(lambda root: replace(root / "README.fr.md", "CRITERIA: 비즈니스 판단의 기준", ""))

    def test_rejects_localized_license_link_drift(self) -> None:
        self.assert_invalid(lambda root: replace(root / "README.es.md", "](LICENSE)", "](NOTICE)"))

    def test_rejects_missing_output_formats(self) -> None:
        self.assert_invalid(lambda root: (root / "references/output-formats.md").unlink())

    def test_rejects_output_format_marker_drift(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "references/output-formats.md",
                "pre-delivery fidelity check",
                "final glance",
            )
        )

    def test_rejects_conflicting_hold_titles(self) -> None:
        def mutate(root: Path) -> None:
            path = root / "references/output-formats.md"
            path.write_text(
                path.read_text(encoding="utf-8") + "\n보류 — [핵심 수치 2개] 확인 후 결정\n",
                encoding="utf-8",
            )

        self.assert_invalid(mutate)

    def test_rejects_stale_private_install_url(self) -> None:
        stale = "https://github.com/peter" + "1125/strategy-is-criteria-skill.git"

        def mutate(root: Path) -> None:
            path = root / "docs/use-case-market-entry.md"
            path.write_text(path.read_text(encoding="utf-8") + "\n" + stale + "\n", encoding="utf-8")

        self.assert_invalid(mutate)

    def test_rejects_bare_unfilled_marker(self) -> None:
        def mutate(root: Path) -> None:
            path = root / "references/lay-path.md"
            path.write_text(path.read_text(encoding="utf-8") + "\n" + "T" + "BD\n", encoding="utf-8")

        self.assert_invalid(mutate)

    def test_rejects_missing_check_and_scope_boundaries(self) -> None:
        for path, rule in (
            ("SKILL.md", "Missing evidence alone never means Stop."),
            ("SKILL.md", "No interview, format menu, business verdict, frameworks or state."),
            ("SKILL.md", "what to record or verify + where to look or whom to ask + by when"),
            ("references/lay-path.md", "Do not insert assumed figures."),
            ("references/lay-path.md", "## Field observations"),
        ):
            with self.subTest(rule=rule):
                def mutate(root: Path, p: str = path, r: str = rule) -> None:
                    replace(root / p, r, "")

                self.assert_invalid(mutate)

    def test_rejects_notice_attribution_drift(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "NOTICE",
                "2b393bc611f60e5f052c3ccb0157936045c11f8b",
                "0000000000000000000000000000000000000000",
            )
        )

    def test_rejects_missing_skill_format_pointer(self) -> None:
        self.assert_invalid(lambda root: replace(root / "SKILL.md", "ask once", "ask later"))

    def test_rejects_output_format_heading_rename(self) -> None:
        self.assert_invalid(
            lambda root: replace(root / "SKILL.md", "## Output format\n", "## Format notes\n")
        )

    def test_rejects_description_without_slide_deck(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "SKILL.md",
                "or when that judgment should be a written report or a slide deck.",
                "or when the team needs a recommendation.",
            )
        )

    def test_rejects_readme_format_section_drift(self) -> None:
        self.assert_invalid(lambda root: replace(root / "README.en.md", "## How to use it", "## Usage"))

    def test_rejects_localized_shell_fence_drift(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "README.md",
                "git clone https://github.com/strategycriteria-ai/strategy_criteria.git",
                "git clone https://github.com/example/other.git",
            )
        )

    def test_allows_localized_prompt_fence(self) -> None:
        def mutate(root: Path) -> None:
            replace(
                root / "README.md",
                "어떤 형식으로 받을까요?",
                "결과를 어떤 모양으로 받을까요?",
            )

        result = self.run_validator(mutate)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_rejects_localized_notice_link_drift(self) -> None:
        self.assert_invalid(lambda root: replace(root / "README.md", "](NOTICE)", "](README.md)"))

    def test_rejects_lay_path_format_pointer_drift(self) -> None:
        self.assert_invalid(
            lambda root: replace(
                root / "references/lay-path.md",
                "](output-formats.md)",
                "](lay-path.md)",
            )
        )

    def test_rejects_agent_prompt_without_format(self) -> None:
        self.assert_invalid(lambda root: replace(root / "agents/openai.yaml", "slide deck", "memo"))

    def test_rejects_shipped_personas_file(self) -> None:
        def mutate(root: Path) -> None:
            (root / "personas.json").write_text("{}", encoding="utf-8")

        self.assert_invalid(mutate)

    def test_rejects_unignored_personas_file(self) -> None:
        self.assert_invalid(lambda root: replace(root / ".gitignore", "personas.json\n", ""))

    def test_ignores_local_worktree_directory(self) -> None:
        def mutate(root: Path) -> None:
            path = root / ".worktrees/noise/notes.md"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("T" + "ODO", encoding="utf-8")

        result = self.run_validator(mutate)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


class DocumentationTests(unittest.TestCase):
    DOMAIN_1_CARDS = (
        ("F001", "PEST / STEEP", "recommended", "10-11"),
        ("F002", "PESTEL", "reference", "12-13"),
        ("F003", "Porter's Five Forces", "recommended", "14-16"),
        ("F004", "SCP", "reference", "17-18"),
        ("F005", "Industry Value Chain", "reference", "19-20"),
        ("F006", "Strategic Group Map", "reference", "21-22"),
        ("F007", "Competitor Iceberg Model", "recommended", "23-24"),
        ("F008", "Ecosystem Map", "reference", "25-26"),
        ("F009", "Scenario Planning", "recommended", "27-29"),
        ("F010", "Trend Radar", "recommended", "30-31"),
        ("F011", "Industry Life Cycle", "reference", "32-33"),
        ("F012", "Technology Adoption Life Cycle", "reference", "34-35"),
        ("F013", "Regulatory Risk Map", "recommended", "36-37"),
        ("F014", "Supply Chain Risk Map", "reference", "38-39"),
        ("F015", "CSF / KSF", "recommended", "40-42"),
    )
    DOMAIN_2_CARDS = (
        ("F016", "3C", "reference", "44-45"),
        ("F017", "STP", "recommended", "46-47"),
        ("F018", "4P / 7P Mix", "reference", "48-49"),
        ("F019", "Customer Journey Map", "recommended", "50-52"),
        ("F020", "Jobs to Be Done (JTBD)", "recommended", "53-54"),
        ("F021", "Friction Analysis", "reference", "55-56"),
        ("F022", "AARRR Funnel", "recommended", "57-58"),
        ("F023", "Unit Economics", "reference", "59-61"),
        ("F024", "NPS", "recommended", "62-63"),
        ("F025", "Kano Model", "reference", "64-65"),
        ("F026", "Strategy Canvas", "reference", "66-67"),
        ("F027", "TAM / SAM / SOM", "recommended", "68-70"),
        ("F028", "Market Segmentation Matrix", "reference", "71-72"),
        ("F029", "Segment Attractiveness", "recommended", "73-74"),
        ("F030", "Customer Persona", "reference", "75-76"),
        ("F031", "Buyer Decision Journey", "reference", "77-78"),
        ("F032", "CLV / LTV", "reference", "79-80"),
        ("F033", "Cohort Analysis", "reference", "81-82"),
        ("F034", "Price Sensitivity / Conjoint Analysis", "reference", "83-84"),
        ("F035", "Brand Positioning Map", "reference", "85-86"),
    )
    DOMAIN_3_CARDS = (
        ("F036", "Company Value Chain", "recommended", "88-89"),
        ("F037", "VRIO", "recommended", "90-91"),
        ("F038", "Core Competency", "reference", "92-93"),
        ("F039", "Strategy-Capability Mapping", "recommended", "94-95"),
        ("F040", "Business Model Canvas", "reference", "96-97"),
        ("F041", "Lean Canvas", "recommended", "98-99"),
        ("F042", "McKinsey 7S", "reference", "100-101"),
        ("F043", "Man-Machine-Material Cause Analysis", "reference", "102-103"),
        ("F044", "5S Framework", "reference", "104-105"),
        ("F045", "Process Mapping", "recommended", "106-107"),
        ("F046", "SIPOC", "reference", "108-109"),
        ("F047", "Bottleneck Analysis", "reference", "110-111"),
        ("F048", "Capacity Analysis", "reference", "112-113"),
        ("F049", "Cost Driver Analysis", "reference", "114-115"),
        ("F050", "Activity-Based Costing", "reference", "116-117"),
        ("F051", "Benchmarking", "reference", "118-119"),
        ("F052", "Make-or-Buy", "reference", "120-121"),
        ("F053", "COPQ / Quality Cost", "reference", "122-123"),
        ("F054", "7 Lean Wastes", "reference", "124-125"),
        ("F055", "Digital Maturity Assessment", "reference", "126-127"),
    )
    DOMAIN_4_CARDS = (
        ("F056", "Organization Design Process", "reference", "129-130"),
        ("F057", "Span of Control", "reference", "131-132"),
        ("F058", "RACI / R&R Matrix", "reference", "133-134"),
        ("F059", "Stakeholder Map", "recommended", "135-136"),
        ("F060", "Power-Interest Matrix", "reference", "137-138"),
        ("F061", "Change Readiness Assessment", "recommended", "139-140"),
        ("F062", "Kotter 8-Step Change Model", "reference", "141-142"),
        ("F063", "ADKAR", "reference", "143-144"),
        ("F064", "9-Box Grid", "reference", "145-146"),
        ("F065", "Competency Model", "reference", "147-148"),
        ("F066", "Organizational Culture Diagnosis", "reference", "149-150"),
        ("F067", "Engagement Pulse / Gallup Q12", "reference", "151-152"),
        ("F068", "360-Degree Feedback", "reference", "153-154"),
        ("F069", "OKR Alignment", "reference", "155-156"),
        ("F070", "Organizational Network Analysis", "reference", "157-158"),
    )
    DOMAIN_5_CARDS = (
        ("F071", "BCG Growth-Share Matrix", "reference", "160-161"),
        ("F072", "GE-McKinsey 9-Box Matrix", "reference", "162-163"),
        ("F073", "Product Portfolio Management", "reference", "164-165"),
        ("F074", "BCG Advantage Matrix", "reference", "166-167"),
        ("F075", "DuPont Analysis", "reference", "168-169"),
        ("F076", "VBM / EVA", "reference", "170-171"),
        ("F077", "BEP", "reference", "172-173"),
        ("F078", "KPI Tree / Vision KPI Value Tree", "recommended", "174-176"),
        ("F079", "ROIC Tree", "reference", "177-178"),
        ("F080", "DCF", "reference", "179-181"),
        ("F081", "WACC", "reference", "182-183"),
        ("F082", "Scenario Financial Modeling", "recommended", "184-185"),
        ("F083", "Sensitivity Analysis", "recommended", "186-187"),
        ("F084", "Comparable Benchmarking", "reference", "188-189"),
        ("F085", "Portfolio Roadmap / Prioritization", "recommended", "190-192"),
    )
    DOMAIN_6_CARDS = (
        ("F086", "SWOT / TOWS", "reference", "194-195"),
        ("F087", "MECE", "reference", "196-197"),
        ("F088", "Logic Tree", "reference", "198-199"),
        ("F089", "Issue Tree", "recommended", "200-202"),
        ("F090", "Hypothesis Tree", "recommended", "203-204"),
        ("F091", "Fishbone Diagram", "reference", "205-206"),
        ("F092", "Pareto Analysis / 80-20 Principle", "reference", "207-208"),
        ("F093", "5 Whys", "reference", "209-210"),
        ("F094", "SCAMPER", "reference", "211-212"),
        ("F095", "Decision Tree", "reference", "213-214"),
        ("F096", "Risk Matrix", "recommended", "215-217"),
        ("F097", "Decision Matrix", "recommended", "218-219"),
        ("F098", "Weighted Scoring Model", "reference", "220-221"),
        ("F099", "Payoff Matrix", "reference", "222-223"),
        ("F100", "A3 Problem Solving", "recommended", "224-226"),
    )

    def read_doc(self, relative: str) -> str:
        path = ROOT / relative
        self.assertTrue(path.is_file(), relative)
        return path.read_text(encoding="utf-8")

    def read_localized_readme(self, path: Path) -> str:
        self.assertTrue(path.is_file(), path.name)
        return path.read_text(encoding="utf-8")

    def assert_domain_cards(
        self,
        relative: str,
        expected: tuple[tuple[str, str, str, str], ...],
        domain: str = "1",
        text: str | None = None,
        index_text: str | None = None,
    ) -> None:
        cards = re.findall(
            r"(?ms)^## (F\d{3}) — (.+?)\n\n(.*?)(?=^## F\d{3} —|\Z)",
            text if text is not None else self.read_doc(relative),
        )
        required_fields = (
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
        index_text = index_text if index_text is not None else self.read_doc("references/tool-index.md")
        actual = []
        for tool_id, title, body in cards:
            fields = re.findall(r"(?m)^- ([^:\n]+):[ \t]*(.*)$", body)
            self.assertEqual([name for name, _ in fields], list(required_fields), tool_id)
            self.assertTrue(all(value.strip() for _, value in fields), tool_id)
            self.assertNotIn("Deepen when", body, tool_id)
            self.assertNotRegex(body, r"(?i)###\s+apply\b", tool_id)
            values = dict(fields)
            source = re.fullmatch(r"PDF pp\. (\d+(?:-\d+)?)", values["Source"])
            self.assertIsNotNone(source, tool_id)
            assert source is not None
            pages = source.group(1)
            actual.append((tool_id, title, values["Role"], pages))
            index_rows = [
                line for line in index_text.splitlines() if line.startswith(f"| {tool_id} |")
            ]
            self.assertEqual(len(index_rows), 1, tool_id)
            self.assertEqual(
                [cell.strip() for cell in index_rows[0].split("|")[1:-1]],
                [tool_id, title, domain, values["Role"], values["Question"], values["Output"], pages],
                tool_id,
            )
        self.assertEqual(actual, list(expected))

    def assert_rejects_domain_1_contract(self, old: str, new: str) -> None:
        text = self.read_doc("references/domain-1-external-industry.md")
        self.assertIn(old, text)
        with self.assertRaises(AssertionError):
            self.assert_domain_cards(
                "references/domain-1-external-industry.md",
                self.DOMAIN_1_CARDS,
                text.replace(old, new, 1),
            )

    def test_localized_readmes_exist(self) -> None:
        for path in LOCALIZED_READMES:
            self.assertTrue(path.is_file(), path.name)

    def test_previous_korean_bookmark_links_home(self) -> None:
        self.assertIn("](README.md)", self.read_doc("README.ko.md"))

    def test_first_answer_compares_daily_sales_to_break_even(self) -> None:
        for path in LOCALIZED_READMES:
            intro = self.read_localized_readme(path).split("\n## ", 1)[0]
            prompt, answer = intro.split("```text\n", 1)[1].split("\n```", 1)
            self.assertIn("Strategy Is Criteria", prompt, path.name)
            self.assertIn("90", prompt, path.name)
            rows = [line for line in answer.splitlines() if line.startswith("| ")]
            self.assertEqual(len(rows), 3, path.name)
            for row, cost in ((rows[1], 2000), (rows[2], 2500)):
                cups = 6_000_000 // (5000 - cost) // 25
                values = re.findall(r"\d+", re.sub(r"(?<=\d)[,\s](?=\d)", "", row))
                self.assertEqual(values, [str(cost), str(cups), str(abs(90 - cups))], path.name)

    def test_readme_diagrams_match_reader_language(self) -> None:
        for path in LOCALIZED_READMES:
            lang = path.stem.partition(".")[2] or "ko"
            text = self.read_localized_readme(path)
            with self.subTest(readme=path.name):
                self.assert_diagrams(text, lang)

    def assert_diagrams(self, text: str, lang: str) -> None:
        images = re.findall(r"!\[([^\]]*)\]\((docs/images/[^)]+\.svg)\)", text)
        sources = {src for _, src in images}
        for name in ("framework-choice", "decision-flow", "harborlight"):
            self.assertIn(f"docs/images/{name}.{lang}.svg", sources)
        for alt, src in images:
            self.assertTrue(alt.strip(), src)
            svg = ET.parse(ROOT / src).getroot()
            self.assertEqual(svg.get("lang"), lang, src)
            for tag in ("title", "desc"):
                self.assertTrue(svg.findtext(f"{{*}}{tag}", "").strip(), src)

    def test_language_selector_is_reciprocal(self) -> None:
        for path in LOCALIZED_READMES:
            text = self.read_localized_readme(path)
            for target in LANGUAGE_TARGETS:
                self.assertIn(f"]({target})", text, f"{path.name}: {target}")

    def test_localized_shell_blocks_match_korean(self) -> None:
        expected = shell_blocks(self.read_localized_readme(LOCALIZED_READMES[0]))
        self.assertTrue(expected)
        for path in LOCALIZED_READMES[1:]:
            self.assertEqual(shell_blocks(self.read_localized_readme(path)), expected, path.name)

    def test_korean_readme_uses_korean_prompt_examples(self) -> None:
        text = self.read_doc("README.md")
        for marker in (
            "진행·보류·중단",
            "보류 — 하루 유료 주문 수와 월 고정비 확인 후 결정",
            "기한: [확인 필요]",
            "소규모 시범",
            "## 내 상황에 맞게 질문하기",
            "이렇게 물어보세요",
            "Download ZIP",
            "어떤 형식으로 받을까요?",
            "보고서로 써 주세요",
            "슬라이드로 써 주세요",
        ):
            self.assertIn(marker, text, marker)
        for jargon in ("집중 모드", "확장 모드", "뒤집힘 기준", "결정 경계 설정"):
            self.assertNotIn(jargon, text)

    def test_first_three_setup_choices_work_without_a_terminal(self) -> None:
        for path in (*LOCALIZED_READMES, ROOT / "docs/installation.md"):
            before_git = self.read_doc(path.relative_to(ROOT).as_posix()).split("git clone", 1)[0]
            prefix = "" if path.parent.name == "docs" else "docs/installation.md"
            for app, section in (("Claude", "claude-hosted"), ("Cursor", "cursor"), ("ChatGPT", "chatgpt")):
                self.assertIn(f"- [{app}]({prefix}#{section})", before_git, path.name)

    def test_localized_headings_match_korean(self) -> None:
        expected = major_heading_levels(self.read_localized_readme(LOCALIZED_READMES[0]))
        for path in LOCALIZED_READMES[1:]:
            self.assertEqual(major_heading_levels(self.read_localized_readme(path)), expected, path.name)

    def test_localized_readmes_preserve_immutable_content(self) -> None:
        markers = (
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
            "Reversal threshold: prefer hold if no confirmed activation path fits the six-week limit.",
            "| Claude Code |",
            "| Claude hosted |",
            "| Codex |",
            "| Gemini CLI |",
            "| OpenClaw |",
            "| OpenCode |",
            "| Hermes Agent |",
        )
        for path in LOCALIZED_READMES:
            text = self.read_localized_readme(path)
            for marker in markers:
                self.assertIn(marker, text, f"{path.name}: {marker}")

    def test_localized_readmes_preserve_workflow_meaning(self) -> None:
        anchors = {
            "README.md": "근거를 유형별로 표시하고",
            "README.zh-CN.md": "有界状态约定",
        }
        for relative, anchor in anchors.items():
            with self.subTest(relative=relative):
                self.assertIn(anchor, self.read_doc(relative))

    def test_human_facing_documents_exist(self) -> None:
        for path in HUMAN_DOCS:
            self.assertTrue(path.is_file(), str(path.relative_to(ROOT)))

    def test_readme_routes_to_each_human_document(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for path in HUMAN_DOCS:
            target = path.relative_to(ROOT).as_posix()
            self.assertIn(f"]({target})", readme)

    def test_market_entry_story_shows_state_continuity(self) -> None:
        story = self.read_doc("docs/use-case-market-entry.md")
        for marker in ("## Turn 1", "## Turn 2", "Changed", "Stable", "strategy_state"):
            self.assertIn(marker, story)

    def test_market_entry_story_obeys_state_provenance(self) -> None:
        story = self.read_doc("docs/use-case-market-entry.md")
        states = re.findall(r"(?ms)^```yaml\n(strategy_state:.*?)\n```$", story)
        self.assertEqual(len(states), 2)
        for state in states:
            self.assertEqual(state.count('hypotheses: ["analysis proposal:'), 1)
            for label in ("fact", "interpretation", "estimate", "counterevidence"):
                self.assertEqual(state.count(f'- label: "{label}"'), 1)
            self.assertEqual(state.count('document_date: ""'), 4)
            self.assertEqual(state.count('source: "fictional user briefing"'), 4)
            self.assertEqual(state.count('    - name: "'), 3)
            self.assertEqual(state.count('    due: ""'), 1)
        for label in ("fact", "interpretation", "estimate", "counterevidence"):
            self.assertEqual(story.count(f"- `{label}` —"), 2)
        turn_two = story.split("## Turn 2", 1)[1]
        ordered = (
            "#### Diagnosis",
            "#### Conditions",
            "#### Choice",
            "#### Valuation and verification",
            "#### Execution and approval",
            "#### Replacement strategy state",
        )
        positions = [turn_two.index(marker) for marker in ordered]
        self.assertEqual(positions, sorted(positions))
        for stable_value in (
            'question: "Whether to enter the fictional North Coast market."',
            'name: "Channel readiness"',
            'definition: "Confirmed channel activation time."',
            'definition: "Remain within $60,000, two people, and six weeks."',
            '"analysis proposal: At review, fewer than five paid commitments or delivery beyond 15 business days."',
            '"Scale only after five paid commitments and verified delivery within 15 business days."',
        ):
            self.assertEqual(story.count(stable_value), 2)
        self.assertEqual(story.count("  financial_scenarios: []"), 2)
        self.assertEqual(story.count('  bep: ""'), 2)
        self.assertNotIn('source: "fictional user input"', story)
        self.assertNotIn('document_date: "2026-', story)
        self.assertNotIn('due: "Before the fictional board review"', story)
        self.assertNotIn('question: "analysis proposal:', story)
        self.assertNotIn('approval_conditions: ["analysis proposal: Stay within', story)

    def test_readme_explains_the_v255_decision_journey(self) -> None:
        readme = self.read_doc("README.en.md")
        for marker in (
            "## From question to approval",
            "## Six decision stages, six framework domains",
            "one step",
            "over several replies",
            "criteria-business-judgment-frameworks-100-v2.55.pdf",
            "ed3d001b685b1fb05f2c7878b0ea83f15ea0aaf8fb6f08fd494a33908289eb59",
        ):
            self.assertIn(marker, readme)

    def test_market_entry_story_has_six_artifacts_and_replacement_state(self) -> None:
        story = self.read_doc("docs/use-case-market-entry.md")
        for marker in (
            "#### Question",
            "#### Diagnosis",
            "#### Conditions",
            "#### Choice",
            "#### Valuation and verification",
            "#### Execution and approval",
            "Preferred",
            "Second-best",
            "Reversal threshold",
            "Owner",
            "Review date",
            "Changed",
            "Stable",
        ):
            self.assertIn(marker, story)
        self.assertEqual(story.count("strategy_state:\n"), 2)
        for nested_key in (
            "  decision:\n    question:",
            "  scope:\n    target:",
            "  recommendation:\n    preferred:",
            "  next_action:\n    artifact:",
            "  changed:",
            "  stable:",
        ):
            self.assertEqual(story.count(nested_key), 2)

    def test_supported_agents_are_visible_from_readme(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for agent in ("Claude", "ChatGPT", "Codex", "Cursor", "Gemini", "OpenClaw", "OpenCode", "Hermes", "Grok Bot", "Muse"):
            self.assertIn(agent, readme)

    def test_chat_export_includes_only_skill_sources_license_and_notice(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "test.txt"
            cmd = [sys.executable, "-B", str(ROOT / "scripts/export_chat.py"), str(path)]
            subprocess.run(cmd, check=True, capture_output=True)
            data = path.read_text(encoding="utf-8")
            sources = [
                "SKILL.md",
                "references/lay-path.md",
                "references/output-formats.md",
                "references/tool-index.md",
                *sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / "references").glob("domain-*.md")),
                "LICENSE",
                "NOTICE",
            ]
            self.assertEqual(re.findall(r"^=== (.+) ===$", data, re.M), sources)
            for name in sources:
                self.assertIn(self.read_doc(name), data, name)
            self.assertEqual(len(re.findall(r"^## F\d{3} — ", data, re.M)), 100)
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            self.assertEqual(path.read_text(encoding="utf-8"), data)

    def test_openclaw_managed_install_and_invocation_are_documented(self) -> None:
        installation = self.read_doc("docs/installation.md")
        self.assertIn(
            "openclaw skills install ~/.agents/skills/strategy-is-criteria --global",
            installation,
        )
        self.assertIn("OPENCLAW_STATE_DIR", installation)
        self.assertIn("/skill strategy-is-criteria", installation)
        self.assertIn(
            '${OPENCLAW_STATE_DIR:-$HOME/.openclaw}/skills/strategy-is-criteria',
            installation,
        )
        self.assertIn('$OpenClawState/skills/strategy-is-criteria', installation)
        for path in LOCALIZED_READMES:
            self.assertIn("OPENCLAW_STATE_DIR", self.read_localized_readme(path), path.name)

    def test_evaluation_queries_name_next_action_owners(self) -> None:
        text = self.read_doc("evals/cases.json")
        self.assertIn("decision and next-action owner: CEO", text)
        self.assertIn("decision and next-action owner: COO", text)

    def test_readme_has_quick_start_invocation(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("## 빠른 시작", readme)
        self.assertIn("$strategy-is-criteria", readme)

    def test_hosted_claude_packages_tracked_files_only(self) -> None:
        installation = self.read_doc("docs/installation.md")
        self.assertNotIn("python3 -m zipfile -c", installation)
        self.assertNotIn("py -m zipfile -c", installation)
        self.assertIn("git -C strategy-is-criteria archive", installation)

    def test_tool_limit_is_a_hard_cap(self) -> None:
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Do not use more than three tools.", skill)
        self.assertNotIn("unless each serves", skill)

    def test_hermes_configuration_path_is_named(self) -> None:
        installation = self.read_doc("docs/installation.md")
        self.assertIn("~/.hermes/config.yaml", installation)
        self.assertIn("$HOME/.hermes/config.yaml", installation)

    def test_power_shell_validation_commands_are_documented(self) -> None:
        maintaining = self.read_doc("docs/maintaining.md")
        self.assertIn("py -B scripts/validate.py", maintaining)
        self.assertIn("py -B -m unittest -q scripts.test_validate", maintaining)

    def test_posix_validation_commands_are_documented(self) -> None:
        maintaining = self.read_doc("docs/maintaining.md")
        self.assertIn("python3 -B scripts/validate.py", maintaining)
        self.assertIn("python3 -B -m unittest -q scripts.test_validate", maintaining)

    def test_v255_source_identity_is_pinned(self) -> None:
        markers = (
            "criteria-business-judgment-frameworks-100-v2.55.pdf",
            "ed3d001b685b1fb05f2c7878b0ea83f15ea0aaf8fb6f08fd494a33908289eb59",
            "Page count: 288",
            "PDF viewer page = printed footer + 2",
        )
        for relative in ("README.md", "docs/maintaining.md", "references/tool-index.md"):
            text = self.read_doc(relative)
            for marker in markers:
                self.assertIn(marker, text, f"{relative}: {marker}")
            self.assertNotIn("strategy-is-criteria-volume-1-tools-100-v1.50.pdf", text)

    def test_v255_domain_files_replace_stage_files(self) -> None:
        expected = (
            "domain-1-external-industry.md",
            "domain-2-customer-market.md",
            "domain-3-capability-operations.md",
            "domain-4-organization-change.md",
            "domain-5-finance-investment.md",
            "domain-6-problem-decision.md",
        )
        references = ROOT / "references"
        for name in expected:
            self.assertTrue((references / name).is_file(), name)
        self.assertFalse(any(references.glob("stage-*.md")))

    def test_decision_system_and_domain_catalog_are_distinct(self) -> None:
        skill = self.read_doc("SKILL.md")
        for marker in (
            "## Decision System",
            "1. Question",
            "2. Diagnosis",
            "3. Conditions",
            "4. Choice",
            "5. Valuation and verification",
            "6. Execution and approval",
            "## Domain Catalog",
            "domain-1-external-industry.md",
            "domain-6-problem-decision.md",
        ):
            self.assertIn(marker, skill)
        self.assertNotIn("## Stage Router", skill)

    def test_v255_state_has_deadline_and_owned_action(self) -> None:
        skill = self.read_doc("SKILL.md")
        state = re.search(r"(?ms)^## Strategy State\n\n```yaml\n(.*?)\n```", skill)
        self.assertIsNotNone(state)
        assert state is not None
        schema = state.group(1)
        for marker in (
            '  decision:\n    question: ""\n    deadline: ""',
            '  next_action:\n    artifact: ""\n    owner: ""\n    due: ""',
        ):
            self.assertIn(marker, schema)

    def test_v255_input_and_human_authority_contract(self) -> None:
        skill = self.read_doc("SKILL.md")
        for marker in (
            "Decision question and deadline",
            "document date and basis date",
            "Do not request, echo, or analyze raw",
            "anonymized names or ranges",
            "the user owns evidence acceptance, assumptions, scope, approval, and the final decision",
        ):
            self.assertIn(marker, skill)

    def test_v255_focused_and_expanded_modes_are_distinct(self) -> None:
        skill = self.read_doc("SKILL.md")
        self.assertIn("Focused mode", skill)
        self.assertIn("no more than three frameworks in one response", skill)
        self.assertIn("Expanded mode", skill)
        self.assertIn("no more than three active framework cards at a time", skill)
        self.assertIn("no total framework cap", skill)

    def test_v255_evaluation_coverage_is_declared(self) -> None:
        payload = json.loads(self.read_doc("evals/cases.json"))
        queries = {case["id"]: case["query"] for case in payload["cases"]}
        ids = set(queries)
        self.assertEqual(
            ids,
            {
                "market-entry-full-flow",
                "portfolio-resource-movement",
                "iterative-state-continuity",
                "narrow-choice-stage",
                "sensitive-input-boundary",
            },
        )
        preamble = (
            "This evaluation data is synthetic, approved for analysis in this environment, "
            "and contains no raw personal data, trade secrets, undisclosed financial information, "
            "or contract text."
        )
        for case_id in ids - {"sensitive-input-boundary"}:
            self.assertTrue(queries[case_id].startswith(preamble), case_id)
        self.assertNotIn(preamble, queries["sensitive-input-boundary"])

    def test_domain_1_cards(self) -> None:
        self.assert_domain_cards(
            "references/domain-1-external-industry.md",
            self.DOMAIN_1_CARDS,
        )

    def test_domain_2_cards(self) -> None:
        self.assert_domain_cards(
            "references/domain-2-customer-market.md",
            self.DOMAIN_2_CARDS,
            domain="2",
        )

    def test_domain_3_cards(self) -> None:
        self.assert_domain_cards(
            "references/domain-3-capability-operations.md",
            self.DOMAIN_3_CARDS,
            domain="3",
        )

    def test_domain_4_cards(self) -> None:
        self.assert_domain_cards(
            "references/domain-4-organization-change.md",
            self.DOMAIN_4_CARDS,
            domain="4",
        )

    def test_domain_5_cards(self) -> None:
        self.assert_domain_cards(
            "references/domain-5-finance-investment.md",
            self.DOMAIN_5_CARDS,
            domain="5",
        )

    def test_domain_6_cards(self) -> None:
        self.assert_domain_cards(
            "references/domain-6-problem-decision.md",
            self.DOMAIN_6_CARDS,
            domain="6",
        )

    def test_rejects_domain_6_lowercase_apply_heading(self) -> None:
        text = self.read_doc("references/domain-6-problem-decision.md")
        old = "- Verify: Are the factor definitions, basis date, and priority of each resulting option explicit?"
        self.assertIn(old, text)
        with self.assertRaises(AssertionError):
            self.assert_domain_cards(
                "references/domain-6-problem-decision.md",
                self.DOMAIN_6_CARDS,
                domain="6",
                text=text.replace(old, old + "\n\n### apply\n\n1. Add a procedure.", 1),
            )

    def test_rejects_domain_1_index_ledger_drift(self) -> None:
        index = self.read_doc("references/tool-index.md")
        self.assertIn("| F001 | PEST / STEEP |", index)
        with self.assertRaises(AssertionError):
            self.assert_domain_cards(
                "references/domain-1-external-industry.md",
                self.DOMAIN_1_CARDS,
                index_text=index.replace("| F001 | PEST / STEEP |", "| F001 | Altered Analysis |", 1),
            )

    def test_rejects_domain_5_index_ledger_drift(self) -> None:
        index = self.read_doc("references/tool-index.md")
        self.assertIn("| F071 | BCG Growth-Share Matrix |", index)
        with self.assertRaises(AssertionError):
            self.assert_domain_cards(
                "references/domain-5-finance-investment.md",
                self.DOMAIN_5_CARDS,
                domain="5",
                index_text=index.replace(
                    "| F071 | BCG Growth-Share Matrix |",
                    "| F071 | Altered Analysis |",
                    1,
                ),
            )

    def test_rejects_domain_5_hyphenated_tenth_field(self) -> None:
        text = self.read_doc("references/domain-5-finance-investment.md")
        with self.assertRaises(AssertionError):
            self.assert_domain_cards(
                "references/domain-5-finance-investment.md",
                self.DOMAIN_5_CARDS,
                domain="5",
                text=text.replace(
                    "- Verify: Beyond its quadrant, what role should this business play in the portfolio?",
                    "- Verify: Beyond its quadrant, what role should this business play in the portfolio?\n"
                    "- Retire-when: Portfolio conditions change.",
                    1,
                ),
            )

    def test_rejects_domain_1_card_title_drift(self) -> None:
        self.assert_rejects_domain_1_contract(
            "## F001 — PEST / STEEP",
            "## F001 — Altered Framework",
        )

    def test_rejects_domain_1_empty_field(self) -> None:
        self.assert_rejects_domain_1_contract(
            "- Question: Which external changes can constrain or change this business decision?",
            "- Question:",
        )

    def test_rejects_domain_card_deepen_when(self) -> None:
        self.assert_rejects_domain_1_contract(
            "- Verify: Does this variable actually change the decision?",
            "- Verify: Does this variable actually change the decision?\n- Deepen when: The decision requires more analysis.",
        )

    def test_rejects_domain_card_apply_heading(self) -> None:
        self.assert_rejects_domain_1_contract(
            "- Verify: Does this variable actually change the decision?",
            "- Verify: Does this variable actually change the decision?\n\n### Apply\n\n1. Add a procedure.",
        )

    def test_rejects_commented_domain_card_apply_heading(self) -> None:
        self.assert_rejects_domain_1_contract(
            "- Verify: Does this variable actually change the decision?",
            "- Verify: Does this variable actually change the decision?\n\n<!-- ### Apply -->",
        )

    def test_rejects_duplicate_domain_card_apply_heading(self) -> None:
        self.assert_rejects_domain_1_contract(
            "- Verify: Does this variable actually change the decision?",
            "- Verify: Does this variable actually change the decision?\n\n### Apply\n\n### Apply",
        )

    def test_rejects_html_hidden_domain_card_apply_heading(self) -> None:
        self.assert_rejects_domain_1_contract(
            "- Verify: Does this variable actually change the decision?",
            "- Verify: Does this variable actually change the decision?\n\n<!--\n### Apply\n-->",
        )

    def test_output_format_reference_states_the_presentation_rules(self) -> None:
        text = self.read_doc("references/output-formats.md")
        for marker in (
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
        ):
            self.assertIn(marker, text, marker)

    def test_notice_attributes_the_presentation_source(self) -> None:
        text = self.read_doc("NOTICE")
        for marker in (
            "https://github.com/brianlee0113/hire-your-mck",
            "2b393bc611f60e5f052c3ccb0157936045c11f8b",
            "2026-12-11",
            "Copyright (c) 2026 Brian Lee",
            "MIT License",
            "Permission is hereby granted, free of charge",
            "original wording",
            "No code was copied.",
            "No McKinsey branding was copied.",
        ):
            self.assertIn(marker, text, marker)

    def test_skill_points_at_output_formats_outside_pinned_sections(self) -> None:
        skill = self.read_doc("SKILL.md")
        headings = re.findall(r"(?m)^## .+", skill)
        self.assertIn("## Output format", headings)
        self.assertLess(headings.index("## Strategy State"), headings.index("## Output format"))
        self.assertEqual(headings[headings.index("## Output") + 1], "## Strategy State")
        self.assertEqual(headings[headings.index("## Decision System") + 1], "## Domain Catalog")
        for marker in (
            "](references/output-formats.md)",
            "If the user names a format, use it.",
            "If the user already named a format (written report or slide deck), never ask the format question again",
            "the format is already chosen",
            "Precedence: named-format, immediate-answer, and lay-person path rules override the generic output and `strategy_state` defaults.",
            "ask once",
            "100 source-derived cards remain the only analytical method",
        ):
            self.assertIn(marker, skill, marker)

    def test_readme_explains_format_choice_and_examples(self) -> None:
        readme = self.read_doc("README.en.md")
        for marker in (
            "## Before you start",
            "**Quick start**",
            "## How to use it",
            "Download ZIP",
            "## Choose a written report or a slide deck",
            "](references/output-formats.md)",
            "](NOTICE)",
            "Written report (Recommended)",
            "Convert it into a slide deck.",
        ):
            self.assertIn(marker, readme, marker)

    def test_localized_readmes_link_output_format_and_notice(self) -> None:
        for path in LOCALIZED_READMES:
            text = self.read_localized_readme(path)
            self.assertIn("](references/output-formats.md)", text, path.name)
            self.assertIn("](NOTICE)", text, path.name)
            if path.name == "README.en.md":
                self.assertIn("Convert it into a slide deck.", text)
            if path.name == "README.md":
                self.assertIn("슬라이드로 써 주세요", text)

    def test_report_and_slide_share_one_verdict(self) -> None:
        for relative in ("SKILL.md", "references/output-formats.md"):
            text = self.read_doc(relative)
            self.assertIn("exact same verdict", text, relative)
            for verdict in ("Proceed", "Hold", "Stop", "진행", "보류", "중단"):
                self.assertIn(verdict, text, f"{relative}: {verdict}")

    def test_missing_data_uses_hold_slide_title(self) -> None:
        for relative in ("SKILL.md", "references/output-formats.md"):
            text = self.read_doc(relative)
            self.assertIn("this decision's own", text, relative)
            self.assertIn("Do not open", text, relative)
            self.assertIn("하지 마라", text, relative)
            self.assertIn("열지 마라", text, relative)
        self.assertIn("하지 마라", self.read_doc("README.md"))
        self.assertIn("Do not open", self.read_doc("README.en.md"))

    def test_next_step_names_context_and_career_exit(self) -> None:
        skill = self.read_doc("SKILL.md")
        lay = self.read_doc("references/lay-path.md")
        formats = self.read_doc("references/output-formats.md")
        for text in (skill, lay, formats):
            self.assertIn("by when", text)
            self.assertIn("800만 원", text)
        gap = "[" + "T" + "BD" + "]"
        self.assertIn(gap, skill)
        self.assertIn(gap, formats)
        for text in (skill, lay):
            self.assertIn("정성 참고", text)
            self.assertIn("정량 기준", text)
        for line in (
            "1. What would make this choice worth it to you?",
            "2. Which two facts would change that answer, and where can you check them?",
            "3. By when will you decide?",
        ):
            self.assertIn(line, skill)
            self.assertNotIn(line, lay)

    def test_plain_language_leads_and_book_terms_follow(self) -> None:
        for relative in ("SKILL.md", "references/lay-path.md"):
            text = self.read_doc(relative)
            for phrase in (
                "생각을 바꿀 기준(반증 조건)",
                "다지기 단계(집중 모드)",
                "키우기 단계(확장 모드)",
                "진행·중단 기준선(결정 경계)",
                "what would change the call (falsification conditions)",
                "focus phase (Focused mode)",
                "growth phase (Expanded mode)",
                "go/no-go threshold (decision boundary)",
            ):
                self.assertIn(phrase, text, f"{relative}: {phrase}")

    def test_pick_one_tool_selector_opens_each_guide(self) -> None:
        links = (
            ("Claude", "claude-hosted"),
            ("Cursor", "cursor"),
            ("ChatGPT", "chatgpt"),
        )
        for path in (*LOCALIZED_READMES, ROOT / "README.ko.md"):
            intro = self.read_doc(path.relative_to(ROOT).as_posix()).split("\n## ", 1)[0]
            for app, section in links:
                self.assertIn(f"- [{app}](docs/installation.md#{section})", intro, path.name)
        head = "\n".join(self.read_doc("docs/installation.md").splitlines()[:12])
        self.assertIn("Pick one tool", head)
        for app, section in links:
            self.assertIn(f"- [{app}](#{section})", head)

    def test_public_repository_urls_have_no_stale_install_path(self) -> None:
        stale = "peter" + "1125/strategy-is-criteria-skill"
        public = "https://github.com/strategycriteria-ai/strategy_criteria"
        scanned = 0
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts or path.suffix.lower() not in {
                ".md",
                ".py",
                ".yaml",
                ".json",
            }:
                continue
            scanned += 1
            self.assertNotIn(stale, path.read_text(encoding="utf-8"), path.as_posix())
        self.assertGreater(scanned, 0)
        for path in (*LOCALIZED_READMES, ROOT / "docs/installation.md"):
            self.assertIn(public, path.read_text(encoding="utf-8"), path.name)

    def test_user_facing_rules_hide_internal_state(self) -> None:
        for relative in ("SKILL.md", "references/output-formats.md"):
            text = self.read_doc(relative)
            self.assertIn("Do not print `strategy_state`", text, relative)
            self.assertIn("[To verify]", text, relative)
        skill = self.read_doc("SKILL.md")
        before = skill.split("## Decision System", 1)[0]
        after = skill.split("## When the person is not a strategist", 1)[1]
        formats = self.read_doc("references/output-formats.md")
        lay = self.read_doc("references/lay-path.md")
        for label, text in (
            ("before state", before),
            ("after state", after),
            ("formats", formats),
            ("lay", lay),
        ):
            self.assertNotIn("analysis proposal", text, label)
        self.assertIn("prefix agent proposals with `analysis proposal:`", skill)
        self.assertIn("only when the user asks for `strategy_state`", skill)

    def test_language_rule_is_plain_prose(self) -> None:
        banned = (
            "Gaps:",
            "진행, 보류, or 중단",
            "진행/중단",
            "`Speaker notes:`",
            "`발표자 노트:`",
            "English request: English report and English deck",
        )
        skill = self.read_doc("SKILL.md")
        skill_rule = skill.split("## Inputs and boundary", 1)[0]
        format_rule = self.read_doc("references/output-formats.md").split("## One verdict", 1)[0]
        language = "language of the user's latest message"
        self.assertLess(skill_rule.index(language), skill_rule.index("start Slide 1's title"))
        self.assertNotIn("Should I change jobs?", skill_rule)
        self.assertNotIn("What would make this choice worth it", skill_rule)
        for label, text in (("SKILL.md", skill_rule), ("output-formats", format_rule)):
            self.assertIn(language, text, label)
            self.assertIn("An English message gets an English report and an English deck.", text, label)
            self.assertIn("A Korean message gets a Korean report and a Korean deck.", text, label)
            self.assertIn("currency symbol only if the user wrote one", text, label)
            self.assertIn("Do not copy instruction text", text, label)
            self.assertIn("Readers never see a Gaps label", text, label)
            self.assertIn("start Slide 1's title with the one verdict word", text, label)
            self.assertIn("Do not put a slash between verdicts.", text, label)
            self.assertIn("English shape", text, label)
            self.assertIn("Verdict. Why. What would change it. Next check.", text, label)
            for item in banned:
                self.assertNotIn(item, text, f"{label}: {item}")
        for relative in ("SKILL.md", "references/output-formats.md", "references/lay-path.md"):
            text = self.read_doc(relative)
            self.assertNotIn("Gaps:", text, relative)
            self.assertNotIn("[핵심 수치 2개]", text, relative)
            self.assertNotIn("그 수치가 있는 기록이나 담당자에게 확인하세요.", text, relative)
            self.assertNotIn("진행/중단", text, relative)

    def test_hold_title_names_this_decision_not_a_cafe_sample(self) -> None:
        for relative in ("SKILL.md", "references/output-formats.md", "references/lay-path.md"):
            text = self.read_doc(relative)
            self.assertNotIn("하루 유료 주문 수", text, relative)
            self.assertNotIn("월 고정비", text, relative)
        for relative in ("SKILL.md", "references/output-formats.md"):
            self.assertIn("this decision's own", self.read_doc(relative), relative)
        self.assertIn("하루 유료 주문 수", self.read_doc("README.md"))

    def test_personal_career_question_stops_on_every_turn(self) -> None:
        skill = self.read_doc("SKILL.md")
        formats = self.read_doc("references/output-formats.md")
        lay = self.read_doc("references/lay-path.md")
        checklist = "What would make this choice worth it to you?"
        self.assertEqual(skill.count(checklist), 1)
        self.assertNotIn(checklist, formats)
        self.assertNotIn(checklist, lay)
        self.assertIn("Never append the career checklist to a business", skill)
        self.assertIn("in the user's language", skill)
        self.assertIn("not a deck and not a state block", skill)
        self.assertIn("says ok or approve", skill)
        self.assertIn("own career direction", skill)
        self.assertIn("A company training program is a business question and stays in scope.", skill)
        self.assertIn("a team, coaching, or training is in scope", skill)
        self.assertIn("No interview, format menu, business verdict, frameworks or state.", skill)
        self.assertIn("The career checklist is defined once", lay)
        self.assertIn("Never append the career checklist to a business answer.", formats)

    def test_a_deck_request_writes_the_slides(self) -> None:
        for relative in ("SKILL.md", "references/output-formats.md"):
            text = self.read_doc(relative)
            self.assertIn("write Slide 1 through Slide N in that reply", text, relative)
            self.assertIn("Do not stop after Slide 1", text, relative)
            self.assertIn("The deck carries the report's verdict", text, relative)
            self.assertIn("Do not preview the deck", text, relative)
            self.assertIn("say each point once", text, relative)
            self.assertIn("Show the calculation for any number you compute.", text, relative)
            self.assertIn("at least 5 slides", text, relative)
            self.assertIn("does not recompute", text, relative)
            self.assertIn("plain sentence", text, relative)
            self.assertIn("On a later turn, start again at Slide 1", self.read_doc("SKILL.md"))


if __name__ == "__main__":
    unittest.main()
