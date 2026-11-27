# Decisions log

Newest first. Each entry: date · decision · why.

| Date | Decision | Why |
| --- | --- | --- |
| 2026-11-26 | Every file, the skill and every generated requirement carries the disclaimer: directional, based on public Nacha information incl. the Developer Guide; must be approved by Nacha experts (AAPs); author accepts no responsibility | Owner's instruction; limits reliance on unverified content |
| 2026-11-26 | Plugin target = a ChatGPT **skill** in the open Agent Skills format (SKILL.md + references + data + scripts, uploaded as a ZIP), usable inside a ChatGPT plugin; plus a single-file PDF/Markdown edition | Current OpenAI workflow: plugins package skills; custom GPTs are being retired |
| 2026-11-26 | Rename the repo `ACH-reference-` → `ACH-reference` | Owner approved; matches the brief's URL |
| 2026-11-26 | Batching rule IDs use `BAT-###` (not `BR-`) | Avoids collision with business-requirement IDs in generated requirements |
| 2026-11-26 | Structured data in `data/*.json` is the source of truth; knowledge files 02, 03, 04, 05, 06 are generated from it by scripts | One definition, no drift |
| 2026-11-26 | Evolve the site into **ACH File Intelligence** per the product brief; work in seven phases, starting with an audit, not a redesign | Preserve accumulated knowledge and change incrementally |
| 2026-11-26 | The repository is the long-term source of truth; project knowledge lives in `project/` files | Conversation history is not durable or shareable |
| 2026-11-26 | Target a ChatGPT plugin/skills workflow, not a custom GPT as the permanent target; no Forge app, no Confluence dependency, no connected service for the first plugin | Product brief; keeps the first plugin knowledge-only |
| 2026-11-26 | Every rule carries an authority label (official public Nacha · licensed Rules needing verification · institution policy · engineering recommendation · illustrative · unverified) | Never present a recommendation as a Nacha rule |
| 2026-11-26 | Archive the v1 course quiz bank (49 questions) in `archive/QUIZ_BANK_V1.md` | It was not in the repo; brief says don't silently discard earlier work |
| 2026-11-25 | Public content must be fully generic: removed the maintainer name and an employer-named example label (now `DFB XFER`) | Public repo; no employer or personal references |
| 2026-11-25 | Host on GitHub Pages; repository created as `ACH-reference-` | Free, versioned, editable in the browser |
| 2026-11-25 | One Markdown file (`nacha-reference.md`) feeds both the web page and the ChatGPT knowledge upload; `index.html` renders it at load | Update in one place |
| 2026-11-25 | Deliver to ChatGPT (custom GPT instructions as an interim step) rather than a Claude skill | The user's workplace uses ChatGPT |
| 2026-11-25 | Don't hard-code a Federal Reserve destination routing number; it must be confirmed through each bank's FedACH arrangement | No single public value; a wrong value misroutes files |
| 2026-11-25 | Allow Federal Reserve (frbservices.org) sources only for FedACH-specific points, clearly labelled | Nacha does not publish FedACH operational details |
| 2026-11-25 | Restructure learning into module-by-module teaching with quizzes and a master notes doc; learner questions become content | Learner-driven depth; durable record of Q&A |
| 2026-11-25 | Use valid example routing numbers (e.g. `123456780`); note that `123456789` fails the check digit | Examples must pass the validations they teach |
| 2026-11-24 | Build an interactive course (decoder, entry builder, quizzes) using only official Nacha sources; focus on PPD, CCD, WEB, CIE plus an overview of structurally different SEC codes | Original learning goal |
