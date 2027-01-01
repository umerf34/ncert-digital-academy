#!/usr/bin/env python3
"""Generate pilot-chapter PDFs from content JSON using ReportLab."""
from __future__ import annotations

import json
import math
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm, mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Image,
    ListFlowable,
    ListItem,
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parents[1]
PAGE_W, PAGE_H = A4
pdfmetrics.registerFont(TTFont("DejaVu", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DejaVuBold", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))

import sys
sys.path.insert(0, str(ROOT / "scripts"))
from published import PUBLISHED

CHAPTERS = [
    {
        "id": cid,
        "json": meta["json"],
        "class_dir": ROOT / meta["class_dir"],
        "slug": meta["slug"],
    }
    for cid, meta in PUBLISHED.items()
]


def styles():
    ss = getSampleStyleSheet()
    ss.add(ParagraphStyle(name="CoverTitle", fontName="DejaVuBold", fontSize=20, leading=24, alignment=TA_CENTER, spaceAfter=12))
    ss.add(ParagraphStyle(name="H1", fontName="DejaVuBold", fontSize=15, leading=19, spaceBefore=12, spaceAfter=8, textColor=colors.HexColor("#0f4c5c")))
    ss.add(ParagraphStyle(name="H2", fontName="DejaVuBold", fontSize=12, leading=16, spaceBefore=10, spaceAfter=6, textColor=colors.HexColor("#1c2430")))
    ss.add(ParagraphStyle(name="Body", fontName="DejaVu", fontSize=10, leading=14, alignment=TA_JUSTIFY, spaceAfter=6))
    ss.add(ParagraphStyle(name="Small", fontName="DejaVu", fontSize=8.5, leading=11, textColor=colors.HexColor("#333333")))
    ss.add(ParagraphStyle(name="Center", fontName="DejaVu", fontSize=10, leading=14, alignment=TA_CENTER))
    ss.add(ParagraphStyle(name="Formula", fontName="DejaVuBold", fontSize=11, leading=14, alignment=TA_CENTER, spaceBefore=4, spaceAfter=8, textColor=colors.HexColor("#0f4c5c")))
    ss.add(ParagraphStyle(name="Footer", fontName="DejaVu", fontSize=8, alignment=TA_CENTER))
    ss.add(ParagraphStyle(name="Q", fontName="DejaVu", fontSize=10, leading=14, spaceBefore=4, spaceAfter=2))
    return ss


S = styles()


def header_footer(canvas, doc, title):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#0f4c5c"))
    canvas.setLineWidth(1)
    canvas.line(18 * mm, PAGE_H - 14 * mm, PAGE_W - 18 * mm, PAGE_H - 14 * mm)
    canvas.setFont("DejaVu", 8)
    canvas.setFillColor(colors.HexColor("#0f4c5c"))
    canvas.drawString(18 * mm, PAGE_H - 12 * mm, "NCERT Digital Academy  ·  2026-27")
    canvas.drawRightString(PAGE_W - 18 * mm, PAGE_H - 12 * mm, title[:60])
    canvas.line(18 * mm, 14 * mm, PAGE_W - 18 * mm, 14 * mm)
    canvas.drawCentredString(PAGE_W / 2, 9 * mm, f"Page {doc.page}")
    canvas.restoreState()


def make_doc(path: Path, title: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    return SimpleDocTemplate(
        str(path),
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=20 * mm,
        bottomMargin=18 * mm,
        title=title,
        author="NCERT Digital Academy",
    )


def P(text, style="Body"):
    return Paragraph(str(text).replace("\n", "<br/>"), S[style])


def bullets(items):
    return ListFlowable([ListItem(P(i), leftIndent=12) for i in items], bulletType="bullet", start="•")


def numbered(items):
    return ListFlowable([ListItem(P(i), leftIndent=12) for i in items], bulletType="1")


def table(rows, col_widths=None):
    data = [[P(c, "Small") for c in row] for row in rows]
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0f4c5c")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9aa7b2")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 4),
                ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                ("TOPPADDING", (0, 0), (-1, -1), 3),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
                ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#f7f4ee")),
            ]
        )
    )
    # header paragraphs should be white-ish; keep small style readable on dark header
    return t


def save_fig(fig, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=140, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def diagram_light(tmpdir: Path):
    paths = {}
    fig, ax = plt.subplots(figsize=(6.2, 2.6))
    ax.set_xlim(-6, 2)
    ax.set_ylim(-2.2, 2.2)
    ax.axis("off")
    ax.plot([0, 0], [-1.6, 1.6], color="#0f4c5c", lw=3)
    ax.annotate("", xy=(-0.1, 0), xytext=(-4.5, 1.2), arrowprops=dict(arrowstyle="->", color="#c45c26"))
    ax.annotate("", xy=(-4.5, -1.2), xytext=(-0.1, 0), arrowprops=dict(arrowstyle="->", color="#1f7a4d"))
    ax.plot([-5.2, 1.2], [0, 0], ls="--", color="#888")
    ax.plot([-0.1, -0.1], [0, 1.5], color="#333")
    ax.text(-4.7, 1.35, "Incident ray")
    ax.text(-4.7, -1.5, "Reflected ray")
    ax.text(0.1, 1.7, "Mirror")
    ax.set_title("Laws of reflection: angle i = angle r")
    paths["reflection"] = save_fig(fig, tmpdir / "reflection.png")

    fig, ax = plt.subplots(figsize=(6.2, 2.8))
    ax.set_xlim(-7, 2)
    ax.set_ylim(-2.4, 2.4)
    ax.axis("off")
    theta = [math.radians(a) for a in range(-50, 51)]
    xs = [-(1 - math.cos(t)) * 1.2 for t in theta]
    ys = [math.sin(t) * 1.8 for t in theta]
    ax.plot(xs, ys, color="#0f4c5c", lw=3)
    ax.plot([-6, 1], [0, 0], ls="--", color="#888")
    for y in (-1.0, 0, 1.0):
        ax.annotate("", xy=(-0.15, y), xytext=(-5.5, y), arrowprops=dict(arrowstyle="->", color="#c45c26"))
        ax.annotate("", xy=(-2.4, 0), xytext=(-0.15, y), arrowprops=dict(arrowstyle="->", color="#1f7a4d"))
    ax.plot([-2.4], [0], "o", color="#c45c26")
    ax.text(-2.5, -0.35, "F")
    ax.text(-0.2, 1.9, "Concave mirror")
    ax.set_title("Parallel rays meet at the principal focus")
    paths["concave"] = save_fig(fig, tmpdir / "concave.png")

    fig, ax = plt.subplots(figsize=(6.4, 2.8))
    ax.set_xlim(-1, 8)
    ax.set_ylim(-2.2, 2.2)
    ax.axis("off")
    ax.plot([3.2, 3.2], [-1.8, 1.8], color="#0f4c5c", lw=2)
    ax.annotate("", xy=(3.2, 1.2), xytext=(0.6, 1.2), arrowprops=dict(arrowstyle="->", color="#c45c26"))
    ax.annotate("", xy=(6.4, 0), xytext=(3.2, 1.2), arrowprops=dict(arrowstyle="->", color="#1f7a4d"))
    ax.annotate("", xy=(6.4, 0), xytext=(0.6, 1.2), arrowprops=dict(arrowstyle="->", color="#1f7a4d"))
    ax.plot([0.6, 0.6], [0, 1.2], color="#333", lw=2)
    ax.plot([6.4, 6.4], [0, -1.2], color="#b42318", lw=2)
    ax.plot([6], [0], "o")
    ax.text(4.7, 0.15, "F")
    ax.text(0.3, 1.4, "Object")
    ax.text(6.1, -1.5, "Image")
    ax.set_title("Convex lens: object beyond 2F, real inverted image")
    paths["lens"] = save_fig(fig, tmpdir / "lens.png")

    fig, ax = plt.subplots(figsize=(6.2, 2.8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis("off")
    ax.axhspan(0, 3, color="#d7eef5")
    ax.axhspan(3, 6, color="#f7f4ee")
    ax.plot([0, 10], [3, 3], color="#0f4c5c", lw=2)
    ax.plot([5, 5], [0.4, 5.6], ls="--", color="#666")
    ax.annotate("", xy=(5, 3), xytext=(2.2, 5.4), arrowprops=dict(arrowstyle="->", color="#c45c26"))
    ax.annotate("", xy=(6.6, 0.6), xytext=(5, 3), arrowprops=dict(arrowstyle="->", color="#1f7a4d"))
    ax.text(0.3, 5.4, "Air")
    ax.text(0.3, 0.4, "Glass")
    ax.text(5.15, 5.3, "Normal")
    ax.set_title("Refraction: ray bends towards the normal in glass")
    paths["refraction"] = save_fig(fig, tmpdir / "refraction.png")
    return paths


def diagram_square(tmpdir: Path):
    paths = {}
    fig, ax = plt.subplots(figsize=(4.2, 4.2))
    n = 5
    for i in range(n):
        for j in range(n):
            ax.add_patch(plt.Circle((j, n - 1 - i), 0.32, color="#0f4c5c"))
    ax.set_xlim(-0.7, n - 0.3)
    ax.set_ylim(-0.7, n - 0.3)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("5 × 5 = 25, a square number")
    paths["square"] = save_fig(fig, tmpdir / "square.png")

    fig, ax = plt.subplots(figsize=(5.4, 3.2))
    odds = [1, 3, 5, 7, 9]
    total = 0
    xs, ys = [], []
    for i, o in enumerate(odds, start=1):
        total += o
        xs.append(i)
        ys.append(total)
    ax.plot(xs, ys, "o-", color="#c45c26")
    ax.set_xlabel("How many odd numbers added")
    ax.set_ylabel("Sum")
    ax.set_title("1 + 3 + 5 + … + (2n − 1) = n²")
    ax.grid(True, alpha=0.3)
    paths["odds"] = save_fig(fig, tmpdir / "odds.png")

    fig = plt.figure(figsize=(4.4, 4.0))
    ax = fig.add_subplot(111, projection="3d")
    n = 3
    for x in range(n):
        for y in range(n):
            for z in range(n):
                ax.bar3d(x, y, z, 0.85, 0.85, 0.85, color="#7ec8d4", edgecolor="#0f4c5c", shade=True)
    ax.set_title("3 × 3 × 3 = 27 unit cubes")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_zticks([])
    paths["cube"] = save_fig(fig, tmpdir / "cube.png")
    return paths


def pdf_clean(text: str) -> str:
    text = text.replace("\\(", "").replace("\\)", "").replace("\\[", "").replace("\\]", "")
    text = re.sub(r"\\frac\{([^{}]+)\}\{([^{}]+)\}", r"(\1)/(\2)", text)
    text = text.replace("\\rho", "ρ").replace("\\,", " ").replace("\\quad", " ")
    text = text.replace("^{2}", "²").replace("^{3}", "³").replace("^{6}", "⁶")
    text = text.replace("\\times", "×").replace("\\cdots", "…")
    text = text.replace("\\leq", "≤").replace("\\geq", "≥").replace("\\ne", "≠")
    text = text.replace("\\alpha", "α").replace("\\beta", "β").replace("\\gamma", "γ")
    text = text.replace("\\sqrt{2}", "√2").replace("\\sqrt{3}", "√3").replace("\\sqrt{5}", "√5")
    text = text.replace("a_n", "aₙ").replace("S_n", "Sₙ").replace("S_{n-1}", "Sₙ₋₁")
    text = text.replace("_1", "₁").replace("_2", "₂")
    text = text.replace("\\theta", "θ").replace("^{\\circ}", "°").replace("\\circ", "°")
    text = text.replace("\\sin", "sin").replace("\\cos", "cos").replace("\\tan", "tan")
    text = text.replace("\\pi", "π").replace("\\approx", "≈")
    return text


def mathtext_safe(latex: str) -> str:
    text = latex
    text = text.replace(r"\text{", r"\mathrm{")
    text = text.replace(r"\quad", r"\ ")
    text = text.replace(r"\,", r"\ ")
    text = text.replace(r"\cdots", r"\ldots")
    text = text.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
    for token in (r"\bigl", r"\bigr", r"\left", r"\right", r"\Bigl", r"\Bigr"):
        text = text.replace(token, "")
    # Replace \le only when it is not the start of \left or \leq.
    text = text.replace(r"\leq", "\u0001").replace(r"\le", r"\leq").replace("\u0001", r"\leq")
    text = text.replace(r"\geq", "\u0002").replace(r"\ge", r"\geq").replace("\u0002", r"\geq")
    return text


def render_latex(latex: str, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    fig = plt.figure(figsize=(6.8, 0.62))
    fig.patch.set_facecolor("white")
    fig.text(0.02, 0.45, f"${mathtext_safe(latex)}$", fontsize=15, color="#0f4c5c")
    try:
        fig.savefig(path, dpi=160, bbox_inches="tight", facecolor="white")
    except Exception:
        plt.close(fig)
        fig = plt.figure(figsize=(6.8, 0.62))
        fig.text(0.02, 0.45, latex, fontsize=12, color="#0f4c5c")
        fig.savefig(path, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def math_flowable(latex: str, folder: Path, name: str):
    if latex.strip().startswith(r"\text{"):
        plain = latex.replace(r"\text{", "").replace(r"\mathrm{", "").rstrip("}").replace(r"\ ", " ")
        return P(plain, "Formula")
    img_path = render_latex(latex, folder / f"{name}.png")
    from PIL import Image as PILImage
    with PILImage.open(img_path) as im:
        w, h = im.size
    natural_w = w * 72 / 160
    draw_w = min(11 * cm, max(3.2 * cm, natural_w))
    draw_h = draw_w * h / w
    flow = Image(str(img_path), width=draw_w, height=draw_h)
    flow.hAlign = "CENTER"
    return flow


def img(path: Path, width=15 * cm):
    im = Image(str(path), width=width, height=width * 0.48)
    im.hAlign = "CENTER"
    return im


def cover(story, data, kind):
    story += [
        Spacer(1, 3 * cm),
        P("NCERT Digital Academy", "Center"),
        P(kind, "CoverTitle"),
        P(data["title"], "CoverTitle"),
        Spacer(1, 0.4 * cm),
        P(f"Class {data['class']}  ·  {data['subject']}", "Center"),
        P(data["ncert_book"], "Center"),
        P(f"NCERT Chapter {data['ncert_chapter_no']}" + (f", Part {data['part']}" if data.get("part") else ""), "Center"),
        Spacer(1, 0.6 * cm),
        P("Original study material aligned with the 2026-27 textbook. This is not a copy of the NCERT chapter.", "Center"),
        P("Academic session 2026-27", "Center"),
        PageBreak(),
    ]


def toc(story, entries):
    story.append(P("Contents", "H1"))
    for i, name in enumerate(entries, start=1):
        story.append(P(f"{i}. {name}", "Body"))
    story.append(PageBreak())


def build_study(data, out: Path, diagrams):
    doc = make_doc(out, f"Study notes: {data['title']}")
    story = []
    cover(story, data, "Study Material")
    toc(story, ["Introduction", "Learning objectives", "Detailed explanation", "Definitions", "Formulae", "Solved examples", "Real-world applications", "Summary", "Exam points"])
    story += [P("1. Introduction", "H1"), P(
        f"This booklet teaches Class {data['class']} {data['subject']} chapter “{data['title']}” "
        f"from {data['ncert_book']}. The explanations, examples and questions are original. "
        "Use your NCERT textbook for the official activities and exercises, and use these notes to understand the ideas."
    )]
    story += [P("2. Learning objectives", "H1"), bullets(data["objectives"])]
    story += [P("3. Detailed explanation", "H1")]
    # Strip tags lightly for PDF
    text = data["learn_html"]
    text = (text.replace("<sup>2</sup>", "²").replace("<sup>3</sup>", "³")
            .replace("<sub>1</sub>", "₁").replace("<sub>2</sub>", "₂"))
    for tag in ["<p>", "</p>", "<h3>", "</h3>", "<ul>", "</ul>", "<ol>", "</ol>", "<li>", "</li>", "<strong>", "</strong>", "<em>", "</em>", "<table>", "</table>", "<thead>", "</thead>", "<tbody>", "</tbody>", "<tr>", "</tr>", "<th>", "</th>", "<td>", "</td>", "<div class='formula'>", "</div>", "<sup>", "</sup>", "<sub>", "</sub>"]:
        repl = "\n" if tag.startswith("</") or tag in ("<h3>", "<li>", "<tr>") else ""
        if tag == "<h3>":
            repl = "\n\n"
        text = text.replace(tag, repl)
    text = text.replace("&nbsp;", " ")
    math_dir = ROOT / "content" / data["id"] / "math"
    eq_i = 0
    for para in [p.strip() for p in text.split("\n") if p.strip()]:
        if para in data.get("exam_points", []):
            continue
        stripped = para.strip().replace("&lt;", "<").replace("&gt;", ">")
        if stripped.startswith("\\[") and stripped.endswith("\\]"):
            eq_i += 1
            story.append(math_flowable(stripped[2:-2], math_dir, f"study-eq-{eq_i}"))
        else:
            story.append(P(pdf_clean(para)))
    for key, width in diagrams.get("_order", []):
        story.append(img(diagrams[key], width))
    story += [P("4. Definitions", "H1")]
    story.append(table([["Term", "Meaning"]] + [[d["term"], d["meaning"]] for d in data["definitions"]], [5 * cm, 11 * cm]))
    story += [P("5. Formulae", "H1")]
    math_dir = ROOT / "content" / data["id"] / "math"
    for i, f in enumerate(data["formulas"], start=1):
        story.append(P(f"{i}. {f['name']}", "Body"))
        if f.get("latex"):
            story.append(math_flowable(f["latex"], math_dir, f"formula-{i}"))
        else:
            story.append(P(f["expr"], "Formula"))
    story += [P("6. Solved examples", "H1")]
    for ex in data["solved_examples"]:
        story.append(P(ex["q"], "H2"))
        story.append(numbered(ex["steps"]))
        story.append(P(f"<b>Answer:</b> {ex['answer']}"))
    story += [P("7. Real-world applications", "H1")]
    story.append(bullets(data.get("applications") or [
        "Use the ideas of this chapter in everyday observations and in the NCERT activities.",
    ]))
    story += [P("8. Summary", "H1"), bullets(data["summary"])]
    story += [P("9. Exam points", "H1"), bullets(data["exam_points"])]
    doc.build(story, onFirstPage=lambda c, d: header_footer(c, d, data["title"]), onLaterPages=lambda c, d: header_footer(c, d, data["title"]))


def build_lecture(data, out: Path):
    doc = make_doc(out, f"Lecture notes: {data['title']}")
    story = []
    cover(story, data, "Lecture Notes")
    story += [P("How to use these notes", "H1"), P("These notes follow a classroom sequence. Pause at each checkpoint and try the question before reading on.")]
    story += [P("Prerequisites", "H1"), bullets(data["prerequisites"])]
    for i, step in enumerate(data["lesson_steps"], start=1):
        story += [P(f"Lesson beat {i}: {step['title']}", "H1"), P(step["body"])]
    story += [P("Board formulae", "H1")]
    math_dir = ROOT / "content" / data["id"] / "math"
    for i, f in enumerate(data["formulas"], start=1):
        story.append(P(f["name"], "Body"))
        if f.get("latex"):
            story.append(math_flowable(f["latex"], math_dir, f"lec-{i}"))
        else:
            story.append(P(f["expr"], "Formula"))
    story += [P("Worked classroom examples", "H1")]
    for ex in data["solved_examples"][:4]:
        story.append(P(ex["q"], "H2"))
        story.append(numbered(ex["steps"]))
        story.append(P(f"<b>Answer:</b> {ex['answer']}"))
    story += [P("Exit ticket", "H1")]
    for kc in data["knowledge_check"]:
        story.append(P(f"Q. {kc['q']}"))
        story.append(P(f"A. {kc['a']}"))
    doc.build(story, onFirstPage=lambda c, d: header_footer(c, d, data["title"]), onLaterPages=lambda c, d: header_footer(c, d, data["title"]))


def build_revision(data, out: Path):
    doc = make_doc(out, f"Revision: {data['title']}")
    story = [P(f"One-page revision: {data['title']}", "H1"), P(f"Class {data['class']} · {data['subject']} · NCERT Ch {data['ncert_chapter_no']}", "Center")]
    story.append(bullets(data["revision_points"]))
    story.append(P("Must-know formulae", "H2"))
    math_dir = ROOT / "content" / data["id"] / "math"
    for i, f in enumerate(data["formulas"], start=1):
        if f.get("latex") and not f["latex"].strip().startswith(r"\text{"):
            story.append(math_flowable(f["latex"], math_dir, f"rev-{i}"))
        else:
            story.append(P(f"{f['name']}: {f['expr']}", "Formula"))
    story.append(P("Quick check", "H2"))
    for kc in data["knowledge_check"]:
        story.append(P(f"• {kc['q']}"))
    doc.build(story, onFirstPage=lambda c, d: header_footer(c, d, data["title"]), onLaterPages=lambda c, d: header_footer(c, d, data["title"]))


def build_formulas(data, out: Path):
    doc = make_doc(out, f"Formulae: {data['title']}")
    story = []
    cover(story, data, "Formulae and Definitions")
    story += [P("Definitions", "H1")]
    story.append(table([["Term", "Meaning"]] + [[d["term"], d["meaning"]] for d in data["definitions"]], [5 * cm, 11 * cm]))
    story += [Spacer(1, 0.4 * cm), P("Formulae and relations", "H1")]
    math_dir = ROOT / "content" / data["id"] / "math"
    for i, f in enumerate(data["formulas"], start=1):
        story.append(P(f["name"], "H2"))
        if f.get("latex"):
            story.append(math_flowable(f["latex"], math_dir, f"sheet-{i}"))
        else:
            story.append(P(f["expr"], "Formula"))
    if data["id"] == "C10-PHY-CH09":
        story += [P("Sign convention reminders", "H1"), bullets([
            "Object distance u is negative.",
            "Concave mirror and concave lens: f is negative.",
            "Convex mirror and convex lens: f is positive.",
            "Heights above the principal axis are positive.",
            "Convert centimetres to metres before using P = 1/f.",
        ])]
    doc.build(story, onFirstPage=lambda c, d: header_footer(c, d, data["title"]), onLaterPages=lambda c, d: header_footer(c, d, data["title"]))


def build_solved(data, out: Path):
    doc = make_doc(out, f"Solved examples: {data['title']}")
    story = []
    cover(story, data, "Solved NCERT-style Examples")
    story.append(P("These examples follow the style of textbook numericals. The numbers and wording are original.", "Body"))
    for i, ex in enumerate(data["solved_examples"], start=1):
        story.append(P(f"Example {i}", "H1"))
        story.append(P(ex["q"]))
        story.append(P("Solution", "H2"))
        story.append(numbered(ex["steps"]))
        if ex.get("aligned"):
            story.append(P("Aligned steps", "H2"))
            math_dir = ROOT / "content" / data["id"] / "math"
            for j, line in enumerate(ex["aligned"], start=1):
                story.append(math_flowable(line, math_dir, f"sol-{i}-{j}"))
        story.append(P(f"<b>Answer:</b> {ex['answer']}"))
    doc.build(story, onFirstPage=lambda c, d: header_footer(c, d, data["title"]), onLaterPages=lambda c, d: header_footer(c, d, data["title"]))


def add_section_questions(story, title, block):
    story.append(P(title, "H1"))
    story.append(P("Multiple choice", "H2"))
    for i, item in enumerate(block["mcq"], start=1):
        story.append(P(f"{i}. {item['q']}", "Q"))
        for j, opt in enumerate(item["options"]):
            story.append(P(f"&nbsp;&nbsp;&nbsp;({chr(97+j)}) {opt}", "Small"))
    story.append(P("Fill in the blanks", "H2"))
    story.append(numbered(block["fill"]))
    story.append(P("True or false", "H2"))
    story.append(numbered(block["tf"]))
    story.append(P("Match the following", "H2"))
    story.append(table([["Column A", "Column B"]] + block["match"], [8 * cm, 8 * cm]))
    story.append(P("Very short answers", "H2"))
    story.append(numbered(block["vsa"]))
    story.append(P("Short answers", "H2"))
    story.append(numbered(block["short"]))
    story.append(P("Long answers", "H2"))
    story.append(numbered(block["long"]))
    story.append(P("Numericals", "H2"))
    story.append(numbered(block["numerical"]))
    story.append(P("Application questions", "H2"))
    story.append(numbered(block["application"]))
    story.append(P("HOTS", "H2"))
    story.append(numbered(block["hots"]))
    story.append(P("Case-based questions", "H2"))
    story.append(numbered(block["case"]))


def build_worksheet(data, out: Path):
    doc = make_doc(out, f"Worksheet: {data['title']}")
    story = []
    cover(story, data, "Practice Worksheet")
    story.append(P("Try Basic first, then Intermediate, then Advanced. Write units in every numerical answer.", "Body"))
    add_section_questions(story, "Level 1 — Basic", data["worksheet"]["basic"])
    story.append(PageBreak())
    add_section_questions(story, "Level 2 — Intermediate", data["worksheet"]["intermediate"])
    story.append(PageBreak())
    add_section_questions(story, "Level 3 — Advanced", data["worksheet"]["advanced"])
    doc.build(story, onFirstPage=lambda c, d: header_footer(c, d, data["title"]), onLaterPages=lambda c, d: header_footer(c, d, data["title"]))


def build_mcq(data, out: Path):
    doc = make_doc(out, f"MCQ bank: {data['title']}")
    story = []
    cover(story, data, "MCQ Bank")
    story.append(P(f"This bank has {len(data['mcq'])} questions. Answers are in the separate answer key.", "Body"))
    for i, item in enumerate(data["mcq"], start=1):
        story.append(P(f"{i}. {item['q']}", "Q"))
        for j, opt in enumerate(item["options"]):
            story.append(P(f"&nbsp;&nbsp;&nbsp;({chr(97+j)}) {opt}", "Small"))
    doc.build(story, onFirstPage=lambda c, d: header_footer(c, d, data["title"]), onLaterPages=lambda c, d: header_footer(c, d, data["title"]))


def tf_answers(data):
    if data.get("tf_answers"):
        return data["tf_answers"]
    if data["id"] == "C10-PHY-CH09":
        return {
            "basic": ["False", "True", "False", "True", "False"],
            "intermediate": ["True", "False", "True"],
            "advanced": ["True", "False"],
        }
    return {
        "basic": ["False", "True", "True", "False", "True"],
        "intermediate": ["False", "True", "True"],
        "advanced": ["False", "False"],
    }


def fill_answers(data):
    if data.get("fill_answers"):
        return data["fill_answers"]
    if data["id"] == "C10-PHY-CH09":
        return {
            "basic": ["reflection", "pole", "2", "dioptre", "towards"],
            "intermediate": ["−v/u", "1/f", "c/v"],
            "advanced": ["2 × 10^8", "2"],
        }
    return {
        "basic": ["81", "125", "8", "8", "3"],
        "intermediate": ["2n − 1", "31", "10³"],
        "advanced": ["9 and 15", "13"],
    }


def build_answer_key(data, out: Path):
    doc = make_doc(out, f"Answer key: {data['title']}")
    story = []
    cover(story, data, "Answer Key with Explanations")
    story.append(P("MCQ bank", "H1"))
    for i, item in enumerate(data["mcq"], start=1):
        letter = chr(97 + item["answer"])
        story.append(P(f"{i}. ({letter}) {item['options'][item['answer']]}. {item['explanation']}"))
    story.append(P("Chapter test", "H1"))
    for i, item in enumerate(data["test"], start=1):
        letter = chr(97 + item["answer"])
        story.append(P(f"{i}. ({letter}) {item['options'][item['answer']]}. {item['explanation']}"))
    fills = fill_answers(data)
    tfs = tf_answers(data)
    for level in ("basic", "intermediate", "advanced"):
        block = data["worksheet"][level]
        story.append(P(f"Worksheet — {level}", "H1"))
        story.append(P("MCQ", "H2"))
        for i, item in enumerate(block["mcq"], start=1):
            letter = chr(97 + item["answer"])
            story.append(P(f"{i}. ({letter}) {item['explanation']}"))
        story.append(P("Fill in the blanks", "H2"))
        story.append(numbered(fills[level]))
        story.append(P("True or false", "H2"))
        story.append(numbered(tfs[level]))
        story.append(P("Match", "H2"))
        for a, b in block["match"]:
            story.append(P(f"{a} → {b}"))
        story.append(P("Very short / short / long / numerical / application / HOTS / case", "H2"))
        story.append(P("Mark these written answers with the study notes. Numericals that can be recomputed are listed below."))
        for n in data["numericals"]:
            story.append(P(f"{n['id']}: {json.dumps({k: v for k, v in n.items() if k != 'id'})}", "Small"))
        story.append(P("Solved examples in the study PDF give full working for the main numerical methods.", "Body"))
    story.append(P("Homework hints", "H1"))
    story.append(numbered(data["homework"]["homework"]))
    doc.build(story, onFirstPage=lambda c, d: header_footer(c, d, data["title"]), onLaterPages=lambda c, d: header_footer(c, d, data["title"]))


def build_test(data, out: Path):
    doc = make_doc(out, f"Chapter test: {data['title']}")
    story = []
    cover(story, data, "Chapter Test")
    story.append(P("Time: 30 minutes. Maximum marks: 20. Each question carries 2 marks. Choose the correct option.", "Body"))
    for i, item in enumerate(data["test"], start=1):
        story.append(P(f"{i}. {item['q']}", "Q"))
        for j, opt in enumerate(item["options"]):
            story.append(P(f"&nbsp;&nbsp;&nbsp;({chr(97+j)}) {opt}", "Small"))
    story.append(Spacer(1, 0.5 * cm))
    story.append(P("The same test is available online on the chapter page.", "Body"))
    doc.build(story, onFirstPage=lambda c, d: header_footer(c, d, data["title"]), onLaterPages=lambda c, d: header_footer(c, d, data["title"]))


def build_homework(data, out: Path):
    doc = make_doc(out, f"Homework: {data['title']}")
    story = []
    cover(story, data, "Homework and Extra Practice")
    story += [P("Homework", "H1"), numbered(data["homework"]["homework"])]
    story += [P("Extra practice", "H1"), numbered(data["homework"]["extra"])]
    doc.build(story, onFirstPage=lambda c, d: header_footer(c, d, data["title"]), onLaterPages=lambda c, d: header_footer(c, d, data["title"]))


def build_summary(data, out: Path):
    doc = make_doc(out, f"Summary: {data['title']}")
    story = []
    cover(story, data, "Summary and Concept Map")
    story += [P("Summary", "H1"), bullets(data["summary"])]
    story += [P("Concept map (text form)", "H1"), Preformatted(data["concept_map_mermaid"], S["Small"])]
    story.append(P("An interactive Mermaid map is on the chapter page under Revision.", "Body"))
    doc.build(story, onFirstPage=lambda c, d: header_footer(c, d, data["title"]), onLaterPages=lambda c, d: header_footer(c, d, data["title"]))


def diagram_eye(tmpdir: Path):
    paths = {}
    fig, ax = plt.subplots(figsize=(6.2, 2.8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis("off")
    eye = plt.Circle((7.2, 2.5), 1.6, fill=False, lw=2, color="#0f4c5c")
    ax.add_patch(eye)
    ax.plot([5.7, 5.7], [1.6, 3.4], color="#c45c26", lw=3)
    ax.annotate("", xy=(8.6, 2.5), xytext=(1.2, 3.4), arrowprops=dict(arrowstyle="->", color="#1f7a4d"))
    ax.annotate("", xy=(8.6, 2.5), xytext=(1.2, 1.6), arrowprops=dict(arrowstyle="->", color="#1f7a4d"))
    ax.text(0.4, 4.4, "Distant object")
    ax.text(5.3, 3.6, "Eye lens")
    ax.text(8.3, 1.0, "Retina")
    ax.set_title("Normal eye: image of a distant object on the retina")
    paths["eye"] = save_fig(fig, tmpdir / "eye.png")

    fig, ax = plt.subplots(figsize=(6.2, 2.6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4)
    ax.axis("off")
    ax.add_patch(plt.Polygon([[4.2, 0.6], [6.4, 2.0], [4.2, 3.4]], closed=True, fill=False, lw=2, color="#0f4c5c"))
    ax.annotate("", xy=(4.3, 2.0), xytext=(0.6, 2.0), arrowprops=dict(arrowstyle="->", color="#c45c26"))
    colours = ["#7b2cbf", "#3a0ca3", "#4361ee", "#2a9d8f", "#e9c46a", "#f4a261", "#e76f51"]
    for i, col in enumerate(colours):
        ax.annotate("", xy=(9.2, 0.6 + i * 0.4), xytext=(6.2, 2.0), arrowprops=dict(arrowstyle="->", color=col))
    ax.set_title("A prism disperses white light: violet bends most, red least")
    paths["prism"] = save_fig(fig, tmpdir / "prism.png")
    paths["_order"] = [("eye", 14 * cm), ("prism", 14 * cm)]
    return paths


def diagram_electricity(tmpdir: Path):
    paths = {}
    fig, ax = plt.subplots(figsize=(6.2, 2.6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4)
    ax.axis("off")
    ax.plot([1, 3, 3, 7, 7, 9, 9, 1, 1], [2, 2, 3.2, 3.2, 2, 2, 0.8, 0.8, 2], color="#0f4c5c", lw=2)
    ax.add_patch(plt.Rectangle((4.2, 2.9), 1.6, 0.6, fill=False, lw=2))
    ax.text(4.5, 3.05, "R")
    ax.text(0.4, 2.1, "+")
    ax.text(0.4, 0.6, "Battery")
    ax.set_title("A simple circuit: current, potential difference and resistance")
    paths["circuit"] = save_fig(fig, tmpdir / "circuit.png")

    fig, ax = plt.subplots(figsize=(6.2, 2.4))
    xs = [1, 2, 3, 4, 5]
    ys = [0.5, 1.0, 1.5, 2.0, 2.5]
    ax.plot(xs, ys, "o-", color="#c45c26")
    ax.set_xlabel("Current I (A)")
    ax.set_ylabel("V (V)")
    ax.set_title("Ohm's law: V proportional to I if R is constant")
    ax.grid(True, alpha=0.3)
    paths["ohm"] = save_fig(fig, tmpdir / "ohm.png")
    paths["_order"] = [("circuit", 14 * cm), ("ohm", 12 * cm)]
    return paths


def diagram_magnet(tmpdir: Path):
    paths = {}
    fig, ax = plt.subplots(figsize=(5.2, 3.4))
    ax.set_xlim(-3, 3)
    ax.set_ylim(-3, 3)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.plot([0], [0], "o", color="#c45c26", ms=10)
    for r in (0.8, 1.4, 2.0):
        circ = plt.Circle((0, 0), r, fill=False, color="#0f4c5c")
        ax.add_patch(circ)
    ax.set_title("Magnetic field lines around a straight wire are circles")
    paths["wire"] = save_fig(fig, tmpdir / "wire.png")

    fig, ax = plt.subplots(figsize=(6.0, 2.6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4)
    ax.axis("off")
    for x in (2.2, 3.2, 4.2, 5.2, 6.2, 7.2):
        ax.add_patch(plt.Circle((x, 2.0), 0.45, fill=False, lw=2, color="#0f4c5c"))
    ax.annotate("", xy=(9.0, 2.0), xytext=(1.0, 2.0), arrowprops=dict(arrowstyle="->", color="#c45c26"))
    ax.set_title("A solenoid: field inside is nearly uniform")
    paths["solenoid"] = save_fig(fig, tmpdir / "solenoid.png")
    paths["_order"] = [("wire", 10 * cm), ("solenoid", 14 * cm)]
    return paths


def diagram_batch3(cid: str, tmpdir: Path):
    paths = {}
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    if cid == "C10-MATH-CH01":
        ax.axis("off")
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 6)
        nodes = [(5, 5.4, "140"), (3.2, 3.8, "2"), (6.8, 3.8, "70"), (5.4, 2.2, "2"), (8.2, 2.2, "35"), (7.2, 0.6, "5"), (9.2, 0.6, "7")]
        for x, y, t in nodes:
            ax.text(x, y, t, ha="center", va="center", fontsize=12, color="#0f4c5c",
                    bbox=dict(boxstyle="round", fc="#e7f3f5", ec="#0f4c5c"))
        for a, b in [((5, 5.1), (3.2, 4.1)), ((5, 5.1), (6.8, 4.1)), ((6.8, 3.5), (5.4, 2.5)), ((6.8, 3.5), (8.2, 2.5)), ((8.2, 1.9), (7.2, 0.9)), ((8.2, 1.9), (9.2, 0.9))]:
            ax.plot([a[0], b[0]], [a[1], b[1]], color="#c45c26")
        ax.set_title("Prime factor tree: 140 = 2 × 2 × 5 × 7")
    elif cid in ("C10-MATH-CH02", "C10-MATH-CH04"):
        xs = [i / 20 for i in range(-10, 141)]
        ys = [(x - 2) * (x - 3) for x in xs]
        ax.axhline(0, color="#99a")
        ax.axvline(0, color="#99a")
        ax.plot(xs, ys, color="#0f4c5c")
        ax.scatter([2, 3], [0, 0], color="#c45c26", zorder=3)
        ax.set_title("y = x² − 5x + 6, zeroes at 2 and 3")
        ax.set_xlim(-0.5, 6)
        ax.grid(True, alpha=0.3)
    elif cid == "C10-MATH-CH03":
        xs = [i / 10 for i in range(-20, 81)]
        ax.plot(xs, [5 - x for x in xs], label="x + y = 5", color="#0f4c5c")
        ax.plot(xs, [x - 1 for x in xs], label="x − y = 1", color="#c45c26")
        ax.scatter([3], [2], color="#1f7a4d", zorder=3)
        ax.legend()
        ax.set_title("Unique solution (3, 2)")
        ax.grid(True, alpha=0.3)
        ax.set_xlim(-1, 7)
        ax.set_ylim(-2, 6)
    elif cid == "C10-MATH-CH05":
        terms = [3 + 4 * i for i in range(6)]
        ax.bar(range(1, 7), terms, color="#7ec8d4", edgecolor="#0f4c5c")
        ax.set_title("AP 3, 7, 11, 15, 19, 23")
        ax.set_xlabel("Term number")
        ax.set_ylabel("Term")
    elif cid == "C10-MATH-CH06":
        ax.axis("off")
        ax.plot([1, 5, 9, 1], [1, 5, 1, 1], color="#0f4c5c", lw=2)
        ax.plot([2.6, 7.4], [2.6, 2.6], color="#c45c26", lw=2)
        ax.text(4.8, 5.15, "A")
        ax.text(0.7, 0.7, "B")
        ax.text(9.1, 0.7, "C")
        ax.text(2.2, 2.7, "D")
        ax.text(7.5, 2.7, "E")
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 6)
        ax.set_title("DE parallel to BC")
    else:
        ax.axhline(0, color="#99a")
        ax.axvline(0, color="#99a")
        ax.plot([0, 3], [0, 4], color="#0f4c5c")
        ax.scatter([0, 3], [0, 4], color="#c45c26")
        ax.text(0.1, 0.2, "(0, 0)")
        ax.text(3.1, 4.1, "(3, 4)")
        ax.set_title("Distance from (0, 0) to (3, 4) is 5")
        ax.set_xlim(-1, 5)
        ax.set_ylim(-1, 5)
        ax.set_aspect("equal")
        ax.grid(True, alpha=0.3)
    paths["diag"] = save_fig(fig, tmpdir / "diag.png")
    paths["_order"] = [("diag", 13 * cm)]
    return paths


def diagram_batch4(cid: str, tmpdir: Path):
    paths = {}
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    if cid == "C10-MATH-CH08":
        ax.plot([0, 4, 4, 0], [0, 0, 3, 0], color="#0f4c5c", lw=2)
        ax.text(0.3, 0.2, "θ")
        ax.text(1.6, -0.35, "adjacent 4")
        ax.text(4.1, 1.4, "opposite 3")
        ax.text(1.5, 1.7, "hypotenuse 5")
        ax.set_xlim(-0.5, 5.5)
        ax.set_ylim(-0.8, 3.6)
        ax.axis("off")
        ax.set_title("Right triangle for the trigonometric ratios")
    elif cid == "C10-MATH-CH09":
        ax.plot([0, 6], [0, 0], color="#99a")
        ax.plot([6, 6], [0, 3.5], color="#0f4c5c", lw=4)
        ax.plot([0.4, 6], [0.2, 3.5], color="#c45c26")
        ax.text(0.5, 0.35, "45°")
        ax.text(2.6, -0.4, "20 m")
        ax.text(6.1, 1.6, "20 m")
        ax.set_xlim(-0.4, 7.2)
        ax.set_ylim(-0.8, 4.2)
        ax.axis("off")
        ax.set_title("Angle of elevation 45°, height equals distance")
    elif cid == "C10-MATH-CH10":
        circ = plt.Circle((0, 0), 1.5, fill=False, color="#0f4c5c", lw=2)
        ax.add_patch(circ)
        ax.plot([0, 1.2], [0, 0.9], color="#1d6fd8")
        ax.plot([3.2, 1.2], [0, 0.9], color="#c45c26")
        ax.plot([3.2, 1.2], [0, -0.9], color="#c45c26")
        ax.plot([0, 1.2], [0, -0.9], color="#1d6fd8")
        ax.text(-0.2, -0.2, "O")
        ax.text(3.3, 0, "P")
        ax.set_xlim(-2.2, 4.2)
        ax.set_ylim(-2.2, 2.2)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title("Tangents from an external point")
    elif cid == "C10-MATH-CH11":
        wedge = plt.matplotlib.patches.Wedge((0, 0), 2, 0, 90, facecolor="#f4d7c8", edgecolor="#0f4c5c")
        ax.add_patch(wedge)
        ax.plot([0, 2], [0, 0], color="#0f4c5c")
        ax.plot([0, 0], [0, 2], color="#0f4c5c")
        ax.set_xlim(-0.4, 2.6)
        ax.set_ylim(-0.4, 2.6)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title("Sector of 90°")
    elif cid == "C10-MATH-CH12":
        ax.add_patch(plt.Rectangle((2, 0.4), 2.2, 2.2, fill=False, lw=2, color="#0f4c5c"))
        ax.add_patch(plt.matplotlib.patches.Arc((3.1, 2.6), 2.2, 2.2, theta1=0, theta2=180, lw=2, color="#c45c26"))
        ax.set_xlim(0, 6)
        ax.set_ylim(0, 4.2)
        ax.axis("off")
        ax.set_title("Cylinder with a hemisphere")
    elif cid == "C10-MATH-CH13":
        ax.bar(["0-10", "10-20", "20-30", "30-40", "40-50"], [5, 8, 15, 16, 6], color="#7ec8d4", edgecolor="#0f4c5c")
        ax.set_title("Grouped-data histogram")
        ax.set_ylabel("Frequency")
    else:
        ax.bar(["Heads", "Tails"], [0.5, 0.5], color="#7ec8d4", edgecolor="#0f4c5c")
        ax.set_ylim(0, 1)
        ax.set_title("Fair coin: theoretical probability 1/2")
    paths["diag"] = save_fig(fig, tmpdir / "diag.png")
    paths["_order"] = [("diag", 13 * cm)]
    return paths


def diagram_math(tmpdir: Path):
    paths = {}
    fig, ax = plt.subplots(figsize=(6.2, 2.6))
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4)
    ax.plot([1, 5, 9], [1, 3.2, 1], color="#0f4c5c", lw=2)
    ax.plot([2.6, 7.4], [2.1, 2.1], color="#c45c26", lw=2)
    ax.text(4.7, 3.4, "A")
    ax.text(0.6, 0.7, "B")
    ax.text(9.1, 0.7, "C")
    ax.set_title("A chapter diagram for the study notes")
    paths["diag"] = save_fig(fig, tmpdir / "diag.png")
    paths["_order"] = [("diag", 12 * cm)]
    return paths


def generate_one(meta):
    data = json.loads(meta["json"].read_text())
    tmp = ROOT / "content" / meta["id"] / "diagrams"
    makers = {
        "C10-PHY-CH09": (diagram_light, [("reflection", 15 * cm), ("concave", 15 * cm), ("refraction", 15 * cm), ("lens", 15 * cm)]),
        "C8-MATH-P1-CH01": (diagram_square, [("square", 9 * cm), ("odds", 12 * cm), ("cube", 9 * cm)]),
        "C10-PHY-CH10": (diagram_eye, None),
        "C10-PHY-CH11": (diagram_electricity, None),
        "C10-PHY-CH12": (diagram_magnet, None),
    }
    if meta["id"].startswith("C10-MATH-CH") and int(meta["id"][-2:]) >= 8:
        maker, order = (lambda tmp, cid=meta["id"]: diagram_batch4(cid, tmp)), None
    elif meta["id"].startswith("C10-MATH-"):
        maker, order = (lambda tmp, cid=meta["id"]: diagram_batch3(cid, tmp)), None
    else:
        maker, order = makers.get(meta["id"], (diagram_math, None))
    diagrams = maker(tmp)
    if order:
        diagrams["_order"] = order
    d = meta["class_dir"]
    slug = meta["slug"]
    mapping = {
        d / "STUDY-PDF" / f"{slug}-study.pdf": lambda p: build_study(data, p, diagrams),
        d / "LECTURE-NOTES" / f"{slug}-lecture-notes.pdf": lambda p: build_lecture(data, p),
        d / "REVISION" / f"{slug}-revision.pdf": lambda p: build_revision(data, p),
        d / "FORMULAS" / f"{slug}-formulas.pdf": lambda p: build_formulas(data, p),
        d / "SOLVED-EXAMPLES" / f"{slug}-solved-examples.pdf": lambda p: build_solved(data, p),
        d / "PRACTICE-SHEETS" / f"{slug}-worksheet.pdf": lambda p: build_worksheet(data, p),
        d / "MCQ" / f"{slug}-mcq-bank.pdf": lambda p: build_mcq(data, p),
        d / "ANSWER-KEYS" / f"{slug}-answer-key.pdf": lambda p: build_answer_key(data, p),
        d / "CHAPTER-TESTS" / f"{slug}-chapter-test.pdf": lambda p: build_test(data, p),
        d / "HOMEWORK" / f"{slug}-homework.pdf": lambda p: build_homework(data, p),
        d / "SUMMARIES" / f"{slug}-summary.pdf": lambda p: build_summary(data, p),
    }
    for path, builder in mapping.items():
        builder(path)
        print("Wrote", path.relative_to(ROOT))


def main():
    for meta in CHAPTERS:
        generate_one(meta)


if __name__ == "__main__":
    main()
