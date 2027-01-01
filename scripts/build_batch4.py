#!/usr/bin/env python3
"""Write Class 10 Mathematics chapters 8-14 with LaTeX and verified answers."""
from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PI = 22 / 7


def q(text, options, answer, explanation):
    assert 0 <= answer < len(options), text
    return {"q": text, "options": options, "answer": answer, "explanation": explanation}


def bank(rows):
    items = [q(*row) for row in rows]
    assert len(items) >= 30, len(items)
    return items


def worksheet(mcq, fills, short, numerical, application):
    def level(items):
        return {
            "mcq": items,
            "fill": fills,
            "tf": [
                "A formula may be used without checking its conditions.",
                "A worked solution should show each algebraic step.",
                "An unchecked numerical answer is enough for this worksheet.",
            ],
            "match": [["Given data", "What the question states"], ["Formula", "The relation used"], ["Answer", "The verified result"]],
            "vsa": ["State one definition from this chapter.", "Write one formula from this chapter."],
            "short": [short],
            "long": ["Solve the short-answer problem again and check the result by a second method or by substitution."],
            "numerical": [numerical],
            "application": [application],
            "hots": ["Explain what goes wrong if the main condition of this chapter is ignored."],
            "case": ["A student uses the chapter formula but forgets the condition. Say whether the answer can be trusted, and why."],
        }
    return {"basic": level(mcq[:6]), "intermediate": level(mcq[6:12]), "advanced": level(mcq[12:18])}


def chapter(meta, learn, formulas, examples, numericals, mcq, test, lesson, revision, summary, concept, homework, fills, fill_ans):
    data = {
        **meta,
        "learn_html": learn,
        "formulas": formulas,
        "solved_examples": examples,
        "numericals": numericals,
        "mcq": mcq,
        "test": test,
        "worksheet": worksheet(mcq, fills, examples[0]["q"], examples[min(1, len(examples) - 1)]["q"], meta["applications"][0]),
        "homework": homework,
        "fill_answers": {k: fill_ans for k in ("basic", "intermediate", "advanced")},
        "tf_answers": {k: ["False", "True", "False"] for k in ("basic", "intermediate", "advanced")},
        "lesson_steps": lesson,
        "revision_points": revision,
        "summary": summary,
        "concept_map_mermaid": concept,
        "exam_points": revision,
    }
    path = ROOT / "content" / meta["id"] / "chapter.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print("wrote", meta["id"], "mcq", len(mcq))


def ch08():
    assert abs(3 / 5 - 0.6) < 1e-9
    mcq = bank([
        ("sin θ equals", ["opposite/hypotenuse", "adjacent/hypotenuse", "opposite/adjacent", "hypotenuse/opposite"], 0, "Sine is opposite over hypotenuse."),
        ("cos θ equals", ["adjacent/hypotenuse", "opposite/hypotenuse", "opposite/adjacent", "adjacent/opposite"], 0, "Cosine is adjacent over hypotenuse."),
        ("tan θ equals", ["opposite/adjacent", "adjacent/opposite", "opposite/hypotenuse", "1"], 0, "Tangent is opposite over adjacent."),
        ("cosec θ is the reciprocal of", ["sin θ", "cos θ", "tan θ", "sec θ"], 0, "cosec θ = 1/sin θ."),
        ("sec θ is the reciprocal of", ["cos θ", "sin θ", "tan θ", "cot θ"], 0, "sec θ = 1/cos θ."),
        ("cot θ is the reciprocal of", ["tan θ", "sin θ", "cos θ", "sec θ"], 0, "cot θ = 1/tan θ."),
        ("sin²θ + cos²θ equals", ["1", "0", "tan θ", "2"], 0, "Fundamental identity."),
        ("1 + tan²θ equals", ["sec²θ", "cosec²θ", "cot²θ", "sin²θ"], 0, "Second identity."),
        ("1 + cot²θ equals", ["cosec²θ", "sec²θ", "tan²θ", "1"], 0, "Third identity."),
        ("tan θ equals", ["sin θ / cos θ", "cos θ / sin θ", "sin θ × cos θ", "1"], 0, "Definition."),
        ("sin 30° equals", ["1/2", "√3/2", "1/√2", "1"], 0, "Standard value."),
        ("cos 60° equals", ["1/2", "√3/2", "0", "1"], 0, "Standard value."),
        ("tan 45° equals", ["1", "0", "√3", "1/√3"], 0, "Standard value."),
        ("sin 90° equals", ["1", "0", "1/2", "√3/2"], 0, "Standard value."),
        ("cos 0° equals", ["1", "0", "1/2", "undefined"], 0, "Standard value."),
        ("tan 0° equals", ["0", "1", "undefined", "√3"], 0, "Standard value."),
        ("sin 0° equals", ["0", "1", "1/2", "√3/2"], 0, "Standard value."),
        ("cos 90° equals", ["0", "1", "1/2", "undefined as a ratio of sides in the same way"], 0, "Standard value."),
        ("In a 3-4-5 triangle, if the side opposite θ is 3, sin θ is", ["3/5", "4/5", "3/4", "5/3"], 0, "Opposite 3, hypotenuse 5."),
        ("In that triangle, cos θ is", ["4/5", "3/5", "3/4", "5/4"], 0, "Adjacent 4, hypotenuse 5."),
        ("In that triangle, tan θ is", ["3/4", "4/3", "3/5", "4/5"], 0, "Opposite over adjacent."),
        ("If sin θ = 3/5 and θ is acute, cos θ is", ["4/5", "3/5", "5/3", "1"], 0, "cos θ = √(1 − sin²θ) = 4/5."),
        ("The trigonometric ratios of an acute angle depend on", ["the angle only", "the size of the triangle only", "the units only", "the colour of the diagram"], 0, "Similar triangles give the same ratios."),
        ("sec 60° equals", ["2", "1", "√2", "1/2"], 0, "1/cos 60° = 2."),
        ("cosec 30° equals", ["2", "1", "1/2", "√3"], 0, "1/sin 30° = 2."),
        ("cot 45° equals", ["1", "0", "√3", "undefined"], 0, "1/tan 45° = 1."),
        ("sin 45° equals", ["1/√2", "1/2", "√3/2", "1"], 0, "Standard value."),
        ("cos 45° equals", ["1/√2", "1", "0", "√3/2"], 0, "Standard value."),
        ("tan 30° equals", ["1/√3", "√3", "1", "0"], 0, "Standard value."),
        ("tan 60° equals", ["√3", "1/√3", "1", "0"], 0, "Standard value."),
        ("If tan θ = 1 and θ is acute, θ is", ["45°", "30°", "60°", "90°"], 0, "tan 45° = 1."),
        ("An identity is true", ["for every angle where both sides are defined", "for only one angle", "never", "only for 90°"], 0, "Definition."),
    ])
    test = [
        q("sin θ is", ["opposite/hypotenuse", "adjacent/hypotenuse", "opposite/adjacent", "1"], 0, "Definition."),
        q("sin²θ + cos²θ =", ["1", "0", "2", "tan θ"], 0, "Identity."),
        q("sin 30° =", ["1/2", "1", "0", "√3/2"], 0, "Standard."),
        q("tan 45° =", ["1", "0", "√3", "1/2"], 0, "Standard."),
        q("cos 60° =", ["1/2", "√3/2", "1", "0"], 0, "Standard."),
        q("In a 3-4-5 triangle with opposite side 3, sin θ =", ["3/5", "4/5", "3/4", "5/3"], 0, "3/5."),
        q("1 + tan²θ =", ["sec²θ", "cosec²θ", "1", "cot²θ"], 0, "Identity."),
        q("tan θ =", ["sin θ/cos θ", "cos θ/sin θ", "sin θ", "1"], 0, "Quotient."),
        q("cosec 30° =", ["2", "1/2", "1", "√3"], 0, "Reciprocal of 1/2."),
        q("Ratios of an acute angle depend on", ["the angle only", "triangle size only", "units", "colour"], 0, "Similarity."),
    ]
    examples = [
        {"id": "TR-SE-1", "q": "In a right triangle the side opposite θ is 3 cm and the hypotenuse is 5 cm. Find sin θ, cos θ and tan θ.",
         "steps": ["Adjacent side = √(5² − 3²) = 4 cm.", "sin θ = 3/5.", "cos θ = 4/5.", "tan θ = 3/4."],
         "aligned": [r"\sin\theta=\frac{3}{5}", r"\cos\theta=\frac{4}{5}", r"\tan\theta=\frac{3}{4}"],
         "answer": "sin θ = 3/5, cos θ = 4/5, tan θ = 3/4",
         "check": {"type": "trig_sides", "opp": 3, "adj": 4, "hyp": 5, "sin": 0.6, "cos": 0.8, "tan": 0.75}},
        {"id": "TR-SE-2", "q": "Evaluate sin 30° + cos 60°.",
         "steps": ["sin 30° = 1/2.", "cos 60° = 1/2.", "Sum = 1."],
         "aligned": [r"\sin 30^{\circ}=\frac{1}{2}", r"\cos 60^{\circ}=\frac{1}{2}", r"\frac{1}{2}+\frac{1}{2}=1"],
         "answer": "1", "check": {"type": "trig_value", "expr": "sin30+cos60", "value": 1}},
        {"id": "TR-SE-3", "q": "If sin θ = 3/5 and θ is acute, find cos θ.",
         "steps": ["cos²θ = 1 − sin²θ = 1 − 9/25 = 16/25.", "θ is acute, so cos θ is positive.", "cos θ = 4/5."],
         "aligned": [r"\cos^{2}\theta=1-\sin^{2}\theta=\frac{16}{25}", r"\cos\theta=\frac{4}{5}"],
         "answer": "4/5", "check": {"type": "trig_from_sin", "sin": 0.6, "cos": 0.8}},
    ]
    learn = """<p>In a right triangle, the trigonometric ratios of an acute angle \\(\\theta\\) are</p>
<div class='formula'>\\[\\sin\\theta=\\frac{\\text{opposite}}{\\text{hypotenuse}}\\]</div>
<div class='formula'>\\[\\cos\\theta=\\frac{\\text{adjacent}}{\\text{hypotenuse}}\\]</div>
<div class='formula'>\\[\\tan\\theta=\\frac{\\text{opposite}}{\\text{adjacent}}\\]</div>
<p>The reciprocal ratios are cosec, sec and cot. The ratios depend only on the angle, because triangles with the same acute angle are similar.</p>
<div class='formula'>\\[\\sin^{2}\\theta+\\cos^{2}\\theta=1\\]</div>
<div class='formula'>\\[1+\\tan^{2}\\theta=\\sec^{2}\\theta\\]</div>
<div class='formula'>\\[1+\\cot^{2}\\theta=\\mathrm{cosec}^{2}\\theta\\]</div>
<p>Standard values are needed for \\(0^{\\circ}\\), \\(30^{\\circ}\\), \\(45^{\\circ}\\), \\(60^{\\circ}\\) and \\(90^{\\circ}\\). The explorer shows the same angle on a right triangle and on the unit circle.</p>"""
    chapter(
        {"id": "C10-MATH-CH08", "class": 10, "subject": "Mathematics", "title": "Introduction to Trigonometry",
         "ncert_book": "Mathematics — Textbook for Class X", "ncert_chapter_no": 8,
         "objectives": ["Define the six trigonometric ratios.", "Use standard-angle values.", "Use the basic identities."],
         "prerequisites": ["Right triangles.", "Pythagoras theorem.", "Similar triangles."],
         "definitions": [{"term": "Sine", "meaning": "Opposite side divided by hypotenuse."}, {"term": "Cosine", "meaning": "Adjacent side divided by hypotenuse."}, {"term": "Tangent", "meaning": "Opposite side divided by adjacent side."}, {"term": "Trigonometric identity", "meaning": "An equation in trigonometric ratios that holds wherever both sides are defined."}],
         "applications": ["A surveyor uses a measured angle and one side to find another side of a right triangle."],
         "activity": {"title": "Change the angle", "steps": ["Open the trigonometry explorer.", "Set the angle to 30°.", "Check that sin²θ + cos²θ equals 1."]},
         "knowledge_check": [{"q": "What is sin 30°?", "a": "1/2"}, {"q": "What is sin²θ + cos²θ?", "a": "1"}]},
        learn,
        [{"name": "Sine, cosine, tangent", "expr": "sin = opp/hyp", "latex": r"\sin\theta=\frac{\mathrm{opposite}}{\mathrm{hypotenuse}}"},
         {"name": "Identity", "expr": "sin²θ + cos²θ = 1", "latex": r"\sin^{2}\theta+\cos^{2}\theta=1"},
         {"name": "Tangent identity", "expr": "1 + tan²θ = sec²θ", "latex": r"1+\tan^{2}\theta=\sec^{2}\theta"}],
        examples,
        [{"id": "TR1", "type": "trig_sides", "opp": 5, "adj": 12, "hyp": 13, "sin": 5/13, "cos": 12/13, "tan": 5/12},
         {"id": "TR2", "type": "trig_value", "expr": "tan45", "value": 1}],
        mcq, test,
        [{"title": "Name the sides", "body": "Opposite and adjacent are named from the angle, not from the page."},
         {"title": "Use a standard value", "body": "Memorise the ratios for 0°, 30°, 45°, 60° and 90°."},
         {"title": "Use an identity", "body": "If one ratio is known, an identity can give another."}],
        ["Sine, cosine and tangent compare sides of a right triangle.", "The three squared identities connect the ratios.", "Standard angles have fixed values."],
        ["Ratios depend only on the angle.", "Identities are used to rewrite expressions."],
        "flowchart TD\n  Angle[Acute angle] --> Ratios[Six ratios]\n  Ratios --> Standard[Standard values]\n  Ratios --> Identities[Identities]",
        {"homework": ["In a 5-12-13 triangle, find sin θ if the opposite side is 5.", "Evaluate tan 45°.", "If sin θ = 3/5 and θ is acute, find cos θ."],
         "extra": ["Show that 1 + tan² 45° = sec² 45°."]},
        ["sin θ = opposite / ___.", "sin 30° = ___.", "sin²θ + cos²θ = ___."],
        ["hypotenuse", "1/2", "1"],
    )


def ch09():
    h = 30 / math.sqrt(3)
    assert abs(h - 10 * math.sqrt(3)) < 1e-9
    mcq = bank([
        ("The angle of elevation is measured", ["above the horizontal", "below the horizontal", "from the vertical only", "along the ground only"], 0, "Definition."),
        ("The angle of depression is measured", ["below the horizontal", "above the horizontal", "from the zenith only", "along a wall only"], 0, "Definition."),
        ("The line of sight is", ["the line from the eye to the object", "always vertical", "always the ground", "a circle"], 0, "Definition."),
        ("If the angle of elevation is θ and the horizontal distance is d, the height is", ["d tan θ", "d sin θ only always", "d + θ", "d / θ"], 0, "tan θ = height/distance."),
        ("CBSE 2026-27 height problems use angles", ["30°, 45° and 60°", "any angle", "only 90°", "only 10°"], 0, "Syllabus limit."),
        ("Those problems use at most", ["two right triangles", "five triangles", "no triangle", "a circle only"], 0, "Syllabus limit."),
        ("A tower is 20 m from an observer and the elevation is 45°. The height is", ["20 m", "10 m", "40 m", "20√3 m"], 0, "tan 45° = 1."),
        ("A tower is 30 m away and the elevation is 30°. The height is", ["10√3 m", "30 m", "30√3 m", "10 m"], 0, "30 × tan 30° = 30/√3 = 10√3."),
        ("A tower is 10 m away and the elevation is 60°. The height is", ["10√3 m", "10 m", "10/√3 m", "20 m"], 0, "10 × √3."),
        ("tan 45° equals", ["1", "0", "√3", "1/√3"], 0, "Standard value."),
        ("tan 30° equals", ["1/√3", "√3", "1", "0"], 0, "Standard value."),
        ("tan 60° equals", ["√3", "1/√3", "1", "0"], 0, "Standard value."),
        ("Units in a height problem must be", ["consistent", "mixed freely", "ignored", "always kilometres"], 0, "Convert before calculating."),
        ("If a girl looks up at a top, the angle is an angle of", ["elevation", "depression", "reflection", "rotation"], 0, "Looking up."),
        ("If a boy on a tower looks down at a car, the angle is an angle of", ["depression", "elevation", "contact", "incidence only"], 0, "Looking down."),
        ("The angle of depression from a point equals the angle of", ["elevation from the other point, for the same line of sight", "the tower only", "90° always", "0° always"], 0, "Alternate angles with the horizontal."),
        ("A height cannot be", ["negative in these problems", "measured in metres", "found from tan θ", "checked"], 0, "A length is positive."),
        ("If elevation increases and distance stays the same, the height", ["increases", "decreases", "stays the same", "becomes zero"], 0, "tan θ increases from 30° to 60°."),
        ("For elevation 45°, height and horizontal distance are", ["equal", "in ratio 1:√3", "in ratio √3:1", "unrelated"], 0, "tan 45° = 1."),
        ("sin θ can be used when the known side is the", ["hypotenuse, if the opposite side is required", "adjacent side only", "angle only", "perimeter"], 0, "sin θ = opposite/hypotenuse."),
        ("A diagram should show", ["the right angle and the given angle", "only a circle", "no labels", "only the answer"], 0, "The triangle must be clear."),
        ("Two observers on the same side of a tower may need", ["two right triangles", "no triangle", "a circle", "an AP"], 0, "Each observer gives a triangle."),
        ("If the calculated height is larger than a nearby 100 m building when the data suggest a small pole, the result should be", ["checked", "accepted without checking", "doubled", "ignored forever"], 0, "Reasonableness check."),
        ("Horizontal distance is measured", ["along the level ground", "along the line of sight", "up the tower", "in degrees"], 0, "Adjacent side."),
        ("The side opposite the angle of elevation is the", ["height", "horizontal distance", "hypotenuse always", "angle itself"], 0, "In the usual tower diagram."),
        ("√3 is approximately", ["1.732", "1", "2", "0.5"], 0, "Useful check."),
        ("10√3 m is about", ["17.32 m", "10 m", "30 m", "3 m"], 0, "10 × 1.732."),
        ("If height is 20 m and elevation is 45°, the distance is", ["20 m", "10 m", "40 m", "20√3 m"], 0, "Equal sides."),
        ("A problem with angles 30° and 60° is", ["inside the CBSE 2026-27 limit", "outside the limit", "not trigonometry", "only about circles"], 0, "Allowed angles."),
        ("A problem that needs three right triangles is", ["outside the stated CBSE 2026-27 limit", "always required", "about probability", "about statistics"], 0, "At most two right triangles."),
        ("The observer's eye height is sometimes added when", ["the eye is not at ground level and the question says so", "always, even if not stated", "never", "only for circles"], 0, "Read the question."),
        ("After solving, substitute back into", ["tan θ = height/distance", "the circle area only", "an AP sum", "HCF"], 0, "Check."),
    ])
    test = [
        q("Angle of elevation is", ["above the horizontal", "below the horizontal", "always 90°", "always 0°"], 0, "Definition."),
        q("Angle of depression is", ["below the horizontal", "above the horizontal", "a length", "a volume"], 0, "Definition."),
        q("At 45°, a tower 20 m away has height", ["20 m", "10 m", "40 m", "5 m"], 0, "tan 45° = 1."),
        q("At 30°, a tower 30 m away has height", ["10√3 m", "30 m", "10 m", "30√3 m"], 0, "10√3 m."),
        q("At 60°, a tower 10 m away has height", ["10√3 m", "10 m", "5 m", "20 m"], 0, "10√3 m."),
        q("CBSE angles in this chapter are", ["30°, 45°, 60°", "any angle", "only 90°", "only 15°"], 0, "Syllabus."),
        q("Maximum right triangles in these problems", ["2", "5", "0", "10"], 0, "Syllabus."),
        q("tan 45° =", ["1", "0", "√3", "2"], 0, "Standard."),
        q("Looking up uses angle of", ["elevation", "depression", "contact", "rotation"], 0, "Definition."),
        q("Units should be", ["consistent", "mixed", "ignored", "only km"], 0, "Measurement."),
    ]
    examples = [
        {"id": "HD-SE-1", "q": "The angle of elevation of the top of a tower is 45° from a point 20 m from its foot. Find the height.",
         "steps": ["tan 45° = height / 20.", "tan 45° = 1.", "Height = 20 m."],
         "aligned": [r"\tan 45^{\circ}=\frac{h}{20}", r"h=20\,\mathrm{m}"],
         "answer": "20 m", "check": {"type": "elevation", "distance": 20, "angle": 45, "height": 20}},
        {"id": "HD-SE-2", "q": "The angle of elevation of a tower is 30° from a point 30 m away. Find the height.",
         "steps": ["tan 30° = height / 30.", "1/√3 = height / 30.", "Height = 30/√3 = 10√3 m."],
         "aligned": [r"\tan 30^{\circ}=\frac{h}{30}", r"h=\frac{30}{\sqrt{3}}=10\sqrt{3}\,\mathrm{m}"],
         "answer": "10√3 m", "check": {"type": "elevation", "distance": 30, "angle": 30, "height": 10 * math.sqrt(3)}},
        {"id": "HD-SE-3", "q": "A tower is 10 m from an observer and the angle of elevation is 60°. Find the height.",
         "steps": ["tan 60° = height / 10.", "√3 = height / 10.", "Height = 10√3 m."],
         "aligned": [r"h=10\tan 60^{\circ}=10\sqrt{3}\,\mathrm{m}"],
         "answer": "10√3 m", "check": {"type": "elevation", "distance": 10, "angle": 60, "height": 10 * math.sqrt(3)}},
    ]
    learn = """<p>The line of sight joins the eye to the object. The angle of elevation is measured above the horizontal. The angle of depression is measured below the horizontal.</p>
<div class='formula'>\\[\\tan\\theta=\\frac{\\text{height}}{\\text{horizontal distance}}\\]</div>
<p>CBSE 2026-27 limits these problems to at most two right triangles and to the angles \\(30^{\\circ}\\), \\(45^{\\circ}\\) and \\(60^{\\circ}\\). Keep units consistent and check that the height is reasonable. The tower model uses those three angles.</p>"""
    chapter(
        {"id": "C10-MATH-CH09", "class": 10, "subject": "Mathematics", "title": "Some Applications of Trigonometry",
         "ncert_book": "Mathematics — Textbook for Class X", "ncert_chapter_no": 9,
         "objectives": ["Draw a height-and-distance diagram.", "Distinguish elevation and depression.", "Solve problems with the allowed angles."],
         "prerequisites": ["Trigonometric ratios.", "Standard values of tan 30°, tan 45° and tan 60°."],
         "definitions": [{"term": "Angle of elevation", "meaning": "The angle above the horizontal through which the line of sight rises."}, {"term": "Angle of depression", "meaning": "The angle below the horizontal through which the line of sight falls."}],
         "applications": ["The height of a tower can be found from a measured distance and an angle of elevation."],
         "activity": {"title": "Change the angle", "steps": ["Open the heights model.", "Set 45° and 20 m.", "Check that the height is 20 m."]},
         "knowledge_check": [{"q": "A tower is 20 m away and the elevation is 45°. What is the height?", "a": "20 m"}]},
        learn,
        [{"name": "Elevation", "expr": "tan θ = height/distance", "latex": r"\tan\theta=\frac{\mathrm{height}}{\mathrm{horizontal\ distance}}"}],
        examples,
        [{"id": "HD1", "type": "elevation", "distance": 40, "angle": 45, "height": 40},
         {"id": "HD2", "type": "elevation", "distance": 60, "angle": 30, "height": 20 * math.sqrt(3)}],
        mcq, test,
        [{"title": "Draw the triangle", "body": "Mark the right angle, the given angle and the known side."},
         {"title": "Choose tan θ", "body": "Height and horizontal distance are opposite and adjacent."},
         {"title": "Check the scope", "body": "Use only 30°, 45° or 60°, and at most two right triangles."}],
        ["Elevation is above the horizontal.", "Depression is below the horizontal.", "tan θ = height / horizontal distance."],
        ["Heights and distances use right triangles.", "The 2026-27 problems stay within two triangles and three angles."],
        "flowchart TD\n  Sight[Line of sight] --> Elev[Elevation]\n  Sight --> Dep[Depression]\n  Elev --> Tan[tan ratio]\n  Tan --> Height[Height or distance]",
        {"homework": ["Elevation 45°, distance 20 m. Find the height.", "Elevation 30°, distance 30 m. Find the height.", "Elevation 60°, distance 10 m. Find the height."],
         "extra": ["Explain why the angle of depression from a tower equals the angle of elevation from the ground point."]},
        ["Angle of elevation is measured ___ the horizontal.", "At 45°, height and distance are ___.", "A tower 20 m away at elevation 45° has height ___ m."],
        ["above", "equal", "20"],
    )


def ch10():
    assert abs(math.sqrt(13**2 - 5**2) - 12) < 1e-9
    mcq = bank([
        ("A tangent intersects a circle at", ["exactly one point", "two points", "three points", "no point"], 0, "Definition."),
        ("A secant intersects a circle at", ["two points", "exactly one point", "no point", "the centre only"], 0, "Definition."),
        ("The point where a tangent touches the circle is the", ["point of contact", "centre", "focus", "origin"], 0, "Definition."),
        ("A tangent is perpendicular to the radius at the", ["point of contact", "centre only", "far side only", "origin"], 0, "Tangent-radius theorem."),
        ("The angle between a radius and the tangent at the point of contact is", ["90°", "45°", "60°", "0°"], 0, "Perpendicular."),
        ("Two tangents from an external point are", ["equal", "unequal always", "parallel always", "diameters"], 0, "Tangent lengths are equal."),
        ("If OP = 13 cm and radius = 5 cm, the tangent length is", ["12 cm", "8 cm", "18 cm", "5 cm"], 0, "√(169 − 25) = 12."),
        ("The formula for tangent length is", ["√(OP² − r²)", "OP + r", "OP − r", "OP × r"], 0, "Right triangle."),
        ("A line through the centre that meets the circle at two points is a", ["secant, and the chord is a diameter", "tangent", "radius only", "point"], 0, "Two intersections."),
        ("From a point inside a circle, the number of tangents is", ["0", "1", "2", "infinite"], 0, "Tangents are drawn from an external point."),
        ("From a point on the circle, the number of tangents is", ["1", "2", "0", "3"], 0, "One tangent at that point."),
        ("From an external point, the number of tangents is", ["2", "1", "0", "4"], 0, "Two tangents."),
        ("If two tangents PA and PB touch at A and B, then triangle OAP is", ["right-angled at A", "equilateral always", "a straight line", "not a triangle"], 0, "Radius perpendicular to tangent."),
        ("In that figure, OP bisects", ["angle APB", "the circle", "nothing", "only the radius"], 0, "The two right triangles are congruent."),
        ("CBSE 2026-27 asks for a proof that a tangent is", ["perpendicular to the radius at the point of contact", "parallel to every radius", "equal to the diameter", "a chord"], 0, "Required proof."),
        ("It also asks for a proof that two tangents from an external point are", ["equal", "perpendicular", "parallel", "unequal"], 0, "Required proof."),
        ("If PA = 12 cm and radius = 5 cm, OP is", ["13 cm", "7 cm", "17 cm", "12 cm"], 0, "√(144 + 25) = 13."),
        ("A tangent is a special case of a line that meets the circle", ["once", "twice", "never", "at the centre"], 0, "One point."),
        ("The centre lies", ["inside the circle", "on every tangent", "outside always", "on a secant only"], 0, "Definition of centre."),
        ("OA is perpendicular to the tangent at A. OA is a", ["radius", "tangent", "secant", "chord always"], 0, "From centre to contact point."),
        ("If PA and PB are tangents and angle APB = 60°, then angle AOB is", ["120°", "60°", "90°", "30°"], 0, "Quadrilateral OAPB has angles 90°, 90° and 60°, so the remaining angle is 120°."),
        ("The lengths PA and PB are equal because the triangles", ["OAP and OBP are congruent", "are not related", "have different radii", "are not right-angled"], 0, "RHS congruence."),
        ("A chord joins", ["two points on the circle", "the centre to a tangent only", "two centres", "nothing"], 0, "Definition."),
        ("The longest chord is the", ["diameter", "radius", "tangent", "arc"], 0, "Diameter."),
        ("If a tangent is drawn at the end of a diameter, it is perpendicular to the", ["diameter", "another tangent only", "chord of length zero", "centre itself"], 0, "Radius is along the diameter."),
        ("OP² = r² + PA² comes from", ["Pythagoras theorem", "BPT only", "an AP", "probability"], 0, "Right triangle OAP."),
        ("If OP = r, the point P is", ["on the circle", "outside", "the centre", "not defined"], 0, "Distance equals radius."),
        ("If OP < r, P is", ["inside the circle", "outside", "on the circle", "a tangent point only"], 0, "Inside."),
        ("Equal tangents PA and PB make triangle PAB", ["isosceles", "never a triangle", "right-angled at P always", "a straight line"], 0, "PA = PB."),
        ("The point of contact is the only common point of the", ["tangent and the circle", "two secants", "two centres", "two diameters"], 0, "Definition."),
        ("A secant can become a tangent if the two intersection points", ["come together", "move to the centre", "disappear and never meet", "form a triangle"], 0, "Limiting idea, stated carefully."),
        ("Tangent length 12 cm, radius 5 cm, OP equals", ["13 cm", "12 cm", "5 cm", "7 cm"], 0, "5-12-13."),
    ])
    test = [
        q("A tangent meets a circle at", ["one point", "two points", "three points", "no point"], 0, "Definition."),
        q("A secant meets a circle at", ["two points", "one point", "no point", "the centre only"], 0, "Definition."),
        q("Radius and tangent at contact are", ["perpendicular", "parallel", "equal", "unrelated"], 0, "Theorem."),
        q("Tangents from an external point are", ["equal", "unequal", "parallel", "diameters"], 0, "Theorem."),
        q("OP = 13, r = 5, tangent =", ["12", "8", "18", "5"], 0, "12."),
        q("Tangents from an external point:", ["2", "1", "0", "4"], 0, "Two."),
        q("Tangents from an interior point:", ["0", "2", "1", "3"], 0, "None."),
        q("Angle between radius and tangent is", ["90°", "45°", "60°", "30°"], 0, "Perpendicular."),
        q("PA = 12, r = 5, OP =", ["13", "7", "17", "12"], 0, "13."),
        q("Tangent length formula", ["√(OP² − r²)", "OP + r", "r − OP", "OP × r"], 0, "Pythagoras."),
    ]
    examples = [
        {"id": "CI-SE-1", "q": "The radius of a circle is 5 cm and OP is 13 cm, where P is outside the circle. Find the tangent length from P.",
         "steps": ["The radius is perpendicular to the tangent.", "PA = √(OP² − r²) = √(169 − 25) = √144.", "PA = 12 cm."],
         "aligned": [r"PA=\sqrt{OP^{2}-r^{2}}", r"PA=\sqrt{169-25}=12\,\mathrm{cm}"],
         "answer": "12 cm", "check": {"type": "tangent_length", "op": 13, "r": 5, "length": 12}},
        {"id": "CI-SE-2", "q": "A tangent from P is 12 cm and the radius is 5 cm. Find OP.",
         "steps": ["OP² = r² + PA² = 25 + 144 = 169.", "OP = 13 cm."],
         "aligned": [r"OP=\sqrt{5^{2}+12^{2}}=13\,\mathrm{cm}"],
         "answer": "13 cm", "check": {"type": "tangent_length", "op": 13, "r": 5, "length": 12}},
        {"id": "CI-SE-3", "q": "Two tangents PA and PB are drawn from P. If PA = 9 cm, what is PB?",
         "steps": ["Tangents from an external point are equal.", "PB = PA = 9 cm."],
         "aligned": [r"PA=PB=9\,\mathrm{cm}"],
         "answer": "9 cm", "check": {"type": "equal_tangents", "pa": 9, "pb": 9}},
    ]
    learn = """<p>A tangent meets a circle at exactly one point. A secant meets it at two points. The radius is perpendicular to the tangent at the point of contact.</p>
<div class='formula'>\\[OT \\perp \\text{tangent at } T\\]</div>
<p>Two tangents from an external point are equal. In the right triangle formed by the centre, the external point and the point of contact,</p>
<div class='formula'>\\[OP^{2}=r^{2}+PA^{2}\\]</div>
<p>CBSE 2026-27 requires proofs of the tangent-radius theorem and of the equal-tangent theorem. The explorer lets you drag the external point and compare the two tangent lengths.</p>"""
    chapter(
        {"id": "C10-MATH-CH10", "class": 10, "subject": "Mathematics", "title": "Circles",
         "ncert_book": "Mathematics — Textbook for Class X", "ncert_chapter_no": 10,
         "objectives": ["Distinguish tangent and secant.", "Use the tangent-radius theorem.", "Use equal tangents from an external point."],
         "prerequisites": ["Radius, chord and diameter.", "Pythagoras theorem.", "Congruent triangles."],
         "definitions": [{"term": "Tangent", "meaning": "A line that intersects a circle at exactly one point."}, {"term": "Secant", "meaning": "A line that intersects a circle at two points."}, {"term": "Point of contact", "meaning": "The point where a tangent touches the circle."}],
         "applications": ["A belt leaving a pulley follows a tangent direction."],
         "activity": {"title": "Drag the external point", "steps": ["Open the tangent explorer.", "Drag P.", "Check that PA and PB stay equal."]},
         "knowledge_check": [{"q": "If OP = 13 cm and r = 5 cm, what is the tangent length?", "a": "12 cm"}]},
        learn,
        [{"name": "Tangent and radius", "expr": "OT perpendicular to tangent", "latex": r"OT \perp \text{tangent at }T"},
         {"name": "Tangent length", "expr": "PA = √(OP² − r²)", "latex": r"PA=\sqrt{OP^{2}-r^{2}}"}],
        examples,
        [{"id": "CI1", "type": "tangent_length", "op": 17, "r": 8, "length": 15},
         {"id": "CI2", "type": "equal_tangents", "pa": 7, "pb": 7}],
        mcq, test,
        [{"title": "Count the intersections", "body": "One intersection means a tangent. Two means a secant."},
         {"title": "Draw the radius", "body": "The radius to the point of contact is perpendicular to the tangent."},
         {"title": "Use Pythagoras", "body": "OP, the radius and the tangent form a right triangle."}],
        ["A tangent touches the circle at one point.", "The radius is perpendicular to the tangent at the point of contact.", "Tangents from an external point are equal."],
        ["Tangent problems use a right triangle with the radius.", "Equal tangents give equal lengths."],
        "flowchart TD\n  Line[Line and circle] --> Tan[Tangent]\n  Line --> Sec[Secant]\n  Tan --> Perp[Radius perpendicular]\n  Tan --> Equal[Equal tangents]",
        {"homework": ["r = 5 cm, OP = 13 cm. Find the tangent length.", "Tangent = 12 cm, r = 5 cm. Find OP.", "PA = 9 cm. Find PB."],
         "extra": ["Explain why the angle between radius and tangent is 90°."]},
        ["A tangent meets a circle at ___ point.", "The radius is ___ to the tangent at the point of contact.", "If OP = 13 and r = 5, the tangent length is ___."],
        ["one", "perpendicular", "12"],
    )


if __name__ == "__main__":
    ch08(); ch09(); ch10()
