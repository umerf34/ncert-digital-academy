# Batch 3 QA report

Date: 1 January 2027  
Scope: Class 10 Mathematics chapters 1–7, NCERT 2026-27 titles from `RESEARCH/curriculum.json`.

- C10-MATH-CH01 Real Numbers
- C10-MATH-CH02 Polynomials
- C10-MATH-CH03 Pair of Linear Equations in Two Variables
- C10-MATH-CH04 Quadratic Equations
- C10-MATH-CH05 Arithmetic Progressions
- C10-MATH-CH06 Triangles
- C10-MATH-CH07 Coordinate Geometry

Each chapter has deliverables A–M, content in `content/<ID>/chapter.json` and `learn.md`, a 32-question MCQ bank, a 10-question chapter test, and one interactive visualisation. Equations on the site use KaTeX. Display equations in the PDFs are rendered with matplotlib mathtext.

## Simulations
- Real Numbers: Euclid steps, prime factors, HCF and LCM. For 96 and 404 the page reports HCF 4 and LCM 9696.
- Polynomials: coefficient sliders, marked zeroes, sum and product. Default graph is \(y = x^2 - 5x + 6\) with zeroes 2 and 3.
- Pair of linear equations: intersecting, coincident and parallel cases. Default pair gives \(x = 3\), \(y = 2\).
- Quadratic equations: discriminant, nature of roots and parabola. Default \(D = 1\), roots 2 and 3.
- Arithmetic progressions: terms, \(a_n\) and \(S_n\). Default \(a = 3\), \(d = 4\), \(n = 10\) gives \(a_{10} = 39\) and \(S_{10} = 210\).
- Triangles: draggable point D with DE kept parallel to BC. The ratios AD/DB and AE/EC stay equal.
- Coordinate geometry: draggable points, distance, midpoint and section point.

## Checks
- `scripts/qa_verify.py --skip-links` recomputed HCF, LCM, zero relations, linear pairs, quadratic roots, AP terms and sums, BPT ratios, area ratios, distances, midpoints and section points, and checked MCQ and test keys.
- Result: 154 checks, 0 errors.
- Built-site link check: 0 broken links.
- All 77 Class 10 Mathematics PDFs exist. Each revision PDF is 1 page.
- PDF pages inspected as images: quadratic formula sheet, AP study page, Real Numbers revision, Triangles study page, quadratic solved examples, AP revision. Display formulae are typeset. Solved examples include aligned mathtext steps.
- Desktop and mobile checks covered chapter pages for Real Numbers, Quadratic Equations and Coordinate Geometry, plus all seven simulations. KaTeX rendered with no `.katex-error`. Chapter PDF links returned `application/pdf`.

## Fixes during QA
- Mathtext rejected `\le` and HTML `&lt;` in Euclid's lemma. The PDF renderer now maps these to `\leq` and `<`.
- Mathtext rejected `\bigl` and `\bigr` in the AP sum. Those delimiters are removed before rendering.
- The first polynomial grapher squeezed the sliders and clipped the parabola. The controls now sit above the graph, the vertical scale shows the zeroes, and the equation text uses proper signs.
- Factor display in the HCF lab now uses superscript exponents.
- Coordinate-plotter point labels were enlarged.

## Notes
- CBSE 2026-27 asks for a proof of the basic proportionality theorem. The converse and the similarity criteria are stated without proof.
- Inline formulae inside PDF paragraphs are converted to readable Unicode. Display equations remain mathtext images.
- On a narrow screen the chapter tab row scrolls sideways. The existing layout was kept because a visual redesign is still pending.
- Class 10 Mathematics chapters 8–14 are not part of this batch.
