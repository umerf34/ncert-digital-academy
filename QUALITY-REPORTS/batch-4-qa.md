# Batch 4 QA report

Date: 1 January 2027  
Scope: Class 10 Mathematics chapters 8–14, titles from `RESEARCH/curriculum.json`, within the CBSE 2026-27 rationalised limits.

- C10-MATH-CH08 Introduction to Trigonometry
- C10-MATH-CH09 Some Applications of Trigonometry
- C10-MATH-CH10 Circles
- C10-MATH-CH11 Areas Related to Circles
- C10-MATH-CH12 Surface Areas and Volumes
- C10-MATH-CH13 Statistics
- C10-MATH-CH14 Probability

Each chapter has deliverables A–M, content in `content/<ID>/chapter.json` and `learn.md`, a 32-question MCQ bank, a 10-question chapter test, aligned worked steps, and one interactive visualisation. Site equations use KaTeX. PDF display equations use matplotlib mathtext.

## Syllabus limits followed
- Heights and distances use at most two right triangles and the angles 30°, 45° and 60°.
- Segment-area problems use central angles 60°, 90° and 120°.
- Combined-solid work uses two of: cuboid, sphere, hemisphere, right circular cylinder and right circular cone. The worked solid is a cylinder with a hemisphere.

## Simulations
- Trigonometry explorer: angle slider, right triangle, unit circle, six ratios, and the identity check. At 30°, sin = 0.5000 and sin²θ + cos²θ = 1.
- Heights and distances: angles 30°, 45° and 60°. At 45° and 20 m the height is 20 m.
- Circle tangent explorer: draggable external point. The two tangent lengths stay equal.
- Sector and segment: radius and angle controls. At r = 7 and 90°, arc = 11, sector area = 38.5, minor segment = 14, using π = 22/7.
- Combined solids: radius and height sliders with an SVG of a cylinder and hemisphere. At r = 7 cm and h = 10 cm the exposed surface is 902 cm².
- Statistics lab: editable frequencies, histogram, ogive, mean, median and mode. Default table gives mean 27 and median 28.
- Probability lab: coin, die and card trials, with live frequency against the theoretical probability.

## Checks
- `scripts/qa_verify.py --skip-links`: 211 checks, 0 errors.
- Built-site link check: 0 broken links.
- Class 10 Mathematics now has 154 PDFs. Each new revision PDF is 1 page.
- PDF pages inspected: trigonometry study page, areas solved examples, statistics revision, probability formula sheet. After the mathtext fix, median, mode and segment steps are typeset.
- Desktop and mobile checks covered chapters 8, 11, 13 and 14, plus all seven simulations. KaTeX reported no errors. Chapter PDF links returned `application/pdf`.

## Fixes during QA
- Replacing `\le` with `\leq` had also changed `\left` into `\leqft`, so some statistics formulae fell back to raw LaTeX. Delimiters are now removed before that replacement.
- Long display formulae were split onto separate lines so the median and mode formulae fit a narrow screen.
- Batch 3 worksheet fills are restored after the chapter builders run, so a later deploy does not replace them with placeholder blanks.

## Notes
- Inline formulae inside PDF paragraphs are converted to readable Unicode. Display equations remain mathtext images.
- On a narrow screen the chapter tab row still scrolls sideways. The existing layout was kept because a visual redesign is still pending.
- `/favicon.ico` is not published. Chapter pages do not depend on it.
