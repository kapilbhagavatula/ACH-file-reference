# Changelog

Meaningful knowledge and feature changes, newest first.

## 2026-11-26 — Plugin pack v1.0.0 (phases 2 and 5, first pass)

- Shared knowledge architecture: `data/record_layouts.json` (101 fields, 11 layouts, stable IDs, authority and source on every field), `sec_codes.json` (23 codes), transaction, service-class, description, addenda, return and NOC code files, `batching_rules.json` (BAT-001…015), `validation_rules.json` (VR-001…024).
- Knowledge files `knowledge/00`–`10`, of which 02–06 are generated from data; 10 batching scenarios built and validated by code.
- Requirements Studio templates and a worked outbound-batching example (BUS/FR/FS/ERR/AC/TC with traceability).
- ChatGPT skill: `skill/SKILL.md`, `skill/PLUGIN_BRIEF.md`; `tools/build_pack.py` packages the current repo knowledge into `dist/ach-file-intelligence-v1.0.0.zip` and a single-file Markdown/PDF edition.
- Tools: `achlib.py`, `ach_tool.py` (decode/validate CLI), `test_knowledge.py` (positions, lengths, authority labels, sample-record lengths, scenario outcomes).
- Disclaimer added to every knowledge file, the skill and the requirements footer.
- Website (`index.html`, `nacha-reference.md`) unchanged in this release.

## 2026-11-26 — Phase 1: audit and preserve

- Added project archive: `project/PROJECT_CONTEXT.md`, `DECISIONS_LOG.md`, `KNOWLEDGE_CATALOG.md`, `SOURCE_REGISTER.md`, `CHANGELOG.md`, `OPEN_QUESTIONS.md`.
- Archived the 49-question quiz bank from course v1 to `archive/QUIZ_BANK_V1.md`.
- Ran structural checks: all 12 decoder layouts are contiguous 1–94; all 88 Markdown layout rows have consistent lengths.
- No changes to `index.html` or `nacha-reference.md`.

## 2026-11-25 — Published reference site (v1.0)

- Published `index.html`, `nacha-reference.md`, `README.md`, `gpt-instructions.md` to GitHub Pages (`ACH-reference-`).
- Made all content generic: removed the maintainer name and an employer-named example label.
- Site features: Markdown rendering, contents nav, search, Record Decoder with file validation (lengths, check digits, trace prefixes, addenda flags, batch and file controls, padding), Entry Builder (PPD, CCD, WEB, CIE), decode buttons on sample records, local-preview file picker.

## 2026-11-25 — Course modules 1–8 completed

- Taught and recorded 8 modules with 25 learner Q&As, including high-volume ODFI file headers, Fed routing guidance, Company ID strategy, trace-number uniqueness, account-number justification, WEB vs CIE, CIE scope, debit/credit perspective, returns and NOCs from the RDFI side, return batching and padding placement.
- Corrections recorded during teaching: invalid example routing `123456789` (check digit should be 0); a CIE example check digit fixed (06100005 → 2); Fed duplicate-detection criteria updated for the modernized platform.

## 2026-11-24 — Course v1 (interactive page)

- First interactive course with a colour-coded decoder, entry builder, 8 module quizzes and a final exam (49 questions).
- Restyled the same day: record-type colours, legend, progress bar.
