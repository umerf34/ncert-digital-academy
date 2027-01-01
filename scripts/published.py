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
}
