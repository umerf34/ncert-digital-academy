# NCERT Digital Academy

Free, static learning website for Indian students in Classes 8, 9 and 10. It covers Physics and Mathematics for the 2026-27 NCERT books.

Physics is taught inside NCERT Science. This site lists Physics separately and keeps the original NCERT chapter numbers and titles.

The live site is published with GitHub Pages.

## What is in this repository

| Path | Purpose |
|---|---|
| `RESEARCH/` | Verified curriculum database, checklist, sources and roadmap |
| `CLASS-8/`, `CLASS-9/`, `CLASS-10/` | Chapter files by class and subject |
| `WEBSITE/` | Site source: CSS, JavaScript, simulations |
| `content/` | Pilot chapter source JSON |
| `scripts/` | PDF generation, site build and QA |
| `QUALITY-REPORTS/` | QA notes |
| `PROGRESS.md` | Master tracker |

Each class folder uses:

`PHYSICS` or `MATHEMATICS` / `STUDY-PDF`, `LECTURE-NOTES`, `PRACTICE-SHEETS`, `MCQ`, `ANSWER-KEYS`, `SIMULATIONS`, plus revision, formulae, solved examples, tests, homework, lessons and summaries.

## Pilot chapters in this release

- Class 10 Physics: Light – Reflection and Refraction (NCERT Science Chapter 9)
- Class 8 Mathematics: A Square and a Cube (Ganita Prakash Part I, Chapter 1)

All 58 curriculum chapters appear on the site. Chapters that are not yet produced are marked **Coming soon**.

## Run locally

```bash
python3 -m pip install reportlab matplotlib pillow pypdf
python3 scripts/fill_questions.py
python3 scripts/generate_pdfs.py
python3 scripts/qa_verify.py --skip-links
python3 scripts/build_site.py
python3 scripts/qa_verify.py --links-only --site _site
python3 -m http.server 8080 --directory _site
```

Open `http://localhost:8080`.

## How to add a chapter

1. Confirm the chapter ID, book, number and title in `RESEARCH/curriculum.json`. Do not invent chapters.
2. Add `content/<CHAPTER-ID>/chapter.json` using the pilot files as the template.
3. Point `scripts/generate_pdfs.py` and `scripts/build_site.py` at the new ID, or extend those scripts to discover every `content/*/chapter.json`.
4. Put generated PDFs in the matching `CLASS-*/SUBJECT/` folders.
5. Run the QA script. Do not publish an answer key that fails verification.
6. Update `PROGRESS.md`.

## How to regenerate PDFs

PDF source is the chapter JSON plus `scripts/generate_pdfs.py`.

```bash
python3 scripts/fill_questions.py
python3 scripts/fill_questions_batch2.py
python3 scripts/apply_latex.py
python3 scripts/generate_pdfs.py
```

Lesson prose is also exported to `content/<CHAPTER-ID>/learn.md`, separate from the site layout. Formulae carry a `latex` field. The website renders that LaTeX with self-hosted KaTeX. PDFs typeset the same LaTeX with matplotlib mathtext.

The GitHub Actions workflow regenerates PDFs, runs QA, builds the site and deploys to Pages on every push to `main`.

## Content rules

- Simple English and original explanations
- No copied NCERT text
- SI units
- NCERT New Cartesian sign convention for mirrors and lenses
- Simulations only show models that match the chapter formulae

## Licence and sources

Chapter numbers and titles come from the research files in `RESEARCH/`. Official textbook links are listed there. Learning material on this site is original.
