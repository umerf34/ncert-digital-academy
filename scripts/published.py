"""Published chapter registry. Add a chapter here after its content JSON exists."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PUBLISHED = {
    "C10-PHY-CH09": {
        "json": ROOT / "content/C10-PHY-CH09/chapter.json",
        "slug": "light-reflection-refraction",
        "class_dir": "CLASS-10/PHYSICS",
        "sims": [
            ("Ray diagram bench", "simulations/light-ray-bench.html"),
            ("Snell's law demo", "simulations/snell-refraction.html"),
        ],
    },
    "C8-MATH-P1-CH01": {
        "json": ROOT / "content/C8-MATH-P1-CH01/chapter.json",
        "slug": "a-square-and-a-cube",
        "class_dir": "CLASS-8/MATHEMATICS",
        "sims": [
            ("Square and cube lab", "simulations/square-cube-lab.html"),
        ],
    },
    "C10-PHY-CH10": {
        "json": ROOT / "content/C10-PHY-CH10/chapter.json",
        "slug": "human-eye-colourful-world",
        "class_dir": "CLASS-10/PHYSICS",
        "sims": [
            ("Eye defects and correcting lenses", "simulations/eye-defects.html"),
            ("Prism dispersion and scattering", "simulations/prism-dispersion.html"),
        ],
    },
    "C10-PHY-CH11": {
        "json": ROOT / "content/C10-PHY-CH11/chapter.json",
        "slug": "electricity",
        "class_dir": "CLASS-10/PHYSICS",
        "sims": [
            ("Circuit builder", "simulations/circuit-builder.html"),
        ],
    },
    "C10-PHY-CH12": {
        "json": ROOT / "content/C10-PHY-CH12/chapter.json",
        "slug": "magnetic-effects-electric-current",
        "class_dir": "CLASS-10/PHYSICS",
        "sims": [
            ("Magnetic fields, motor and induction", "simulations/magnetic-fields.html"),
        ],
    },
    "C10-MATH-CH01": {
        "json": ROOT / "content/C10-MATH-CH01/chapter.json",
        "slug": "real-numbers",
        "class_dir": "CLASS-10/MATHEMATICS",
        "sims": [("HCF and LCM explorer", "simulations/real-numbers-lab.html")],
    },
    "C10-MATH-CH02": {
        "json": ROOT / "content/C10-MATH-CH02/chapter.json",
        "slug": "polynomials",
        "class_dir": "CLASS-10/MATHEMATICS",
        "sims": [("Polynomial grapher", "simulations/polynomial-graph.html")],
    },
    "C10-MATH-CH03": {
        "json": ROOT / "content/C10-MATH-CH03/chapter.json",
        "slug": "pair-of-linear-equations",
        "class_dir": "CLASS-10/MATHEMATICS",
        "sims": [("Pair of lines grapher", "simulations/linear-pair-graph.html")],
    },
    "C10-MATH-CH04": {
        "json": ROOT / "content/C10-MATH-CH04/chapter.json",
        "slug": "quadratic-equations",
        "class_dir": "CLASS-10/MATHEMATICS",
        "sims": [("Quadratic solver", "simulations/quadratic-solver.html")],
    },
    "C10-MATH-CH05": {
        "json": ROOT / "content/C10-MATH-CH05/chapter.json",
        "slug": "arithmetic-progressions",
        "class_dir": "CLASS-10/MATHEMATICS",
        "sims": [("AP explorer", "simulations/ap-explorer.html")],
    },
    "C10-MATH-CH06": {
        "json": ROOT / "content/C10-MATH-CH06/chapter.json",
        "slug": "triangles",
        "class_dir": "CLASS-10/MATHEMATICS",
        "sims": [("BPT triangle", "simulations/triangle-bpt.html")],
    },
    "C10-MATH-CH07": {
        "json": ROOT / "content/C10-MATH-CH07/chapter.json",
        "slug": "coordinate-geometry",
        "class_dir": "CLASS-10/MATHEMATICS",
        "sims": [("Coordinate plotter", "simulations/coordinate-plotter.html")],
    },
    "C10-MATH-CH08": {
        "json": ROOT / "content/C10-MATH-CH08/chapter.json",
        "slug": "introduction-to-trigonometry",
        "class_dir": "CLASS-10/MATHEMATICS",
        "sims": [("Trigonometry explorer", "simulations/trig-explorer.html")],
    },
    "C10-MATH-CH09": {
        "json": ROOT / "content/C10-MATH-CH09/chapter.json",
        "slug": "applications-of-trigonometry",
        "class_dir": "CLASS-10/MATHEMATICS",
        "sims": [("Heights and distances", "simulations/heights-distances.html")],
    },
    "C10-MATH-CH10": {
        "json": ROOT / "content/C10-MATH-CH10/chapter.json",
        "slug": "circles",
        "class_dir": "CLASS-10/MATHEMATICS",
        "sims": [("Circle tangent explorer", "simulations/circle-tangent.html")],
    },
    "C10-MATH-CH11": {
        "json": ROOT / "content/C10-MATH-CH11/chapter.json",
        "slug": "areas-related-to-circles",
        "class_dir": "CLASS-10/MATHEMATICS",
        "sims": [("Sector and segment", "simulations/sector-segment.html")],
    },
    "C10-MATH-CH12": {
        "json": ROOT / "content/C10-MATH-CH12/chapter.json",
        "slug": "surface-areas-and-volumes",
        "class_dir": "CLASS-10/MATHEMATICS",
        "sims": [("Combined solids", "simulations/combined-solids.html")],
    },
    "C10-MATH-CH13": {
        "json": ROOT / "content/C10-MATH-CH13/chapter.json",
        "slug": "statistics",
        "class_dir": "CLASS-10/MATHEMATICS",
        "sims": [("Statistics lab", "simulations/statistics-lab.html")],
    },
    "C10-MATH-CH14": {
        "json": ROOT / "content/C10-MATH-CH14/chapter.json",
        "slug": "probability",
        "class_dir": "CLASS-10/MATHEMATICS",
        "sims": [("Probability lab", "simulations/probability-lab.html")],
    },
}
