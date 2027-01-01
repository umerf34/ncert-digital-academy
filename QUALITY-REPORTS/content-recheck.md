# Content re-check

Date: 1 January 2027  
Chapters: C10-PHY-CH09, C8-MATH-P1-CH01, C10-PHY-CH10, C10-PHY-CH11, C10-PHY-CH12.

## Fixes
1. Converted every formula list entry to LaTeX source in `latex`, and exported lesson prose to `content/<ID>/learn.md`.
2. Replaced plain display equations on the website with KaTeX delimiters. KaTeX is self-hosted in `WEBSITE/vendor/katex`.
3. Typeset PDF formulae with matplotlib mathtext so fractions, superscripts, subscripts and Greek letters are no longer ASCII such as `1/v + 1/u = 1/f`.
4. PDF equation images were first stretched to a fixed height and became unreadable. Image height now follows the rendered equation.
5. Text-only relations such as “every prime exponent is even” were being run through mathtext, which dropped the spaces. Those lines now stay as ordinary PDF text.
6. Study PDFs printed raw LaTeX such as `\[I = \frac{Q}{t}\]`. Display equations are now rendered as typeset images. Inline LaTeX in PDF prose is cleaned to readable fractions.
7. ReportLab Times fonts dropped symbols such as ∠ and minus signs. PDFs now use DejaVu Sans.
8. A first inline-LaTeX pass also rewrote equations already inside display blocks, which doubled the delimiters. Display blocks are now left unchanged, and the stored lessons were repaired.
9. Class 10 chapter pages said “Pilot chapter” for every ready chapter. The label is now “Ready chapter”.
10. Magnetic-field example: current from east to west produces a field towards the south at a point directly below the wire. The earlier draft said north; the answer and working were corrected.
11. CBSE 2026-27 notes were kept: sunrise/sunset Sun colour is not a scattering exam point; motor, induction and generator are formative only.
12. Revision PDFs were checked after typesetting and remain one page each.

## PDF page inspection
Sample pages were rendered with `pdftoppm` and inspected:
- Electricity formula sheet: fractions for I = Q/t, V = W/Q, R = ρl/A, series and parallel.
- Light formula sheet: ∠i = ∠r, mirror formula and magnification.
- Electricity study page: display equations typeset; tables and headings fit the page.
- Light revision: one page, symbols visible, formulae typeset.

## Still limited
- Inline formulae in PDF prose are cleaned to readable text, while display equations and formula sheets are fully typeset.
- Solved-example steps in PDFs remain numbered prose with the verified numerical results.
- The visual redesign has not started. Content stays in chapter JSON and Markdown, separate from CSS layout.
- 53 curriculum chapters are still coming soon.
