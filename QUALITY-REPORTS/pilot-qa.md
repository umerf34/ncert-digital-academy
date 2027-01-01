# Pilot QA report

Date: 1 January 2027  
Scope: site foundation for 58 curriculum chapters, plus full production of:

- C10-PHY-CH09 Light – Reflection and Refraction (NCERT Science Class 10, Chapter 9)
- C8-MATH-P1-CH01 A Square and a Cube (Ganita Prakash Class 8, Part I, Chapter 1)

## What was checked

### Curriculum
- `RESEARCH/curriculum.json` lists 58 included chapters. The site builder asserts this count.
- No extra chapters were invented. Coming-soon pages use the curriculum title, book, chapter number and objectives.
- Class 8 Mathematics Part I Chapter 1 is confirmed as “A Square and a Cube”.

### Numerical recomputation
`scripts/qa_verify.py` independently recomputes every stored numerical check:

- Mirror formula `1/v + 1/u = 1/f` and `m = −v/u`
- Lens formula `1/v − 1/u = 1/f` and `m = v/u`
- Power `P = 1/f` with focal length in metres
- Snell's law `n1 sin i = n2 sin r`
- Square roots, cube roots, smallest square/cube multipliers, odd-number sums

All stored solved-example checks and the `numericals` lists passed.

Worked values confirmed:

| Item | Result |
|---|---|
| Convex mirror R = 2.4 m, u = −3.6 m | v = +0.90 m, m = +0.25 |
| Concave mirror f = −20 cm, u = −30 cm | v = −60 cm, m = −2 |
| Air to glass n = 1.50, i = 30° | r ≈ 19.47° |
| Convex lens f = 16 cm, u = −24 cm | v = +48 cm, m = −2 |
| Concave lens f = −20 cm, u = −20 cm | v = −10 cm, m = +0.50 |
| Concave lens f = −50 cm | P = −2.0 D |
| √1764 | 42 |
| 648 made square | multiply by 2, root 36 |
| ∛13824 | 24 |
| 1323 made cube | multiply by 7 |
| √784 | 28 m side |
| √180 nearest integer | 13 |

### MCQ keys
- Each pilot MCQ bank has 32 questions, above the required 30.
- Every key is an in-range option index and has an explanation.
- Spot checks recomputed independently, including mirror formula wording, lens formula wording, n = 1.5, lens powers +2.0 D + 0.5 D = +2.5 D, 15² = 225, 6³ = 216, sum of first 10 odd numbers = 100, √324 = 18, ∛729 = 9, 11³ = 1331.
- Chapter-test keys for v = −60 cm, P = +4 D, √576 = 24 and ∛2197 = 13 were recomputed.

Answer keys were published only after this verification passed.

### Units
- Mirror and lens distances in examples are in cm or m, and the unit is stated.
- Power examples convert centimetres to metres before using `P = 1/f`.
- Area and volume examples keep matching length units (m² with m, cm³ with cm).

### Links and files
- The built site contains 58 chapter pages: 2 ready, 56 coming soon.
- Internal links and local PDF/simulation links were resolved from every HTML file. The link checker reported 0 broken links.
- 22 pilot PDFs are present in the class folders and in the built site.
- Each revision PDF is one page.

### Layout
Headless Chrome screenshots were taken at 1280 px desktop width and 390 px mobile width for the home page, a pilot chapter, a class list, coming-soon pages and the simulations.

Observations:
- Desktop navigation, class cards and chapter tabs render.
- Mobile layout stacks cards and shows a Menu button.
- Chapter tabs scroll horizontally on a narrow screen.
- The ray bench, Snell demo and square/cube lab draw and show live calculated values.

### Simulations
- Ray bench uses the NCERT sign convention and the Class 10 mirror/lens formulae. Default concave-mirror case: f = −12 cm, u = −30 cm, v = −20 cm, m = −0.67.
- Snell demo: n1 = 1.00, n2 = 1.50, i = 30° gives r = 19.47° and n1 sin i = n2 sin r = 0.5000.
- Square/cube lab: 1764 = 2² × 3² × 7², √1764 = 42, not a cube.

## Fixes made during QA
- Study PDFs were flattening superscripts, so `7²` appeared as `72`. The PDF builder now keeps square and cube superscripts.
- Class 8 and 9 list cards repeated “Part I” because the book title already includes the part. The extra label is now omitted when the book title already names the part.
- A Class 8 worksheet application item used a litre conversion that did not give an integer cube edge. It was replaced with a 1331 cm³ cube, whose edge is 11 cm.

## Remaining limits
- 56 chapters are listed and reachable, but their full lessons are not produced in this pilot.
- Full-syllabus mock papers are not in this batch. Each pilot chapter has a chapter test instead.
- The ray bench uses the thin-mirror and thin-lens ray model from the chapter. It does not model aberrations.
- Canonical ncert.nic.in links were not re-opened in this run; chapter identity follows the verified research files.

## Commands
```bash
python3 scripts/fill_questions.py
python3 scripts/generate_pdfs.py
python3 scripts/qa_verify.py --skip-links
python3 scripts/build_site.py
python3 scripts/qa_verify.py --links-only --site _site
```
