#!/usr/bin/env python3
"""Write Class 10 Mathematics chapters 11-14."""
import math
from build_batch4 import PI, bank, chapter, q


def ch11():
    # r=7, theta=90, pi=22/7: arc=11, sector=38.5, segment=14
    assert abs((90 / 360) * 2 * PI * 7 - 11) < 1e-9
    assert abs((90 / 360) * PI * 49 - 38.5) < 1e-9
    mcq = bank([
        ("A sector is the region between", ["two radii and the arc", "a chord and an arc only", "two tangents", "two diameters only"], 0, "Definition."),
        ("A segment is the region between", ["a chord and the corresponding arc", "two radii only", "two tangents", "the centre and a point"], 0, "Definition."),
        ("Arc length is", ["(θ/360°) × 2πr", "πr²", "2πr", "θr"], 0, "Fraction of the circumference."),
        ("Sector area is", ["(θ/360°) × πr²", "2πr", "(θ/360°) × 2πr", "πr"], 0, "Fraction of the circle area."),
        ("For a minor segment, area equals", ["sector area − triangle area", "sector area + triangle area", "πr²", "2πr"], 0, "θ < 180°."),
        ("CBSE 2026-27 segment problems use central angles", ["60°, 90° and 120°", "any angle", "only 180°", "only 45°"], 0, "Syllabus limit."),
        ("For r = 7 cm and θ = 90°, using π = 22/7, the arc length is", ["11 cm", "22 cm", "7 cm", "44 cm"], 0, "(1/4) × 2 × 22/7 × 7 = 11."),
        ("For the same sector, the area is", ["38.5 cm²", "77 cm²", "11 cm²", "154 cm²"], 0, "(1/4) × 22/7 × 49 = 38.5."),
        ("The triangle area for that 90° sector is", ["24.5 cm²", "38.5 cm²", "49 cm²", "7 cm²"], 0, "(1/2) × 7 × 7 = 24.5."),
        ("The minor segment area is", ["14 cm²", "38.5 cm²", "24.5 cm²", "11 cm²"], 0, "38.5 − 24.5 = 14."),
        ("The circumference of a circle is", ["2πr", "πr²", "πr", "2r"], 0, "Standard."),
        ("The area of a circle is", ["πr²", "2πr", "πd", "r²"], 0, "Standard."),
        ("A full circle has central angle", ["360°", "180°", "90°", "100°"], 0, "One full turn."),
        ("A semicircle has central angle", ["180°", "90°", "360°", "60°"], 0, "Half turn."),
        ("If θ doubles and r stays the same, sector area", ["doubles", "halves", "stays the same", "becomes zero"], 0, "Sector area is proportional to θ."),
        ("If r doubles and θ stays the same, sector area becomes", ["4 times", "2 times", "the same", "half"], 0, "Area depends on r²."),
        ("Perimeter of a sector is", ["2r + arc length", "arc length only", "πr²", "2πr"], 0, "Two radii plus the arc."),
        ("For r = 7 cm and θ = 60°, arc length with π = 22/7 is", ["22/3 cm", "11 cm", "44 cm", "7 cm"], 0, "(60/360) × 44 = 22/3."),
        ("Minor segment means the central angle is", ["less than 180°", "more than 180°", "exactly 360°", "0°"], 0, "Minor arc."),
        ("Major segment means the central angle is", ["more than 180°", "less than 90°", "exactly 60°", "0°"], 0, "Major arc."),
        ("Area of a quadrant of radius 7 cm, π = 22/7, is", ["38.5 cm²", "154 cm²", "77 cm²", "11 cm²"], 0, "Quarter of 154."),
        ("Area of a circle of radius 7 cm is", ["154 cm²", "44 cm²", "22 cm²", "49 cm²"], 0, "22/7 × 49 = 154."),
        ("Units of area are", ["square units", "linear units", "cubic units", "degrees"], 0, "Area."),
        ("Units of arc length are", ["linear units", "square units", "cubic units", "degrees only"], 0, "Length."),
        ("A composite figure is found by", ["adding or subtracting areas of simpler figures", "adding angles only", "using HCF", "using probability"], 0, "Mensuration method."),
        ("The angle in the sector formula must be in", ["degrees, matching 360°", "radians only in this chapter", "metres", "square centimetres"], 0, "The formula uses 360°."),
        ("sin 90° =", ["1", "0", "1/2", "√3/2"], 0, "Used in the segment formula."),
        ("sin 60° =", ["√3/2", "1/2", "1", "0"], 0, "Used for a 60° segment."),
        ("sin 120° =", ["√3/2", "1/2", "−1", "0"], 0, "sin 120° = sin 60°."),
        ("For θ = 90°, (1/2)r² sin θ equals", ["(1/2)r²", "r²", "0", "2r"], 0, "sin 90° = 1."),
        ("If the chord is a diameter, the segment is a", ["semicircle", "quadrant", "tangent", "point"], 0, "Central angle 180°."),
        ("π is taken as 22/7 when the radius is a multiple of", ["7", "3", "5", "11"], 0, "The 7 cancels."),
    ])
    test = [
        q("Arc length formula", ["(θ/360)×2πr", "πr²", "2r", "θr"], 0, "Standard."),
        q("Sector area formula", ["(θ/360)×πr²", "2πr", "πr", "θr"], 0, "Standard."),
        q("r = 7, θ = 90°, arc length", ["11 cm", "22 cm", "7 cm", "44 cm"], 0, "11 cm."),
        q("That sector area", ["38.5 cm²", "154 cm²", "11 cm²", "77 cm²"], 0, "38.5."),
        q("That minor segment area", ["14 cm²", "38.5 cm²", "24.5 cm²", "7 cm²"], 0, "14."),
        q("Segment angles in CBSE 2026-27", ["60, 90, 120", "any", "only 45", "only 180"], 0, "Syllabus."),
        q("Circle area", ["πr²", "2πr", "2r", "πr"], 0, "Standard."),
        q("Sector perimeter", ["2r + arc", "arc only", "πr²", "r²"], 0, "Two radii and arc."),
        q("Minor segment angle is", ["less than 180°", "more than 180°", "360°", "0°"], 0, "Definition."),
        q("Area of circle radius 7", ["154 cm²", "44", "22", "49"], 0, "154."),
    ]
    examples = [
        {"id": "AR-SE-1", "q": "Find the arc length and sector area for r = 7 cm and θ = 90°. Use π = 22/7.",
         "steps": ["Arc = (90/360) × 2 × 22/7 × 7 = 11 cm.", "Sector area = (90/360) × 22/7 × 49 = 38.5 cm²."],
         "aligned": [r"l=\frac{90}{360}\times 2\times\frac{22}{7}\times 7=11\,\mathrm{cm}", r"A=\frac{90}{360}\times\frac{22}{7}\times 49=38.5\,\mathrm{cm}^{2}"],
         "answer": "Arc 11 cm, sector area 38.5 cm²",
         "check": {"type": "sector", "r": 7, "theta": 90, "arc": 11, "area": 38.5}},
        {"id": "AR-SE-2", "q": "Find the area of the minor segment for r = 7 cm and θ = 90°. Use π = 22/7.",
         "steps": ["Sector area = 38.5 cm².", "Triangle area = (1/2) × 7 × 7 × sin 90° = 24.5 cm².", "Segment area = 38.5 − 24.5 = 14 cm²."],
         "aligned": [r"A=38.5-24.5=14\,\mathrm{cm}^{2}"],
         "answer": "14 cm²", "check": {"type": "segment", "r": 7, "theta": 90, "area": 14}},
        {"id": "AR-SE-3", "q": "Find the area of a circle of radius 7 cm. Use π = 22/7.",
         "steps": ["Area = πr² = (22/7) × 49 = 154 cm²."],
         "aligned": [r"\pi r^{2}=\frac{22}{7}\times 49=154\,\mathrm{cm}^{2}"],
         "answer": "154 cm²", "check": {"type": "sector", "r": 7, "theta": 360, "arc": 44, "area": 154}},
    ]
    learn = """<p>An arc is part of the circumference. A sector is bounded by two radii and an arc. A segment is bounded by a chord and the corresponding arc.</p>
<div class='formula'>\\[\\text{arc length}=\\frac{\\theta}{360^{\\circ}}\\times 2\\pi r\\]</div>
<div class='formula'>\\[\\text{sector area}=\\frac{\\theta}{360^{\\circ}}\\times \\pi r^{2}\\]</div>
<div class='formula'>\\[\\text{segment}=\\frac{\\theta}{360^{\\circ}}\\pi r^{2}-\\frac{1}{2}r^{2}\\sin\\theta\\]</div>
<p>CBSE 2026-27 restricts segment-area problems to central angles of \\(60^{\\circ}\\), \\(90^{\\circ}\\) and \\(120^{\\circ}\\). The sector tool uses \\(\\pi=22/7\\).</p>"""
    chapter(
        {"id": "C10-MATH-CH11", "class": 10, "subject": "Mathematics", "title": "Areas Related to Circles",
         "ncert_book": "Mathematics — Textbook for Class X", "ncert_chapter_no": 11,
         "objectives": ["Find arc length and sector area.", "Find a segment area for the allowed angles.", "Combine plane areas."],
         "prerequisites": ["Circumference and area of a circle.", "Area of a triangle.", "Sine of 60°, 90° and 120°."],
         "definitions": [{"term": "Sector", "meaning": "The region between two radii and the arc joining their ends."}, {"term": "Segment", "meaning": "The region between a chord and the corresponding arc."}],
         "applications": ["A slice of a circular pizza is a sector.", "The area between a chord and the rim is a segment."],
         "activity": {"title": "Set 90 degrees", "steps": ["Open the sector tool.", "Set r = 7 and θ = 90°.", "Check arc 11 and segment area 14."]},
         "knowledge_check": [{"q": "For r = 7 cm and θ = 90°, what is the arc length?", "a": "11 cm"}]},
        learn,
        [{"name": "Arc length", "expr": "(θ/360)×2πr", "latex": r"l=\frac{\theta}{360^{\circ}}\times 2\pi r"},
         {"name": "Sector area", "expr": "(θ/360)×πr²", "latex": r"A=\frac{\theta}{360^{\circ}}\times\pi r^{2}"},
         {"name": "Segment area", "expr": "sector − triangle", "latex": r"A=\frac{\theta}{360^{\circ}}\pi r^{2}-\frac{1}{2}r^{2}\sin\theta"}],
        examples,
        [{"id": "AR1", "type": "sector", "r": 7, "theta": 60, "arc": 22/3, "area": 77/3},
         {"id": "AR2", "type": "segment", "r": 7, "theta": 90, "area": 14}],
        mcq, test,
        [{"title": "Take the fraction of the circle", "body": "The fraction is θ/360."},
         {"title": "Separate length and area", "body": "Arc length uses 2πr. Sector area uses πr²."},
         {"title": "Subtract the triangle", "body": "A minor segment is the sector minus the triangular part."}],
        ["Arc length is a fraction of the circumference.", "Sector area is a fraction of the circle.", "A minor segment is sector area minus triangle area."],
        ["Sectors and segments are parts of a circle.", "Segment problems in this syllabus use 60°, 90° and 120°."],
        "flowchart TD\n  Circle[Circle] --> Arc[Arc]\n  Circle --> Sector[Sector]\n  Sector --> Segment[Segment]\n  Segment --> Combo[Combined area]",
        {"homework": ["r = 7 cm, θ = 90°. Find the arc length.", "Find the sector area.", "Find the minor segment area."],
         "extra": ["Find the arc length for r = 7 cm and θ = 60°."]},
        ["Arc length = (θ/360) × ___.", "For r = 7 cm and θ = 90°, arc length = ___ cm.", "The minor segment area in that case is ___ cm²."],
        ["2πr", "11", "14"],
    )


def ch12():
    vol = PI * 49 * 10 + (2 / 3) * PI * 343
    surface = 2 * PI * 7 * 10 + 2 * PI * 49 + PI * 49
    assert abs(surface - 902) < 1e-6
    mcq = bank([
        ("Volume of a cylinder is", ["πr²h", "2πrh", "πr²", "(1/3)πr²h"], 0, "Base area times height."),
        ("Curved surface area of a cylinder is", ["2πrh", "πr²h", "2πr²", "πrl"], 0, "Standard."),
        ("Volume of a cone is", ["(1/3)πr²h", "πr²h", "2πrh", "(2/3)πr³"], 0, "One third of the cylinder."),
        ("Volume of a sphere is", ["(4/3)πr³", "(2/3)πr³", "4πr²", "πr²h"], 0, "Standard."),
        ("Volume of a hemisphere is", ["(2/3)πr³", "(4/3)πr³", "2πr²", "πr³"], 0, "Half the sphere."),
        ("Curved surface of a hemisphere is", ["2πr²", "3πr²", "4πr²", "πr²"], 0, "Standard."),
        ("Total surface of a hemisphere is", ["3πr²", "2πr²", "4πr²", "πr²"], 0, "Curved plus the flat circle."),
        ("Volume of a combined solid is", ["the sum of the component volumes", "the difference of areas", "always πr²", "the HCF of the radii"], 0, "Volumes add."),
        ("Joined faces are", ["left out of the exposed surface", "counted twice", "always the answer", "volumes"], 0, "They are hidden."),
        ("1 m³ equals", ["1000 L", "100 L", "10 L", "1 L"], 0, "Capacity conversion."),
        ("1 L equals", ["1000 cm³", "100 cm³", "1 cm³", "10 cm³"], 0, "Capacity conversion."),
        ("CBSE 2026-27 combinations use any two of", ["cuboid, sphere, hemisphere, cylinder and cone", "only cubes", "only prisms of any kind", "only circles"], 0, "Syllabus."),
        ("Cylinder r = 7 cm, h = 10 cm, volume with π = 22/7 is", ["1540 cm³", "440 cm³", "154 cm³", "770 cm³"], 0, "22/7 × 49 × 10 = 1540."),
        ("Cone r = 7 cm, h = 24 cm, volume is", ["1232 cm³", "3696 cm³", "1540 cm³", "616 cm³"], 0, "(1/3) × 22/7 × 49 × 24 = 1232."),
        ("A cylinder r = 7 cm, h = 10 cm with a hemisphere on top has exposed surface", ["902 cm²", "1540 cm²", "440 cm²", "308 cm²"], 0, "440 + 308 + 154 = 902."),
        ("The volume of that combined solid is", ["6776/3 cm³", "1540 cm³", "902 cm³", "2156 cm³"], 0, "1540 + 2156/3 = 6776/3."),
        ("CSA of that cylinder is", ["440 cm²", "154 cm²", "308 cm²", "902 cm²"], 0, "2 × 22/7 × 7 × 10 = 440."),
        ("Curved surface of a hemisphere of radius 7 cm is", ["308 cm²", "154 cm²", "616 cm²", "440 cm²"], 0, "2 × 22/7 × 49 = 308."),
        ("Capacity is", ["the volume a container can hold", "the outer paint area", "the radius", "the height only"], 0, "Definition."),
        ("Surface area is measured in", ["square units", "cubic units", "litres only", "degrees"], 0, "Area."),
        ("Volume is measured in", ["cubic units", "square units", "metres only", "degrees"], 0, "Volume."),
        ("A cuboid volume is", ["length × breadth × height", "2(lb + bh + hl)", "πr²h", "4πr²"], 0, "Standard."),
        ("When a cone is placed on a cylinder of the same radius, the joined circles are", ["not part of the exposed surface", "counted twice", "the volume", "tangents"], 0, "Hidden faces."),
        ("Slant height of a cone is", ["√(r² + h²)", "r + h", "r h", "2r"], 0, "Pythagoras."),
        ("CSA of a cone is", ["πrl", "πr²h", "2πrh", "(1/3)πr²h"], 0, "Standard."),
        ("Sphere surface area is", ["4πr²", "2πr²", "πr²", "(4/3)πr³"], 0, "Standard."),
        ("If dimensions are in cm, volume is in", ["cm³", "cm²", "cm", "litres only"], 0, "Cubic units."),
        ("A vessel question usually asks for", ["capacity or volume", "only an angle", "HCF", "probability"], 0, "Mensuration."),
        ("Paint on the outside of a solid uses", ["exposed surface area", "volume", "capacity only", "mass only"], 0, "Surface."),
        ("Two hemispheres joined on their flat faces make a", ["sphere", "cylinder", "cone", "cube"], 0, "The flat faces disappear."),
        ("The radius must be the same when a hemisphere sits exactly on a cylinder", ["if the question says the hemisphere covers the top", "never", "only for cubes", "only in statistics"], 0, "Matching bases."),
        ("After finding a volume in cm³, litres are found by", ["dividing by 1000", "multiplying by 1000", "adding 1000", "squaring"], 0, "1000 cm³ = 1 L."),
    ])
    test = [
        q("Cylinder volume", ["πr²h", "2πrh", "(1/3)πr²h", "4πr²"], 0, "Standard."),
        q("Cone volume", ["(1/3)πr²h", "πr²h", "2πrh", "πrl"], 0, "Standard."),
        q("Hemisphere volume", ["(2/3)πr³", "(4/3)πr³", "2πr²", "πr³"], 0, "Standard."),
        q("1 m³ =", ["1000 L", "100 L", "10 L", "1 L"], 0, "Conversion."),
        q("Cylinder r=7, h=10, volume", ["1540 cm³", "440", "154", "770"], 0, "1540."),
        q("Cone r=7, h=24, volume", ["1232 cm³", "3696", "1540", "616"], 0, "1232."),
        q("Combined exposed surface of the worked solid", ["902 cm²", "1540", "440", "308"], 0, "902."),
        q("Joined faces are", ["excluded from exposed area", "counted twice", "volumes", "angles"], 0, "Hidden."),
        q("1 L =", ["1000 cm³", "100 cm³", "10 cm³", "1 cm³"], 0, "Conversion."),
        q("Hemisphere curved surface", ["2πr²", "3πr²", "4πr²", "πr²"], 0, "Standard."),
    ]
    examples = [
        {"id": "SV-SE-1", "q": "Find the volume of a cylinder of radius 7 cm and height 10 cm. Use π = 22/7.",
         "steps": ["V = πr²h = (22/7) × 49 × 10.", "V = 1540 cm³."],
         "aligned": [r"V=\pi r^{2}h=\frac{22}{7}\times 49\times 10=1540\,\mathrm{cm}^{3}"],
         "answer": "1540 cm³", "check": {"type": "cylinder_volume", "r": 7, "h": 10, "volume": 1540}},
        {"id": "SV-SE-2", "q": "A cylinder of radius 7 cm and height 10 cm has a hemisphere of the same radius on top. Find the exposed surface area. Use π = 22/7.",
         "steps": ["CSA of cylinder = 2πrh = 440 cm².", "Curved surface of hemisphere = 2πr² = 308 cm².", "Base of cylinder = πr² = 154 cm².", "Exposed area = 440 + 308 + 154 = 902 cm²."],
         "aligned": [r"2\pi rh=440", r"2\pi r^{2}=308", r"\pi r^{2}=154", r"440+308+154=902\,\mathrm{cm}^{2}"],
         "answer": "902 cm²", "check": {"type": "cyl_hemi_surface", "r": 7, "h": 10, "area": 902}},
        {"id": "SV-SE-3", "q": "Find the volume of the same combined solid. Use π = 22/7.",
         "steps": ["Cylinder volume = 1540 cm³.", "Hemisphere volume = (2/3)πr³ = 2156/3 cm³.", "Total = 1540 + 2156/3 = 6776/3 cm³."],
         "aligned": [r"V=1540+\frac{2156}{3}=\frac{6776}{3}\,\mathrm{cm}^{3}"],
         "answer": "6776/3 cm³", "check": {"type": "cyl_hemi_volume", "r": 7, "h": 10, "volume": 6776 / 3}},
    ]
    learn = """<p>A combined solid is made by joining simpler solids. Its volume is the sum of the component volumes. Its exposed surface leaves out the faces that are joined and hidden.</p>
<div class='formula'>\\[V_{\\text{cylinder}}=\\pi r^{2}h\\]</div>
<div class='formula'>\\[V_{\\text{cone}}=\\frac{1}{3}\\pi r^{2}h\\]</div>
<div class='formula'>\\[V_{\\text{hemisphere}}=\\frac{2}{3}\\pi r^{3}\\]</div>
<div class='formula'>\\[1\\,\\mathrm{m}^{3}=1000\\,\\mathrm{L}\\]</div>
<div class='formula'>\\[1\\,\\mathrm{L}=1000\\,\\mathrm{cm}^{3}\\]</div>
<p>CBSE 2026-27 covers combinations of any two of a cuboid, sphere, hemisphere, right circular cylinder and right circular cone. The solid model joins a cylinder and a hemisphere.</p>"""
    chapter(
        {"id": "C10-MATH-CH12", "class": 10, "subject": "Mathematics", "title": "Surface Areas and Volumes",
         "ncert_book": "Mathematics — Textbook for Class X", "ncert_chapter_no": 12,
         "objectives": ["Identify the component solids.", "Find exposed surface area.", "Find volume and capacity."],
         "prerequisites": ["Surface area and volume of a cylinder, cone, sphere and hemisphere.", "Unit conversion."],
         "definitions": [{"term": "Combined solid", "meaning": "An object formed by joining two or more basic solids."}, {"term": "Capacity", "meaning": "The volume a container can hold."}],
         "applications": ["A capsule or a circus tent can be modelled as a cylinder joined to a hemisphere or a cone."],
         "activity": {"title": "Change the radius", "steps": ["Open the combined-solid model.", "Set r = 7 cm and h = 10 cm.", "Check that the exposed surface is 902 cm²."]},
         "knowledge_check": [{"q": "What is the volume of a cylinder with r = 7 cm and h = 10 cm?", "a": "1540 cm³"}]},
        learn,
        [{"name": "Cylinder volume", "expr": "πr²h", "latex": r"V=\pi r^{2}h"},
         {"name": "Cone volume", "expr": "(1/3)πr²h", "latex": r"V=\frac{1}{3}\pi r^{2}h"},
         {"name": "Hemisphere volume", "expr": "(2/3)πr³", "latex": r"V=\frac{2}{3}\pi r^{3}"}],
        examples,
        [{"id": "SV1", "type": "cylinder_volume", "r": 7, "h": 14, "volume": 2156},
         {"id": "SV2", "type": "cyl_hemi_surface", "r": 7, "h": 10, "area": 902}],
        mcq, test,
        [{"title": "Name the two solids", "body": "The syllabus combinations use two of the listed solids."},
         {"title": "Add the volumes", "body": "Volume is not lost when solids are joined."},
         {"title": "Drop the hidden faces", "body": "Exposed area does not include the joined surfaces."}],
        ["Volume of a combination is the sum of the volumes.", "Exposed area leaves out joined faces.", "1 m³ = 1000 L."],
        ["Combined solids use the formulae of the separate solids.", "Surface and volume answer different questions."],
        "flowchart TD\n  Combo[Combined solid] --> Vol[Sum of volumes]\n  Combo --> Surf[Exposed surfaces]\n  Vol --> Cap[Capacity]",
        {"homework": ["Find the volume of a cylinder with r = 7 cm and h = 10 cm.", "Find the exposed surface of that cylinder with a hemisphere on top.", "Convert 1540 cm³ into litres."],
         "extra": ["Find the volume of a cone with r = 7 cm and h = 24 cm."]},
        ["Volume of a cylinder is ___.", "1 L = ___ cm³.", "Cylinder r = 7 cm, h = 10 cm has volume ___ cm³."],
        ["πr²h", "1000", "1540"],
    )


def ch13():
    freq = [5, 8, 15, 16, 6]
    marks = [5, 15, 25, 35, 45]
    n = sum(freq)
    mean = sum(f * x for f, x in zip(freq, marks)) / n
    assert n == 50 and abs(mean - 27) < 1e-9
    mcq = bank([
        ("The class mark is the", ["midpoint of the class", "frequency", "class width", "cumulative frequency"], 0, "Definition."),
        ("The modal class is the class with the", ["highest frequency", "lowest frequency", "highest class mark only", "first class"], 0, "Definition."),
        ("The median class is the class where cumulative frequency first reaches", ["n/2", "n", "0", "the mode"], 0, "Definition."),
        ("Direct mean is", ["Σfᵢxᵢ / Σfᵢ", "Σfᵢ", "Σxᵢ", "n/2"], 0, "Standard."),
        ("Assumed-mean mean is", ["a + Σfᵢdᵢ / Σfᵢ", "a + Σfᵢ", "Σdᵢ", "a − n"], 0, "dᵢ = xᵢ − a."),
        ("Step-deviation mean is", ["a + h(Σfᵢuᵢ / Σfᵢ)", "a + h", "Σuᵢ", "h/n"], 0, "uᵢ = (xᵢ − a)/h."),
        ("Mode formula is", ["l + [(f₁ − f₀)/(2f₁ − f₀ − f₂)]h", "l + n/2", "Σfx", "a + d"], 0, "Standard."),
        ("Median formula is", ["l + [(n/2 − cf)/f]h", "l + f", "n/2", "Σf"], 0, "Standard."),
        ("For the worked table, n is", ["50", "27", "15", "5"], 0, "5+8+15+16+6 = 50."),
        ("For that table, the mean is", ["27", "28", "25", "30"], 0, "1350/50 = 27."),
        ("For that table, the median is", ["28", "27", "25", "30"], 0, "20 + (25 − 13)/15 × 10 = 28."),
        ("The modal class of that table is", ["30–40", "20–30", "10–20", "40–50"], 0, "Highest frequency 16."),
        ("The median class of that table is", ["20–30", "30–40", "10–20", "0–10"], 0, "n/2 = 25, cumulative frequency reaches 28 in 20–30."),
        ("Empirical relation is", ["3 median ≈ mode + 2 mean", "mean = mode", "median = n", "mode = 2 mean"], 0, "Approximate relation."),
        ("Cumulative frequency is a", ["running total", "class mark", "mean", "mode"], 0, "Definition."),
        ("An ogive is a graph of", ["cumulative frequency", "only the mean", "probability", "a circle"], 0, "Statistics graph."),
        ("A histogram for continuous classes has", ["bars with no gaps", "separate bars with gaps always", "only a line", "only points"], 0, "Continuous classes."),
        ("Class width of 10–20 is", ["10", "20", "15", "5"], 0, "Upper minus lower."),
        ("Class mark of 10–20 is", ["15", "10", "20", "30"], 0, "Midpoint."),
        ("If every frequency is doubled, the mean", ["stays the same", "doubles", "halves", "becomes zero"], 0, "Mean depends on relative frequencies."),
        ("The assumed mean is often chosen as", ["a convenient class mark", "always zero", "the highest frequency", "n"], 0, "It simplifies arithmetic."),
        ("Step deviation divides the deviation by", ["class width h", "n", "the mean", "2"], 0, "u = (x − a)/h."),
        ("f₁ in the mode formula is the frequency of the", ["modal class", "class before", "class after", "first class"], 0, "Definition."),
        ("cf in the median formula is the cumulative frequency", ["before the median class", "of the last class", "equal to the mode", "always zero"], 0, "Definition."),
        ("Mean, median and mode are measures of", ["central tendency", "dispersion only", "probability", "area"], 0, "Statistics."),
        ("For the worked table, Σfᵢxᵢ is", ["1350", "50", "27", "28"], 0, "25+120+375+560+270 = 1350."),
        ("n/2 for that table is", ["25", "50", "27", "15"], 0, "Half of 50."),
        ("A missing frequency can be found if", ["the mean or total is given", "only the title is given", "never", "only a circle is given"], 0, "Use the mean formula."),
        ("The less-than ogive plots", ["upper class limits against cumulative frequency", "class marks only", "angles", "radii"], 0, "Standard ogive."),
        ("If classes have equal width, the modal class is still chosen by", ["highest frequency", "highest class mark", "lowest frequency", "the mean"], 0, "Definition."),
        ("The median is useful when", ["extreme values should not dominate", "only the mode is known", "data are not numbers", "n = 0"], 0, "Median is resistant to extremes."),
        ("After calculating, the mean should lie", ["inside the range of the class marks", "always above every class", "always at zero", "outside the data"], 0, "Reasonableness."),
    ])
    test = [
        q("Class mark is the", ["midpoint", "frequency", "width", "total"], 0, "Definition."),
        q("Mean =", ["Σfx/Σf", "Σf", "n/2", "mode"], 0, "Standard."),
        q("Worked table mean", ["27", "28", "50", "15"], 0, "27."),
        q("Worked table median", ["28", "27", "25", "16"], 0, "28."),
        q("Modal class", ["30–40", "20–30", "0–10", "40–50"], 0, "Frequency 16."),
        q("Median class", ["20–30", "30–40", "10–20", "0–10"], 0, "cf reaches 25."),
        q("n for the worked table", ["50", "27", "28", "16"], 0, "Sum of frequencies."),
        q("Empirical relation", ["3 median ≈ mode + 2 mean", "mean = mode", "median = n", "mode = mean"], 0, "Standard."),
        q("Ogive shows", ["cumulative frequency", "only area", "probability", "radius"], 0, "Graph."),
        q("Modal class has", ["highest frequency", "lowest frequency", "zero frequency", "the mean"], 0, "Definition."),
    ]
    examples = [
        {"id": "ST-SE-1", "q": "Find the mean of the classes 0–10, 10–20, 20–30, 30–40, 40–50 with frequencies 5, 8, 15, 16, 6.",
         "steps": ["Class marks are 5, 15, 25, 35, 45.", "Σfx = 1350 and Σf = 50.", "Mean = 1350/50 = 27."],
         "aligned": [r"\bar{x}=\frac{\sum f_i x_i}{\sum f_i}=\frac{1350}{50}=27"],
         "answer": "27", "check": {"type": "stats_mean", "freq": freq, "marks": marks, "mean": 27}},
        {"id": "ST-SE-2", "q": "Find the median of the same grouped data.",
         "steps": ["n/2 = 25.", "Cumulative frequencies are 5, 13, 28, 44, 50.", "Median class is 20–30.", "Median = 20 + (25 − 13)/15 × 10 = 28."],
         "aligned": [r"\mathrm{median}=20+\frac{25-13}{15}\times 10=28"],
         "answer": "28", "check": {"type": "stats_median", "freq": freq, "lows": [0, 10, 20, 30, 40], "h": 10, "median": 28}},
        {"id": "ST-SE-3", "q": "Find the mode of the same grouped data.",
         "steps": ["Modal class is 30–40.", "l = 30, f1 = 16, f0 = 15, f2 = 6, h = 10.", "Mode = 30 + (16 − 15)/(32 − 15 − 6) × 10 = 30 + 10/11."],
         "aligned": [r"\mathrm{mode}=30+\frac{16-15}{32-15-6}\times 10=30+\frac{10}{11}"],
         "answer": "30 + 10/11", "check": {"type": "stats_mode", "freq": freq, "lows": [0, 10, 20, 30, 40], "h": 10, "mode": 30 + 10 / 11}},
    ]
    learn = """<p>Grouped data are summarised by class marks and frequencies. The mean can be found by the direct method, the assumed-mean method or the step-deviation method.</p>
<div class='formula'>\\[\\bar{x}=\\frac{\\sum f_i x_i}{\\sum f_i}\\]</div>
<div class='formula'>\\[\\text{median}=l+\\left(\\frac{\\frac{n}{2}-cf}{f}\\right)h\\]</div>
<div class='formula'>\\[\\text{mode}=l+\\left(\\frac{f_1-f_0}{2f_1-f_0-f_2}\\right)h\\]</div>
<p>The empirical relation is \\(3\\,\\text{median} \\approx \\text{mode} + 2\\,\\text{mean}\\). A histogram shows frequencies. An ogive shows cumulative frequency. The statistics lab links the table to both graphs.</p>"""
    chapter(
        {"id": "C10-MATH-CH13", "class": 10, "subject": "Mathematics", "title": "Statistics",
         "ncert_book": "Mathematics — Textbook for Class X", "ncert_chapter_no": 13,
         "objectives": ["Find the mean of grouped data.", "Find median and mode.", "Read a cumulative frequency graph."],
         "prerequisites": ["Mean of ungrouped data.", "Class intervals."],
         "definitions": [{"term": "Class mark", "meaning": "The midpoint of a class interval."}, {"term": "Modal class", "meaning": "The class with the highest frequency."}, {"term": "Median class", "meaning": "The class in which the cumulative frequency first reaches n/2."}, {"term": "Cumulative frequency", "meaning": "The running total of frequencies."}],
         "applications": ["Grouped marks or heights can be summarised by mean, median and mode."],
         "activity": {"title": "Change a frequency", "steps": ["Open the statistics lab.", "Keep the default frequencies.", "Check that the mean is 27 and the median is 28."]},
         "knowledge_check": [{"q": "What is the mean of the worked table?", "a": "27"}]},
        learn,
        [{"name": "Mean", "expr": "Σfx/Σf", "latex": r"\bar{x}=\frac{\sum f_i x_i}{\sum f_i}"},
         {"name": "Median", "expr": "l + [(n/2 − cf)/f]h", "latex": r"\mathrm{median}=l+\left(\frac{n/2-cf}{f}\right)h"},
         {"name": "Mode", "expr": "l + [(f1−f0)/(2f1−f0−f2)]h", "latex": r"\mathrm{mode}=l+\left(\frac{f_1-f_0}{2f_1-f_0-f_2}\right)h"}],
        examples,
        [{"id": "ST1", "type": "stats_mean", "freq": freq, "marks": marks, "mean": 27},
         {"id": "ST2", "type": "stats_median", "freq": freq, "lows": [0, 10, 20, 30, 40], "h": 10, "median": 28}],
        mcq, test,
        [{"title": "Write the class marks", "body": "The class mark is the midpoint."},
         {"title": "Find the mean", "body": "Multiply each class mark by its frequency, add, and divide by n."},
         {"title": "Locate median and mode", "body": "Use cumulative frequency for the median and the highest frequency for the mode."}],
        ["The mean uses class marks and frequencies.", "The median uses the median class.", "The mode uses the modal class."],
        ["Grouped data need class marks.", "Mean, median and mode describe the centre in different ways."],
        "flowchart TD\n  Data[Grouped data] --> Mean[Mean]\n  Data --> Median[Median]\n  Data --> Mode[Mode]\n  Data --> Ogive[Ogive]",
        {"homework": ["Find the mean of the worked table.", "Find the median.", "Find the modal class."],
         "extra": ["Check the empirical relation for the worked table."]},
        ["The class mark is the ___ of the class.", "The worked table has mean ___.", "The worked table has median ___."],
        ["midpoint", "27", "28"],
    )


def ch14():
    mcq = bank([
        ("Classical probability of E is", ["favourable outcomes / total outcomes", "total / favourable", "favourable + total", "1 always"], 0, "Equally likely outcomes."),
        ("P(E) always satisfies", ["0 ≤ P(E) ≤ 1", "P(E) > 1", "P(E) < 0", "P(E) = 2"], 0, "Probability range."),
        ("P(E) + P(not E) equals", ["1", "0", "2", "P(E)"], 0, "Complement."),
        ("P(heads) for a fair coin is", ["1/2", "1", "0", "1/4"], 0, "Two equally likely faces."),
        ("P(even number) on a fair die is", ["1/2", "1/6", "1/3", "2/3"], 0, "2, 4, 6 out of 6."),
        ("P(ace) from 52 cards is", ["1/13", "1/52", "4/13", "1/4"], 0, "4/52 = 1/13."),
        ("P(not an ace) is", ["12/13", "1/13", "4/52", "1"], 0, "1 − 1/13."),
        ("P(two heads) with two fair coins is", ["1/4", "1/2", "1/3", "1"], 0, "HH out of HH, HT, TH, TT."),
        ("An impossible event has probability", ["0", "1", "1/2", "2"], 0, "Definition."),
        ("A sure event has probability", ["1", "0", "1/2", "2"], 0, "Definition."),
        ("P(number greater than 6) on one die is", ["0", "1", "1/6", "1/2"], 0, "Impossible."),
        ("P(number less than 7) on one die is", ["1", "0", "1/6", "1/2"], 0, "Sure event."),
        ("A pack has how many cards?", ["52", "54", "50", "13"], 0, "Standard pack, without jokers."),
        ("A pack has how many suits?", ["4", "2", "13", "52"], 0, "Hearts, diamonds, clubs, spades."),
        ("Each suit has how many cards?", ["13", "4", "52", "26"], 0, "Standard."),
        ("P(king) is", ["1/13", "1/52", "4/13", "1/2"], 0, "4 kings."),
        ("P(red card) is", ["1/2", "1/4", "1/13", "1/26"], 0, "26 red cards."),
        ("P(heart) is", ["1/4", "1/2", "1/13", "1/52"], 0, "13 hearts."),
        ("Elementary event means", ["an event with one outcome", "a sure event", "an impossible event", "two coins"], 0, "Definition."),
        ("Complementary event of E is", ["not E", "E itself", "a sure event always", "an impossible event always"], 0, "Definition."),
        ("Equally likely outcomes are", ["outcomes with the same chance", "impossible outcomes", "only heads", "only aces"], 0, "Classical model."),
        ("P(multiple of 3) on a die is", ["1/3", "1/2", "1/6", "2/3"], 0, "3 and 6."),
        ("P(prime number) on a die is", ["1/2", "1/3", "1/6", "2/3"], 0, "2, 3, 5."),
        ("Two coins have how many outcomes?", ["4", "2", "3", "1"], 0, "HH, HT, TH, TT."),
        ("P(at least one head) with two coins is", ["3/4", "1/4", "1/2", "1"], 0, "Complement of TT."),
        ("A bag has 3 red and 2 blue balls. P(red) is", ["3/5", "2/5", "1/2", "3/2"], 0, "3 out of 5."),
        ("For that bag, P(blue) is", ["2/5", "3/5", "1/2", "1"], 0, "2 out of 5."),
        ("Experimental probability uses", ["observed frequency", "only a formula with no trial", "a circle area", "HCF"], 0, "Relative frequency."),
        ("As the number of trials grows, relative frequency tends to", ["the theoretical probability", "zero always", "2", "the radius"], 0, "Law idea, stated simply."),
        ("P(E) cannot be", ["greater than 1", "equal to 0", "equal to 1", "equal to 1/2"], 0, "Range."),
        ("If P(E) = 0.3, P(not E) is", ["0.7", "0.3", "1.3", "0"], 0, "1 − 0.3."),
        ("A fair die has outcomes", ["6", "2", "4", "12"], 0, "Faces 1 to 6."),
    ])
    test = [
        q("P(E) =", ["favourable/total", "total/favourable", "favourable+total", "2"], 0, "Definition."),
        q("P(heads) =", ["1/2", "1", "0", "1/4"], 0, "Coin."),
        q("P(even on a die) =", ["1/2", "1/6", "1/3", "1"], 0, "Three even faces."),
        q("P(ace) =", ["1/13", "1/52", "4/13", "1/4"], 0, "4/52."),
        q("P(not ace) =", ["12/13", "1/13", "1/2", "0"], 0, "Complement."),
        q("Impossible event has probability", ["0", "1", "1/2", "2"], 0, "Definition."),
        q("Sure event has probability", ["1", "0", "1/2", "1/6"], 0, "Definition."),
        q("P(E)+P(not E) =", ["1", "0", "2", "P(E)"], 0, "Complement."),
        q("Two coins, P(two heads) =", ["1/4", "1/2", "3/4", "1"], 0, "One of four."),
        q("P(red card) =", ["1/2", "1/4", "1/13", "1/26"], 0, "26/52."),
    ]
    examples = [
        {"id": "PR-SE-1", "q": "A fair die is thrown once. Find the probability of an even number.",
         "steps": ["Outcomes: 1, 2, 3, 4, 5, 6.", "Even outcomes: 2, 4, 6.", "P = 3/6 = 1/2."],
         "aligned": [r"P(\mathrm{even})=\frac{3}{6}=\frac{1}{2}"],
         "answer": "1/2", "check": {"type": "probability", "favourable": 3, "total": 6, "p": 0.5}},
        {"id": "PR-SE-2", "q": "One card is drawn from a pack of 52. Find the probability that it is an ace.",
         "steps": ["There are 4 aces.", "P = 4/52 = 1/13."],
         "aligned": [r"P(\mathrm{ace})=\frac{4}{52}=\frac{1}{13}"],
         "answer": "1/13", "check": {"type": "probability", "favourable": 4, "total": 52, "p": 1 / 13}},
        {"id": "PR-SE-3", "q": "Find the probability that the card is not an ace.",
         "steps": ["P(ace) = 1/13.", "P(not ace) = 1 − 1/13 = 12/13."],
         "aligned": [r"P(\mathrm{not\ ace})=1-\frac{1}{13}=\frac{12}{13}"],
         "answer": "12/13", "check": {"type": "complement", "p": 1 / 13, "pc": 12 / 13}},
    ]
    learn = """<p>If outcomes are equally likely, the probability of an event is the number of favourable outcomes divided by the total number of outcomes.</p>
<div class='formula'>\\[P(E)=\\frac{n(E)}{n(S)}\\]</div>
<div class='formula'>\\[0\\le P(E)\\le 1\\]</div>
<div class='formula'>\\[P(E)+P(\\bar{E})=1\\]</div>
<p>An impossible event has probability 0. A sure event has probability 1. Coins, dice and a pack of 52 cards are the standard equally likely models. The probability lab compares live frequency with the theoretical value.</p>"""
    chapter(
        {"id": "C10-MATH-CH14", "class": 10, "subject": "Mathematics", "title": "Probability",
         "ncert_book": "Mathematics — Textbook for Class X", "ncert_chapter_no": 14,
         "objectives": ["Calculate classical probability.", "Use complementary events.", "Solve coin, die and card problems."],
         "prerequisites": ["Fractions.", "Counting equally likely outcomes."],
         "definitions": [{"term": "Elementary event", "meaning": "An event with a single outcome."}, {"term": "Complementary event", "meaning": "The event that a given event does not occur."}],
         "applications": ["A game with a fair die uses equally likely outcomes.", "A quality check can compare observed frequency with a theoretical probability."],
         "activity": {"title": "Run trials", "steps": ["Open the probability lab.", "Choose the die.", "Run 100 trials and compare the frequency with 1/2."]},
         "knowledge_check": [{"q": "What is the probability of an ace?", "a": "1/13"}]},
        learn,
        [{"name": "Classical probability", "expr": "favourable/total", "latex": r"P(E)=\frac{n(E)}{n(S)}"},
         {"name": "Complement", "expr": "P(E)+P(not E)=1", "latex": r"P(E)+P(\bar{E})=1"}],
        examples,
        [{"id": "PR1", "type": "probability", "favourable": 1, "total": 2, "p": 0.5},
         {"id": "PR2", "type": "probability", "favourable": 4, "total": 52, "p": 4 / 52},
         {"id": "PR3", "type": "complement", "p": 0.25, "pc": 0.75}],
        mcq, test,
        [{"title": "List the outcomes", "body": "Count only equally likely outcomes."},
         {"title": "Count the favourable outcomes", "body": "Write the probability as a fraction in lowest terms."},
         {"title": "Use the complement", "body": "P(not E) = 1 − P(E)."}],
        ["Probability is favourable outcomes divided by total outcomes.", "A probability lies between 0 and 1.", "Complementary probabilities add to 1."],
        ["Classical probability needs equally likely outcomes.", "Coins, dice and cards are standard models."],
        "flowchart TD\n  Outcomes[Equally likely outcomes] --> Prob[Probability]\n  Prob --> Comp[Complement]\n  Prob --> Exp[Experiment]",
        {"homework": ["Find P(even) on a die.", "Find P(ace).", "Find P(not ace)."],
         "extra": ["Two coins are tossed. Find P(at least one head)."]},
        ["P(E) = favourable outcomes / ___.", "P(heads) for a fair coin = ___.", "P(ace) = ___."],
        ["total outcomes", "1/2", "1/13"],
    )


if __name__ == "__main__":
    ch11(); ch12(); ch13(); ch14()
