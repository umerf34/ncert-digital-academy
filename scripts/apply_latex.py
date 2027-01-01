#!/usr/bin/env python3
"""Attach LaTeX source to every published formula and display equation."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

LATEX = {
    "C10-PHY-CH09": [
        r"\angle i = \angle r",
        r"R = 2f",
        r"\frac{1}{v} + \frac{1}{u} = \frac{1}{f}",
        r"m = \frac{h'}{h} = -\frac{v}{u}",
        r"n = \frac{c}{v}",
        r"n_1 \sin i = n_2 \sin r",
        r"\frac{1}{v} - \frac{1}{u} = \frac{1}{f}",
        r"m = \frac{h'}{h} = \frac{v}{u}",
        r"P = \frac{1}{f}\quad (f \text{ in m});\ \text{unit: dioptre (D)}",
        r"P = P_1 + P_2 + \cdots",
    ],
    "C8-MATH-P1-CH01": [
        r"n^{2} = n \times n",
        r"n^{3} = n \times n \times n",
        r"1 + 3 + \cdots + (2n - 1) = n^{2}",
        r"(n + 1)^{2} - n^{2} = 2n + 1",
        r"\text{Between } n^{2} \text{ and } (n+1)^{2} \text{ there are } 2n \text{ natural numbers}",
        r"\text{Every prime exponent is even}",
        r"\text{Every prime exponent is a multiple of } 3",
    ],
    "C10-PHY-CH10": [
        r"P = \frac{1}{f}\quad (f \text{ in m});\ \text{unit: dioptre}",
        r"\text{If the far point is } x\text{ m},\ f = -x \text{ and } P = -\frac{1}{x}",
        r"\frac{1}{v} - \frac{1}{u} = \frac{1}{f},\quad u = -0.25\,\text{m},\ v = -(\text{near point})",
        r"\text{About } 25\,\text{cm to infinity}",
    ],
    "C10-PHY-CH11": [
        r"I = \frac{Q}{t}",
        r"V = \frac{W}{Q}",
        r"V = IR",
        r"R = \frac{\rho l}{A}",
        r"R = R_1 + R_2 + \cdots",
        r"\frac{1}{R} = \frac{1}{R_1} + \frac{1}{R_2} + \cdots",
        r"H = I^{2}Rt",
        r"P = VI = I^{2}R = \frac{V^{2}}{R}",
        r"1\,\text{kWh} = 3.6 \times 10^{6}\,\text{J}",
    ],
    "C10-PHY-CH12": [
        r"\text{Thumb: current; curled fingers: magnetic field}",
        r"\text{Forefinger: field; middle finger: current; thumb: force}",
        r"T = \frac{1}{f}",
        r"220\,\text{V AC},\ 50\,\text{Hz}",
        r"I = \frac{P}{V}",
    ],
}

# Display equations already present as HTML formula blocks, mapped to LaTeX.
DISPLAY = {
    "R = 2f": r"R = 2f",
    "1/v + 1/u = 1/f &nbsp;&nbsp; m = h′/h = −v/u": r"\frac{1}{v}+\frac{1}{u}=\frac{1}{f},\qquad m=\frac{h'}{h}=-\frac{v}{u}",
    "Absolute refractive index n = c / v": r"n = \frac{c}{v}",
    "1/v − 1/u = 1/f &nbsp;&nbsp; m = h′/h = v/u &nbsp;&nbsp; P = 1/f (f in metres)": r"\frac{1}{v}-\frac{1}{u}=\frac{1}{f},\qquad m=\frac{h'}{h}=\frac{v}{u},\qquad P=\frac{1}{f}\ (f\text{ in m})",
    "1 + 3 + 5 + … + (2n − 1) = n<sup>2</sup>": r"1+3+5+\cdots+(2n-1)=n^{2}",
    "324 = 2<sup>2</sup> × 3<sup>4</sup> = (2 × 3<sup>2</sup>)<sup>2</sup> = 18<sup>2</sup>": r"324 = 2^{2} \times 3^{4} = (2 \times 3^{2})^{2} = 18^{2}",
    "1729 = 1<sup>3</sup> + 12<sup>3</sup> = 9<sup>3</sup> + 10<sup>3</sup>": r"1729 = 1^{3} + 12^{3} = 9^{3} + 10^{3}",
    "3375 = 3<sup>3</sup> × 5<sup>3</sup> = 15<sup>3</sup>, so ∛3375 = 15": r"3375 = 3^{3} \times 5^{3} = 15^{3},\quad \sqrt[3]{3375}=15",
    "P = 1/f &nbsp; (f in metres)": r"P = \frac{1}{f}\quad (f\text{ in m})",
    "I = Q/t": r"I = \frac{Q}{t}",
    "V = W/Q": r"V = \frac{W}{Q}",
    "V = IR": r"V = IR",
    "R = ρl / A": r"R = \frac{\rho l}{A}",
    "H = I²Rt = VIt = V²t / R": r"H = I^{2}Rt = VIt = \frac{V^{2}t}{R}",
    "P = VI &nbsp;&nbsp; 1 kWh = 3.6 × 10<sup>6</sup> J": r"P = VI,\qquad 1\,\text{kWh} = 3.6 \times 10^{6}\,\text{J}",
    "P = VI &nbsp;&nbsp; 1 kWh = 3.6 × 10⁶ J": r"P = VI,\qquad 1\,\text{kWh} = 3.6 \times 10^{6}\,\text{J}",
    "T = 1/f": r"T = \frac{1}{f}",
}


def html_to_markdown(html: str) -> str:
    text = html
    text = re.sub(
        r"<div class='formula'>(.*?)</div>",
        lambda m: "\n\n$$\n" + DISPLAY.get(m.group(1), m.group(1)) + "\n$$\n\n",
        text,
        flags=re.S,
    )
    text = text.replace("<h3>", "\n\n### ").replace("</h3>", "\n\n")
    text = text.replace("<p>", "\n\n").replace("</p>", "\n\n")
    text = text.replace("<ul>", "\n").replace("</ul>", "\n")
    text = text.replace("<ol>", "\n").replace("</ol>", "\n")
    text = text.replace("<li>", "- ").replace("</li>", "\n")
    text = text.replace("<strong>", "**").replace("</strong>", "**")
    text = text.replace("<em>", "*").replace("</em>", "*")
    text = re.sub(r"<br\s*/?>", "\n", text)
    text = text.replace("&nbsp;", " ")
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def main():
    for cid, latex_list in LATEX.items():
        path = ROOT / "content" / cid / "chapter.json"
        data = json.loads(path.read_text())
        if len(data["formulas"]) != len(latex_list):
            raise SystemExit(f"{cid}: formula count {len(data['formulas'])} != latex {len(latex_list)}")
        for formula, latex in zip(data["formulas"], latex_list):
            formula["latex"] = latex
        # Convert display formula blocks in the lesson HTML to LaTeX delimiters.
        html = data["learn_html"]
        def repl(match):
            raw = match.group(1)
            if raw.startswith("\\["):
                return match.group(0)
            latex = DISPLAY.get(raw)
            if not latex:
                raise SystemExit(f"{cid}: no LaTeX mapping for display formula: {raw}")
            return f"<div class='formula'>\\[{latex}\\]</div>"
        data["learn_html"] = re.sub(r"<div class='formula'>(.*?)</div>", repl, html, flags=re.S)
        inline = [
            ("I = Q/t", r"\(I = \frac{Q}{t}\)"),
            ("V = W/Q", r"\(V = \frac{W}{Q}\)"),
            ("V = IR", r"\(V = IR\)"),
            ("R = ρl/A", r"\(R = \frac{\rho l}{A}\)"),
            ("H = I²Rt", r"\(H = I^{2}Rt\)"),
            ("P = VI", r"\(P = VI\)"),
            ("P = 1/f", r"\(P = \frac{1}{f}\)"),
            ("T = 1/f", r"\(T = \frac{1}{f}\)"),
            ("I = P/V", r"\(I = \frac{P}{V}\)"),
            ("n = c/v", r"\(n = \frac{c}{v}\)"),
            ("1/v + 1/u = 1/f", r"\(\frac{1}{v} + \frac{1}{u} = \frac{1}{f}\)"),
            ("1/v − 1/u = 1/f", r"\(\frac{1}{v} - \frac{1}{u} = \frac{1}{f}\)"),
            ("R = 2f", r"\(R = 2f\)"),
        ]
        parts = re.split(r"(<div class='formula'>.*?</div>)", data["learn_html"], flags=re.S)
        rebuilt = []
        for part in parts:
            if part.startswith("<div class='formula'>"):
                rebuilt.append(part)
                continue
            chunks = re.split(r"(\\\(.*?\\\))", part)
            fixed = []
            for chunk in chunks:
                if chunk.startswith("\\("):
                    fixed.append(chunk)
                    continue
                for src, dst in inline:
                    chunk = chunk.replace(src, dst)
                fixed.append(chunk)
            rebuilt.append("".join(fixed))
        data["learn_html"] = "".join(rebuilt)
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
        md = html_to_markdown(html)
        (ROOT / "content" / cid / "learn.md").write_text(md, encoding="utf-8")
        print("LaTeX + Markdown written for", cid)
    # Chapters that already store LaTeX still get a Markdown export.
    for path in sorted((ROOT / "content").glob("*/chapter.json")):
        cid = path.parent.name
        if cid in LATEX:
            continue
        data = json.loads(path.read_text())
        if not data.get("formulas") or not data["formulas"][0].get("latex"):
            continue
        (path.parent / "learn.md").write_text(html_to_markdown(data["learn_html"]), encoding="utf-8")
        print("Markdown written for", cid)


if __name__ == "__main__":
    main()
