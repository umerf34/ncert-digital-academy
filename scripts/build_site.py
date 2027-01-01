#!/usr/bin/env python3
"""Build the static NCERT Digital Academy site into _site/."""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "_site"
WEB = ROOT / "WEBSITE"
CURRICULUM = json.loads((ROOT / "RESEARCH/curriculum.json").read_text())

import sys
sys.path.insert(0, str(ROOT / "scripts"))
from published import PUBLISHED as PILOTS

PDFS = [
    ("Study PDF", "STUDY-PDF", "{slug}-study.pdf"),
    ("Lecture notes", "LECTURE-NOTES", "{slug}-lecture-notes.pdf"),
    ("Quick revision", "REVISION", "{slug}-revision.pdf"),
    ("Formulae and definitions", "FORMULAS", "{slug}-formulas.pdf"),
    ("Solved examples", "SOLVED-EXAMPLES", "{slug}-solved-examples.pdf"),
    ("Practice worksheet", "PRACTICE-SHEETS", "{slug}-worksheet.pdf"),
    ("MCQ bank", "MCQ", "{slug}-mcq-bank.pdf"),
    ("Answer key", "ANSWER-KEYS", "{slug}-answer-key.pdf"),
    ("Chapter test", "CHAPTER-TESTS", "{slug}-chapter-test.pdf"),
    ("Homework", "HOMEWORK", "{slug}-homework.pdf"),
    ("Summary", "SUMMARIES", "{slug}-summary.pdf"),
]


def chapters():
    out = []
    for cls, subjects in CURRICULUM["classes"].items():
        for subject, block in subjects.items():
            for ch in block.get("chapters", []):
                item = dict(ch)
                item["class"] = int(cls)
                item["subject"] = "Physics" if subject == "physics" else "Mathematics"
                item["subject_key"] = subject
                out.append(item)
    return out


def href_from(depth: int, path: str) -> str:
    prefix = "../" * depth
    return prefix + path


def shell(title: str, body: str, depth: int, extra_head: str = "", chapter_id: str = "") -> str:
    css = href_from(depth, "css/styles.css")
    js = href_from(depth, "js/app.js")
    home = href_from(depth, "index.html")
    search = href_from(depth, "search/index.html")
    dash = href_from(depth, "dashboard/index.html")
    c8 = href_from(depth, "class/8/index.html")
    c9 = href_from(depth, "class/9/index.html")
    c10 = href_from(depth, "class/10/index.html")
    data_attr = f' data-chapter="{chapter_id}"' if chapter_id else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} · NCERT Digital Academy</title>
  <meta name="description" content="Free Physics and Mathematics lessons for Classes 8, 9 and 10, aligned with NCERT 2026-27.">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&family=Source+Serif+4:wght@600;700&display=swap">
  <link rel="stylesheet" href="{css}">
  <link rel="stylesheet" href="{href_from(depth, "vendor/katex/katex.min.css")}">
  {extra_head}
</head>
<body{data_attr}>
  <a class="skip" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="wrap header-row">
      <a class="logo" href="{home}">NCERT <span>Digital Academy</span></a>
      <button class="icon-btn menu-btn" id="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
      <nav class="nav" id="site-nav" aria-label="Primary">
        <a href="{c8}">Class 8</a>
        <a href="{c9}">Class 9</a>
        <a href="{c10}">Class 10</a>
        <a href="{search}">Search</a>
        <a href="{dash}">Dashboard</a>
      </nav>
      <div class="header-actions">
        <button class="icon-btn" id="theme-toggle" type="button">Theme</button>
      </div>
    </div>
  </header>
  <main id="main" class="wrap">
    {body}
  </main>
  <footer class="site-footer">
    <div class="wrap">
      <p>Free learning support for Indian students. Aligned with NCERT textbooks for 2026-27. Original explanations; not a copy of NCERT text.</p>
      <p>Physics is taught inside NCERT Science. Chapter numbers on this site are the original NCERT numbers.</p>
    </div>
  </footer>
  <script src="{js}"></script>
  <script defer src="{href_from(depth, "vendor/katex/katex.min.js")}"></script>
  <script defer src="{href_from(depth, "vendor/katex/auto-render.min.js")}"></script>
  <script>
    document.addEventListener("DOMContentLoaded", function () {{
      if (window.renderMathInElement) {{
        renderMathInElement(document.body, {{
          delimiters: [
            {{left: "$$", right: "$$", display: true}},
            {{left: "\\\\[", right: "\\\\]", display: true}},
            {{left: "\\\\(", right: "\\\\)", display: false}}
          ],
          throwOnError: false
        }});
      }}
    }});
  </script>
</body>
</html>
"""


def write(path: Path, html: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")


def chapter_card(ch, depth):
    ready = ch["id"] in PILOTS
    href = href_from(depth, f"chapter/{ch['id']}/index.html")
    part = ""
    if ch.get("part") and f"Part {ch['part']}" not in (ch.get("ncert_book") or ""):
        part = f" · Part {ch['part']}"
    badge = "badge-ready" if ready else "badge-soon"
    label = "Ready" if ready else "Coming soon"
    extra = " · Interdisciplinary" if ch.get("classification") == "partial" else ""
    return f"""<a class="chapter-item" href="{href}">
      <span><strong>{ch['title']}</strong><br>
      <span class="muted">{ch['ncert_book']}{part} · NCERT Ch {ch['ncert_chapter_no']}{extra}</span></span>
      <span class="badge {badge}">{label}</span>
    </a>"""


def build_home(all_ch):
    featured = [c for c in all_ch if c["id"] in PILOTS]
    body = f"""
    <section class="hero">
      <p class="kicker">Academic session 2026-27</p>
      <h1>Physics and Mathematics, chapter by chapter.</h1>
      <p class="lede">A free learning site for Classes 8, 9 and 10. Every chapter from the current NCERT books is listed. Ready chapters have full lessons; the rest are marked coming soon.</p>
      <p><a class="btn btn-primary" href="search/index.html">Search chapters</a>
         <a class="btn" href="dashboard/index.html">Open dashboard</a></p>
    </section>
    <section>
      <h2>Choose a class</h2>
      <div class="grid grid-3">
        <a class="card" href="class/8/index.html"><p class="kicker">Class 8</p><h3>Curiosity and Ganita Prakash</h3><p class="muted">20 Physics and Mathematics chapters</p></a>
        <a class="card" href="class/9/index.html"><p class="kicker">Class 9</p><h3>Exploration and Ganita Manjari</h3><p class="muted">20 Physics and Mathematics chapters</p></a>
        <a class="card" href="class/10/index.html"><p class="kicker">Class 10</p><h3>Science and Mathematics</h3><p class="muted">18 Physics and Mathematics chapters</p></a>
      </div>
    </section>
    <section>
      <h2>Choose a subject</h2>
      <div class="grid grid-2">
        <div class="card"><h3>Physics</h3><p>Listed with the original NCERT Science chapter numbers.</p>
          <p><a href="class/8/physics/index.html">Class 8</a> · <a href="class/9/physics/index.html">Class 9</a> · <a href="class/10/physics/index.html">Class 10</a></p></div>
        <div class="card"><h3>Mathematics</h3><p>Part I and Part II keep the numbering printed in each book.</p>
          <p><a href="class/8/mathematics/index.html">Class 8</a> · <a href="class/9/mathematics/index.html">Class 9</a> · <a href="class/10/mathematics/index.html">Class 10</a></p></div>
      </div>
    </section>
    <section>
      <h2>Featured lessons</h2>
      <div class="chapter-list">
        {''.join(chapter_card(c, 0) for c in featured)}
      </div>
    </section>
    """
    write(SITE / "index.html", shell("Home", body, 0))


def build_class_pages(all_ch):
    for cls in (8, 9, 10):
        chs = [c for c in all_ch if c["class"] == cls]
        body = f"""
        <section class="hero"><p class="kicker">Class {cls}</p><h1>Class {cls} chapters</h1>
        <p class="lede">Pick Physics or Mathematics. Coming-soon chapters already have a page, so no link is broken.</p></section>
        <div class="grid grid-2">
          <a class="card" href="physics/index.html"><h2>Physics</h2><p>{sum(1 for c in chs if c['subject']=='Physics')} chapters from NCERT Science</p></a>
          <a class="card" href="mathematics/index.html"><h2>Mathematics</h2><p>{sum(1 for c in chs if c['subject']=='Mathematics')} chapters</p></a>
        </div>
        """
        write(SITE / f"class/{cls}/index.html", shell(f"Class {cls}", body, 2))
        for subject, key in (("Physics", "physics"), ("Mathematics", "mathematics")):
            subset = [c for c in chs if c["subject"] == subject]
            items = "\n".join(chapter_card(c, 3) for c in subset)
            body = f"""
            <section class="hero"><p class="kicker">Class {cls}</p><h1>{subject}</h1>
            <p class="lede">{len(subset)} chapters from the 2026-27 curriculum database.</p></section>
            <div class="chapter-list">{items}</div>
            """
            write(SITE / f"class/{cls}/{key}/index.html", shell(f"Class {cls} {subject}", body, 3))


def pdf_links(ch_id, depth):
    meta = PILOTS[ch_id]
    links = []
    for label, folder, pattern in PDFS:
        rel = f"files/{meta['class_dir']}/{folder}/{pattern.format(slug=meta['slug'])}"
        links.append(f'<li><a href="{href_from(depth, rel)}">{label}</a></li>')
    return "<ul>" + "".join(links) + "</ul>"


def coming_soon_page(ch, prev_ch, next_ch):
    depth = 2
    objs = "".join(f"<li>{o}</li>" for o in ch.get("objectives", [])[:6])
    nav = chapter_nav(prev_ch, next_ch, depth)
    body = f"""
    <section class="hero">
      <p class="kicker">Class {ch['class']} · {ch['subject']}</p>
      <h1>{ch['title']}</h1>
      <p class="lede">{ch['ncert_book']} · NCERT Chapter {ch['ncert_chapter_no']}{' · Part ' + ch['part'] if ch.get('part') else ''}</p>
      <p><span class="badge badge-soon">Coming soon</span></p>
    </section>
    <div class="card">
      <p>This chapter is listed from the verified 2026-27 curriculum. Full lessons, PDFs and quizzes are not published yet.</p>
      {"<h2>Learning objectives</h2><ul>" + objs + "</ul>" if objs else ""}
      <p><a href="{ch.get('source_url') or ch.get('alternate_source_url') or '#'}">Official chapter source</a></p>
    </div>
    {nav}
    """
    write(SITE / f"chapter/{ch['id']}/index.html", shell(ch["title"], body, depth, chapter_id=ch["id"]))


def chapter_nav(prev_ch, next_ch, depth):
    left = f'<a href="{href_from(depth, "chapter/" + prev_ch["id"] + "/index.html")}">← {prev_ch["title"]}</a>' if prev_ch else "<span></span>"
    right = f'<a href="{href_from(depth, "chapter/" + next_ch["id"] + "/index.html")}">{next_ch["title"]} →</a>' if next_ch else "<span></span>"
    return f'<nav class="chapter-nav" aria-label="Chapter">{left}{right}</nav>'


def markdown_to_html(md: str) -> str:
    lines = md.splitlines()
    out = []
    in_list = False
    in_math = False
    math = []
    para = []

    def flush_para():
        nonlocal para
        if para:
            out.append("<p>" + " ".join(para) + "</p>")
            para = []

    def close_list():
        nonlocal in_list
        if in_list:
            out.append("</ul>")
            in_list = False

    for line in lines:
        if line.strip() == "$$":
            flush_para(); close_list()
            if in_math:
                out.append("<div class='formula'>\\[" + " ".join(math) + "\\]</div>")
                math = []
                in_math = False
            else:
                in_math = True
            continue
        if in_math:
            math.append(line.strip())
            continue
        if line.startswith("### "):
            flush_para(); close_list()
            out.append(f"<h3>{line[4:]}</h3>")
        elif line.startswith("- "):
            flush_para()
            if not in_list:
                out.append("<ul>")
                in_list = True
            item = line[2:].replace("**", "")
            out.append(f"<li>{item}</li>")
        elif not line.strip():
            flush_para(); close_list()
        else:
            close_list()
            para.append(line.strip())
    flush_para(); close_list()
    return "\n".join(out)


def published_page(ch, data, prev_ch, next_ch):
    depth = 2
    tabs = [
        ("learn", "Learn the chapter"),
        ("pdf", "Download study PDF"),
        ("notes", "Lecture notes"),
        ("worksheet", "Practice worksheets"),
        ("solved", "Solved examples"),
        ("mcq", "MCQ tests"),
        ("mock", "Mock tests"),
        ("sim", "Interactive simulations"),
        ("revision", "Revision"),
    ]
    tab_html = "".join(
        f'<button class="tab" type="button" role="tab" data-tab="{tid}" aria-selected="false">{label}</button>'
        for tid, label in tabs
    )
    meta = PILOTS[ch["id"]]
    slug = meta["slug"]
    cdir = meta["class_dir"]

    def pdf(folder, name):
        return href_from(depth, f"files/{cdir}/{folder}/{name}")

    lesson_steps = "".join(f"<article class='card'><h3>{s['title']}</h3><p>{s['body']}</p></article>" for s in data["lesson_steps"])
    kc = "".join(f"<li><strong>{k['q']}</strong> {k['a']}</li>" for k in data["knowledge_check"])
    activity = "".join(f"<li>{s}</li>" for s in data["activity"]["steps"])
    solved = "".join(
        f"<article class='card'><h3>{ex['q']}</h3><ol>{''.join('<li>'+st+'</li>' for st in ex['steps'])}</ol><p><strong>Answer:</strong> {ex['answer']}</p></article>"
        for ex in data["solved_examples"]
    )
    sims = "".join(
        f"<h3>{title}</h3><iframe class='sim-frame' title='{title}' src='{href_from(depth, src)}'></iframe>"
        for title, src in meta["sims"]
    )
    homework = "".join(f"<li>{h}</li>" for h in data["homework"]["homework"])
    extra = "".join(f"<li>{h}</li>" for h in data["homework"]["extra"])
    downloads = pdf_links(ch["id"], depth)

    learn_body = data["learn_html"]
    formula_html = "".join(
        f"<div class='formula'>\\[{f.get('latex') or f['expr']}\\]</div>"
        for f in data["formulas"]
    )
    panels = f"""
    <section class="panel" data-panel="learn">
      <div class="card">{learn_body}</div>
      <div class="card"><h2>Formulae</h2>{formula_html}</div>
      <h2>Interactive lesson</h2>
      <p><strong>Prerequisites:</strong> {'; '.join(data['prerequisites'])}</p>
      <div class="grid">{lesson_steps}</div>
      <div class="card"><h3>Activity: {data['activity']['title']}</h3><ol>{activity}</ol></div>
      <div class="card"><h3>Knowledge check</h3><ul>{kc}</ul></div>
      <div class="card"><h3>Homework</h3><ol>{homework}</ol></div>
      <div class="card"><h3>Summary</h3><ul>{''.join('<li>'+s+'</li>' for s in data['summary'])}</ul></div>
    </section>
    <section class="panel" data-panel="pdf">
      <div class="card"><h2>Study PDF</h2><p>Introduction, objectives, explanations, definitions, formulae, diagrams, solved examples, applications, summary and exam points.</p>
      <p><a class="btn btn-primary" href="{pdf('STUDY-PDF', slug + '-study.pdf')}">Download study PDF</a></p>
      <h3>All downloads</h3>{downloads}</div>
    </section>
    <section class="panel" data-panel="notes">
      <div class="card"><h2>Lecture notes</h2>
      <p><a class="btn btn-primary" href="{pdf('LECTURE-NOTES', slug + '-lecture-notes.pdf')}">Download lecture notes PDF</a></p>
      {''.join(f"<h3>{s['title']}</h3><p>{s['body']}</p>" for s in data['lesson_steps'])}
      </div>
    </section>
    <section class="panel" data-panel="worksheet">
      <div class="card"><h2>Practice worksheet</h2>
      <p>MCQ, fill in the blanks, true/false, match, very short, short, long, numerical, application, HOTS and case-based questions at three levels.</p>
      <p><a class="btn btn-primary" href="{pdf('PRACTICE-SHEETS', slug + '-worksheet.pdf')}">Download worksheet PDF</a>
         <a class="btn" href="{pdf('ANSWER-KEYS', slug + '-answer-key.pdf')}">Download answer key</a></p></div>
    </section>
    <section class="panel" data-panel="solved">{solved}</section>
    <section class="panel" data-panel="mcq">
      <div class="card"><h2>MCQ bank</h2>
      <p>{len(data['mcq'])} questions with instant checking and explanations.</p>
      <p><a href="{pdf('MCQ', slug + '-mcq-bank.pdf')}">Download MCQ PDF</a></p></div>
      <div id="quiz-root"></div>
    </section>
    <section class="panel" data-panel="mock">
      <div class="card"><h2>Chapter test</h2>
      <p>A 10-question chapter test. Full-syllabus mock papers for the class will be added in a later batch.</p>
      <p><a href="{pdf('CHAPTER-TESTS', slug + '-chapter-test.pdf')}">Download chapter test PDF</a></p></div>
      <div id="test-root"></div>
    </section>
    <section class="panel" data-panel="sim">{sims}</section>
    <section class="panel" data-panel="revision">
      <div class="card"><h2>Quick revision</h2>
      <ul>{''.join('<li>'+p+'</li>' for p in data['revision_points'])}</ul>
      <p><a href="{pdf('REVISION', slug + '-revision.pdf')}">One-page revision PDF</a> ·
         <a href="{pdf('FORMULAS', slug + '-formulas.pdf')}">Formulae PDF</a> ·
         <a href="{pdf('SUMMARIES', slug + '-summary.pdf')}">Summary PDF</a></p>
      <h3>Concept map</h3>
      <pre class="formula">{data['concept_map_mermaid']}</pre>
      <div class="mermaid">{data['concept_map_mermaid']}</div>
      <h3>Extra practice</h3><ol>{extra}</ol>
      </div>
    </section>
    """
    extra_head = """
    <script type="module">
      import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
      mermaid.initialize({ startOnLoad: true, theme: "neutral" });
    </script>
    """
    body = f"""
    <section class="hero">
      <p class="kicker">Class {ch['class']} · {ch['subject']} · Ready chapter</p>
      <h1>{ch['title']}</h1>
      <p class="lede">{ch['ncert_book']} · NCERT Chapter {ch['ncert_chapter_no']}{' · Part ' + ch['part'] if ch.get('part') else ''}</p>
    </section>
    <div class="tabs" role="tablist">{tab_html}</div>
    {panels}
    {chapter_nav(prev_ch, next_ch, depth)}
    <script>
      window.NDA_QUIZ = {json.dumps(data['mcq'], ensure_ascii=False)};
      window.NDA_TEST = {json.dumps(data['test'], ensure_ascii=False)};
    </script>
    """
    write(SITE / f"chapter/{ch['id']}/index.html", shell(ch["title"], body, depth, extra_head, ch["id"]))


def build_search_and_dashboard(index):
    body = """
    <section class="hero"><h1>Search chapters</h1>
    <p class="lede">Search by title, class, subject, book or concept.</p>
    <label class="muted" for="chapter-search">Search</label>
    <input class="search-box" id="chapter-search" type="search" placeholder="Try light, cube, Class 10…">
    </section>
    <div class="chapter-list" id="search-results"></div>
    """
    extra = f"<script>window.NDA_INDEX = {json.dumps(index, ensure_ascii=False)};</script>"
    write(SITE / "search/index.html", shell("Search", body, 1, extra))
    body = """
    <section class="hero"><h1>Student dashboard</h1>
    <p class="lede">Progress is stored only in this browser. There is no account and no server.</p></section>
    <div id="dashboard-root"></div>
    """
    write(SITE / "dashboard/index.html", shell("Dashboard", body, 1, extra))


def copy_assets():
    shutil.copytree(WEB / "css", SITE / "css", dirs_exist_ok=True)
    shutil.copytree(WEB / "js", SITE / "js", dirs_exist_ok=True)
    shutil.copytree(WEB / "simulations", SITE / "simulations", dirs_exist_ok=True)
    if (WEB / "vendor").exists():
        shutil.copytree(WEB / "vendor", SITE / "vendor", dirs_exist_ok=True)
    for meta in PILOTS.values():
        src = ROOT / meta["class_dir"]
        dst = SITE / "files" / meta["class_dir"]
        if src.exists():
            shutil.copytree(src, dst, dirs_exist_ok=True)
    (SITE / ".nojekyll").write_text("")
    # copy simulations into class folders for the requested layout
    for meta in PILOTS.values():
        sim_dir = ROOT / meta["class_dir"] / "SIMULATIONS"
        sim_dir.mkdir(parents=True, exist_ok=True)
        for _title, src in meta["sims"]:
            name = Path(src).name
            source = WEB / src
            if source.exists():
                shutil.copy(source, sim_dir / name)
    # lesson and concept map files
    for cid, meta in PILOTS.items():
        data = json.loads(meta["json"].read_text())
        lesson_dir = ROOT / meta["class_dir"] / "LESSONS"
        lesson_dir.mkdir(parents=True, exist_ok=True)
        (lesson_dir / f"{meta['slug']}-lesson.html").write_text(
            "<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>Lesson</title></head><body>"
            f"<h1>{data['title']}</h1>"
            + "".join(f"<h2>{s['title']}</h2><p>{s['body']}</p>" for s in data["lesson_steps"])
            + "</body></html>",
            encoding="utf-8",
        )
        summary_dir = ROOT / meta["class_dir"] / "SUMMARIES"
        summary_dir.mkdir(parents=True, exist_ok=True)
        (summary_dir / f"{meta['slug']}-concept-map.mmd").write_text(data["concept_map_mermaid"] + "\n", encoding="utf-8")


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    SITE.mkdir()
    all_ch = chapters()
    assert len(all_ch) == 58, len(all_ch)
    copy_assets()
    # Recopy class folders after lesson/simulation files are written.
    for meta in PILOTS.values():
        src = ROOT / meta["class_dir"]
        dst = SITE / "files" / meta["class_dir"]
        if src.exists():
            shutil.copytree(src, dst, dirs_exist_ok=True)
    build_home(all_ch)
    build_class_pages(all_ch)
    by_group = {}
    for ch in all_ch:
        by_group.setdefault((ch["class"], ch["subject"]), []).append(ch)
    for ch in all_ch:
        group = by_group[(ch["class"], ch["subject"])]
        idx = group.index(ch)
        prev_ch = group[idx - 1] if idx else None
        next_ch = group[idx + 1] if idx + 1 < len(group) else None
        if ch["id"] in PILOTS:
            data = json.loads(PILOTS[ch["id"]]["json"].read_text())
            published_page(ch, data, prev_ch, next_ch)
        else:
            coming_soon_page(ch, prev_ch, next_ch)
    index = []
    for ch in all_ch:
        index.append({
            "id": ch["id"],
            "title": ch["title"],
            "class": ch["class"],
            "subject": ch["subject"],
            "book": ch["ncert_book"],
            "chapter": ch["ncert_chapter_no"],
            "concepts": ch.get("concepts", []),
            "ready": ch["id"] in PILOTS,
            "href": f"../chapter/{ch['id']}/index.html",
        })
    # search page is one level down, so href ../chapter is correct
    build_search_and_dashboard(index)
    # also write index for pages at other depths? dashboard and search share the same hrefs.
    print(f"Built site with {len(all_ch)} chapters into {SITE}")


if __name__ == "__main__":
    main()
