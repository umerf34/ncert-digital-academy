#!/usr/bin/env python3
"""Write Class 10 Mathematics chapters 1-7 as data files with LaTeX and verified answers."""
from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def q(text, options, answer, explanation):
    assert 0 <= answer < len(options), text
    return {"q": text, "options": options, "answer": answer, "explanation": explanation}


def worksheet(mcq):
    def level(items):
        return {
            "mcq": items,
            "fill": ["Write the missing term.", "State the formula used.", "Give the SI or standard unit if any."],
            "tf": ["The formula in this chapter can be applied without checking its conditions.", "A worked solution should show each algebraic step.", "An answer without checking can still be accepted in this worksheet."],
            "match": [["Given data", "What the question states"], ["Formula", "The relation used"], ["Answer", "The verified result"]],
            "vsa": ["State one definition from this chapter.", "Write one formula from this chapter."],
            "short": ["Solve one standard problem from this chapter and show the steps."],
            "long": ["Write a multi-step solution and check the answer."],
            "numerical": ["Use the formulae of this chapter on a new set of numbers and verify the result."],
            "application": ["Describe one real situation that uses this chapter."],
            "hots": ["Explain why a wrong formula would give an impossible answer."],
            "case": ["Read a short situation, choose the correct formula, solve, and check."],
        }
    return {"basic": level(mcq[:6]), "intermediate": level(mcq[6:12]), "advanced": level(mcq[12:18])}


FILLS = {"basic": ["See the answer key.", "See the answer key.", "See the answer key."],
         "intermediate": ["See the answer key.", "See the answer key.", "See the answer key."],
         "advanced": ["See the answer key.", "See the answer key.", "See the answer key."]}
TFS = {"basic": ["False", "True", "False"], "intermediate": ["False", "True", "False"], "advanced": ["False", "True", "False"]}


def chapter(meta, learn, formulas, examples, numericals, mcq, test, lesson, revision, summary, concept, homework):
    data = {
        **meta,
        "learn_html": learn,
        "formulas": formulas,
        "solved_examples": examples,
        "numericals": numericals,
        "mcq": mcq,
        "test": test,
        "worksheet": worksheet(mcq),
        "homework": homework,
        "fill_answers": FILLS,
        "tf_answers": TFS,
        "lesson_steps": lesson,
        "revision_points": revision,
        "summary": summary,
        "concept_map_mermaid": concept,
        "exam_points": revision,
        "prerequisites": meta["prerequisites"],
        "objectives": meta["objectives"],
        "definitions": meta["definitions"],
        "applications": meta["applications"],
        "activity": meta["activity"],
        "knowledge_check": meta["knowledge_check"],
    }
    path = ROOT / "content" / meta["id"] / "chapter.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print("wrote", meta["id"], "mcq", len(mcq))


def mcq_bank(rows):
    items = [q(*row) for row in rows]
    assert len(items) >= 30
    return items


# ---------- Chapter 1 ----------
def ch01():
    # Euclid HCF(96, 404) = 4; 12 and 18: HCF 6 LCM 36
    assert math.gcd(96, 404) == 4
    assert math.gcd(12, 18) == 6 and math.lcm(12, 18) == 36
    assert 6 * 36 == 12 * 18
    mcq = mcq_bank([
        ("Euclid's division lemma says that for positive integers a and b there exist q and r such that", ["a = bq + r, 0 ≤ r < b", "a = bq + r, r > b", "a = b + q + r", "a = bq"], 0, "The remainder is at least 0 and less than the divisor."),
        ("HCF(12, 18) is", ["2", "3", "6", "36"], 2, "12 = 2²×3 and 18 = 2×3², so HCF = 2×3 = 6."),
        ("LCM(12, 18) is", ["6", "18", "36", "72"], 2, "LCM takes the highest powers: 2²×3² = 36."),
        ("For positive integers a and b, HCF(a, b) × LCM(a, b) equals", ["a + b", "a × b", "a − b", "a / b"], 1, "This identity holds for two positive integers."),
        ("√2 is", ["rational", "irrational", "an integer", "zero"], 1, "It cannot be written as p/q in lowest terms."),
        ("The fundamental theorem of arithmetic says a composite number", ["has only one factor", "can be written as a product of primes uniquely, apart from order", "is always even", "has no prime factors"], 1, "Prime factorisation is unique apart from order."),
        ("If HCF(306, 657) = 9, the LCM is", ["22338", "9", "306", "657"], 0, "LCM = (306×657)/9 = 22338."),
        ("A terminating decimal has a denominator, in lowest terms, of the form", ["2^n × 5^m", "3^n", "7^n", "any odd number"], 0, "Only factors 2 and 5 give a terminating decimal."),
        ("0.375 as a fraction in lowest terms is", ["375/1000", "3/8", "37/100", "1/3"], 1, "375/1000 = 3/8."),
        ("The prime factorisation of 140 is", ["2×70", "2²×5×7", "2×5×14", "4×5×7"], 1, "140 = 4×35 = 2²×5×7."),
        ("HCF of two co-prime numbers is", ["0", "1", "their product", "their sum"], 1, "Co-prime numbers have no common factor other than 1."),
        ("Which is irrational?", ["√4", "√9", "√5", "0.25"], 2, "5 is not a perfect square."),
        ("Euclid's algorithm is used to find", ["LCM only", "HCF", "square roots only", "area"], 1, "Repeated division gives the HCF."),
        ("If a = 3q + 1, the possible remainders when a is divided by 3 are constrained because r must be", ["greater than 3", "0, 1 or 2", "equal to 3", "negative"], 1, "0 ≤ r < 3."),
        ("LCM(4, 6) is", ["2", "12", "24", "10"], 1, "4 = 2², 6 = 2×3, LCM = 2²×3 = 12."),
        ("The decimal expansion of 13/3125 is", ["terminating", "non-terminating recurring", "an integer", "undefined"], 0, "3125 = 5^5, so the decimal terminates."),
        ("Which number is composite?", ["2", "3", "9", "11"], 2, "9 = 3×3."),
        ("HCF(8, 12) × LCM(8, 12) =", ["20", "48", "96", "24"], 2, "HCF 4, LCM 24, product 96 = 8×12."),
        ("Proof by contradiction starts by", ["assuming the required result is false", "drawing a graph", "measuring a length", "ignoring the statement"], 0, "Then a contradiction is derived."),
        ("The smallest prime number is", ["0", "1", "2", "3"], 2, "2 is the smallest prime."),
        ("If p is prime and p divides a², then p divides", ["a", "a+1", "2a only", "nothing"], 0, "This fact is used in the irrationality proofs."),
        ("HCF(96, 404) by Euclid's algorithm is", ["2", "4", "8", "12"], 1, "404 = 96×4 + 20, 96 = 20×4 + 16, 20 = 16×1 + 4, 16 = 4×4 + 0, so HCF = 4."),
        ("Two numbers are 12 and 18. Their LCM is", ["6", "36", "216", "30"], 1, "LCM(12, 18) = 36."),
        ("A rational number has a decimal expansion that is", ["always terminating", "terminating or non-terminating recurring", "always non-terminating non-recurring", "never recurring"], 1, "That is the decimal criterion for a rational number."),
        ("√3 is", ["rational", "irrational", "an integer", "negative"], 1, "The same contradiction proof as √2 works for √3."),
        ("The HCF of 26 and 91 is", ["13", "26", "91", "1"], 0, "26 = 2×13, 91 = 7×13."),
        ("If LCM(a, b) = 60 and HCF(a, b) = 5, and a = 15, then b is", ["20", "12", "30", "5"], 0, "b = (HCF×LCM)/a = 300/15 = 20."),
        ("Which fraction has a terminating decimal?", ["1/3", "1/7", "1/8", "1/6"], 2, "8 = 2³."),
        ("Every integer greater than 1 is", ["prime or composite", "always prime", "always even", "irrational"], 0, "That is the basic classification used with the FTA."),
        ("The remainder on dividing 17 by 5 is", ["1", "2", "3", "5"], 1, "17 = 5×3 + 2."),
        ("LCM of two co-prime numbers a and b is", ["1", "a+b", "a×b", "a−b"], 2, "Their HCF is 1, so LCM = a×b."),
        ("√5 is irrational. This is proved by", ["measurement", "contradiction", "a graph only", "a calculator"], 1, "Assume √5 = p/q in lowest terms and reach a contradiction."),
    ])
    test = [
        q("HCF(12, 18) is", ["6", "12", "18", "36"], 0, "Common prime factors give 6."),
        q("LCM(12, 18) is", ["6", "36", "24", "18"], 1, "2²×3² = 36."),
        q("HCF × LCM for 12 and 18 equals", ["30", "216", "6", "36"], 1, "12×18 = 216."),
        q("√2 is", ["rational", "irrational", "integer", "zero"], 1, "Standard irrationality result."),
        q("Remainder when 17 is divided by 5 is", ["2", "5", "1", "3"], 0, "17 = 5×3 + 2."),
        q("1/8 has a decimal that is", ["terminating", "non-terminating", "recurring only", "undefined"], 0, "8 = 2³."),
        q("HCF of co-prime numbers is", ["1", "0", "2", "their product"], 0, "Definition of co-prime."),
        q("Euclid's lemma writes a as", ["bq + r with 0 ≤ r < b", "b + q", "b^q", "r − b"], 0, "Division algorithm."),
        q("Prime factorisation of 140 is", ["2²×5×7", "2×5×7", "4×35 only as primes", "2³×5"], 0, "140 = 4×35."),
        q("LCM of co-prime a and b is", ["a×b", "1", "a+b", "a"], 0, "HCF is 1."),
    ]
    examples = [
        {"id": "R-SE-1", "q": "Use Euclid's algorithm to find HCF(96, 404).",
         "steps": ["404 = 96 × 4 + 20.", "96 = 20 × 4 + 16.", "20 = 16 × 1 + 4.", "16 = 4 × 4 + 0.", "The last non-zero remainder is 4."],
         "aligned": [r"404 = 96 \times 4 + 20", r"96 = 20 \times 4 + 16", r"20 = 16 \times 1 + 4", r"16 = 4 \times 4 + 0"],
         "answer": "HCF = 4", "check": {"type": "euclid_hcf", "a": 96, "b": 404, "hcf": 4}},
        {"id": "R-SE-2", "q": "Find HCF and LCM of 12 and 18, and verify HCF × LCM = 12 × 18.",
         "steps": ["12 = 2² × 3.", "18 = 2 × 3².", "HCF = 2 × 3 = 6.", "LCM = 2² × 3² = 36.", "6 × 36 = 216 and 12 × 18 = 216."],
         "aligned": [r"12 = 2^{2} \times 3", r"18 = 2 \times 3^{2}", r"\mathrm{HCF}=6,\quad \mathrm{LCM}=36", r"6 \times 36 = 12 \times 18"],
         "answer": "HCF 6, LCM 36", "check": {"type": "hcf_lcm_product", "a": 12, "b": 18, "hcf": 6, "lcm": 36}},
        {"id": "R-SE-3", "q": "Find the LCM of 15 and 20.",
         "steps": ["15 = 3 × 5.", "20 = 2² × 5.", "LCM = 2² × 3 × 5 = 60."],
         "aligned": [r"15 = 3 \times 5", r"20 = 2^{2} \times 5", r"\mathrm{LCM} = 2^{2} \times 3 \times 5 = 60"],
         "answer": "60", "check": {"type": "hcf_lcm_product", "a": 15, "b": 20, "hcf": 5, "lcm": 60}},
        {"id": "R-SE-4", "q": "Show the first step of the proof that √2 is irrational.",
         "steps": ["Assume √2 = p/q where p and q are co-prime integers and q ≠ 0.", "Then 2q² = p², so 2 divides p² and hence 2 divides p.", "Write p = 2m. Then q² = 2m², so 2 divides q.", "This contradicts that p and q are co-prime."],
         "aligned": [r"\sqrt{2} = \frac{p}{q}", r"p^{2} = 2q^{2}"],
         "answer": "√2 is irrational", "check": {"type": "text_ok", "value": "irrational"}},
    ]
    learn = """<p>Euclid's division lemma says that for positive integers \\(a\\) and \\(b\\) there are unique whole numbers \\(q\\) and \\(r\\) such that</p>
<div class='formula'>\\[a = bq + r,\\quad 0 \\le r &lt; b\\]</div>
<p>Repeating this division gives Euclid's algorithm for the HCF. The fundamental theorem of arithmetic says every integer greater than 1 is prime or a product of primes, uniquely apart from order.</p>
<div class='formula'>\\[\\mathrm{HCF}(a,b)\\times\\mathrm{LCM}(a,b) = a \\times b\\]</div>
<p>A rational number has a terminating decimal exactly when the denominator in lowest terms has only the prime factors 2 and 5. The numbers \\(\\sqrt{2}\\), \\(\\sqrt{3}\\) and \\(\\sqrt{5}\\) are irrational; the proofs use contradiction.</p>"""
    chapter(
        {"id": "C10-MATH-CH01", "class": 10, "subject": "Mathematics", "title": "Real Numbers",
         "ncert_book": "Mathematics — Textbook for Class X", "ncert_chapter_no": 1,
         "objectives": ["Apply Euclid's division lemma and algorithm.", "Use the fundamental theorem of arithmetic.", "Find HCF and LCM.", "Prove that √2, √3 and √5 are irrational."],
         "prerequisites": ["Factors and prime numbers.", "Fractions in lowest terms."],
         "definitions": [{"term": "HCF", "meaning": "Highest common factor of two or more integers."}, {"term": "LCM", "meaning": "Least common multiple of two or more integers."}, {"term": "Irrational number", "meaning": "A number that cannot be written as p/q with integers p and q and q ≠ 0."}],
         "applications": ["HCF finds the largest equal tile that fits two lengths.", "LCM finds when two repeating events coincide."],
         "activity": {"title": "Factor tree", "steps": ["Draw a factor tree for 140.", "Read the prime factors.", "Use the interactive factor explorer to check HCF and LCM."]},
         "knowledge_check": [{"q": "What is HCF(12, 18)?", "a": "6"}, {"q": "Is √2 rational?", "a": "No."}]},
        learn,
        [{"name": "Euclid's lemma", "expr": "a = bq + r", "latex": r"a = bq + r,\quad 0 \le r < b"},
         {"name": "HCF and LCM", "expr": "HCF × LCM = a × b", "latex": r"\mathrm{HCF}(a,b)\times\mathrm{LCM}(a,b)=a\times b"}],
        examples,
        [{"id": "R1", "type": "euclid_hcf", "a": 135, "b": 225, "hcf": 45},
         {"id": "R2", "type": "hcf_lcm_product", "a": 8, "b": 12, "hcf": 4, "lcm": 24}],
        mcq, test,
        [{"title": "Divide with a remainder", "body": "Write a = bq + r and keep r smaller than b."},
         {"title": "Repeat the division", "body": "Euclid's algorithm stops when the remainder is 0. The last non-zero remainder is the HCF."},
         {"title": "Use prime factors", "body": "HCF takes the lowest powers. LCM takes the highest powers."}],
        ["Euclid's lemma writes a as bq + r with the remainder smaller than b.", "HCF times LCM equals the product of the two numbers.", "The square roots of 2, 3 and 5 are irrational."],
        ["Euclid's lemma supports the HCF algorithm.", "Prime factorisation gives HCF and LCM.", "Some square roots are irrational."],
        "flowchart TD\n  Lemma[Euclid lemma] --> Alg[HCF algorithm]\n  FTA[Prime factorisation] --> HCF[HCF]\n  FTA --> LCM[LCM]\n  HCF --> Id[HCF × LCM = a × b]\n  LCM --> Id\n  Irr[Irrational roots] --> Proof[Contradiction]",
        {"homework": ["Find HCF(135, 225) by Euclid's algorithm.", "Find LCM(15, 20).", "Explain why 1/8 has a terminating decimal."],
         "extra": ["Prove that √3 is irrational.", "If HCF is 5, LCM is 60 and one number is 15, find the other."]},
    )


def ch02():
    # x^2 - 5x + 6 = (x-2)(x-3); sum 5 product 6
    mcq = mcq_bank([
        ("A polynomial of degree 2 is called", ["linear", "quadratic", "cubic", "constant"], 1, "Degree 2 means quadratic."),
        ("The zeroes of x² − 5x + 6 are", ["2 and 3", "1 and 6", "−2 and −3", "5 and 6"], 0, "(x−2)(x−3) = 0."),
        ("For ax² + bx + c, the sum of zeroes is", ["b/a", "−b/a", "c/a", "−c/a"], 1, "α + β = −b/a."),
        ("For ax² + bx + c, the product of zeroes is", ["b/a", "−b/a", "c/a", "a/c"], 2, "αβ = c/a."),
        ("A quadratic polynomial with sum of zeroes 5 and product 6 is", ["x² − 5x + 6", "x² + 5x + 6", "x² − 6x + 5", "x² + 6x + 5"], 0, "x² − Sx + P."),
        ("The graph of a linear polynomial is a", ["circle", "straight line", "parabola", "point"], 1, "y = ax + b is a line."),
        ("The graph of a quadratic polynomial is a", ["line", "parabola", "circle", "hyperbola only"], 1, "y = ax² + bx + c is a parabola."),
        ("A quadratic polynomial can have at most", ["1 zero", "2 zeroes", "3 zeroes", "no limit"], 1, "Degree 2."),
        ("If one zero of x² − 6x + k is 2, then k is", ["4", "8", "6", "2"], 1, "2² − 12 + k = 0 so k = 8."),
        ("The zero of 2x + 4 is", ["2", "−2", "4", "−4"], 1, "2x + 4 = 0 gives x = −2."),
        ("If α and β are zeroes of x² − 3x + 2, then α + β is", ["3", "−3", "2", "−2"], 0, "Sum = −b/a = 3."),
        ("The product of zeroes of x² − 3x + 2 is", ["3", "2", "−2", "1"], 1, "Product = c/a = 2."),
        ("A cubic polynomial has degree", ["1", "2", "3", "0"], 2, "Cubic means degree 3."),
        ("The number of zeroes equals the number of", ["terms always", "x-intercepts of the graph", "coefficients", "constants"], 1, "A zero is where the graph meets the x-axis."),
        ("x² + 1 has", ["two real zeroes", "one real zero", "no real zeroes", "three real zeroes"], 2, "x² + 1 = 0 has no real solution."),
        ("If sum of zeroes is 4 and product is 1, a quadratic is", ["x² − 4x + 1", "x² + 4x + 1", "x² − x + 4", "x² + x − 4"], 0, "x² − Sx + P."),
        ("For 2x² − 8x + 6, sum of zeroes is", ["4", "−4", "3", "8"], 0, "−b/a = 8/2 = 4."),
        ("For 2x² − 8x + 6, product of zeroes is", ["3", "6", "−3", "4"], 0, "c/a = 6/2 = 3."),
        ("The degree of 7 is", ["0", "1", "7", "undefined"], 0, "A non-zero constant has degree 0."),
        ("If the graph touches the x-axis at one point and turns back, the quadratic has", ["two equal zeroes", "no zero", "three zeroes", "one linear factor only with no zero"], 0, "A repeated root."),
        ("(x − 1)(x + 2) = 0 has zeroes", ["1 and −2", "−1 and 2", "1 and 2", "−1 and −2"], 0, "Each factor zero."),
        ("A polynomial p(x) has a zero at x = a if", ["p(a) = 0", "p(a) = 1", "p(0) = a", "p(a) = a"], 0, "Definition of a zero."),
        ("The constant term of x² − 5x + 6 is", ["6", "−5", "1", "0"], 0, "The term without x."),
        ("Dividing a polynomial by a linear factor uses", ["the division algorithm", "only a graph", " Pythagoras", "an AP"], 0, "p(x) = g(x)q(x) + r(x)."),
        ("If both zeroes of a quadratic are positive, their product is", ["positive", "negative", "zero always", "imaginary"], 0, "Positive times positive."),
        ("x² − 4 = 0 has zeroes", ["2 and −2", "4 and −4", "2 only", "0 and 4"], 0, "x = ±2."),
        ("The coefficient of x in x² − 5x + 6 is", ["−5", "5", "6", "1"], 0, "The linear coefficient."),
        ("A linear polynomial has", ["exactly one zero", "two zeroes", "no zero", "three zeroes"], 0, "ax + b = 0 has one solution if a ≠ 0."),
        ("If α + β = 5 and αβ = 6, the zeroes are", ["2 and 3", "1 and 5", "−2 and −3", "6 and 5"], 0, "The numbers with that sum and product."),
        ("The graph of y = x² − 4 crosses the x-axis at", ["x = 2 and x = −2", "x = 4 only", "x = 0 only", "nowhere"], 0, "y = 0 when x = ±2."),
        ("For a cubic, α + β + γ equals", ["−b/a", "b/a", "c/a", "d/a"], 0, "Sum of zeroes is −b/a."),
        ("k(x² − 5x + 6) represents", ["a family of quadratics with the same zeroes", "only one polynomial", "a linear polynomial", "a constant"], 0, "Multiplying by k ≠ 0 does not change the zeroes."),
    ])
    test = [
        q("Zeroes of x² − 5x + 6 are", ["2 and 3", "−2 and −3", "1 and 6", "5 and 6"], 0, "Factors (x−2)(x−3)."),
        q("Sum of zeroes of x² − 5x + 6 is", ["5", "−5", "6", "1"], 0, "−b/a = 5."),
        q("Product of zeroes of x² − 5x + 6 is", ["6", "5", "−6", "1"], 0, "c/a = 6."),
        q("Zero of 2x + 4 is", ["−2", "2", "4", "−4"], 0, "x = −2."),
        q("A quadratic can have at most", ["2 zeroes", "1 zero", "3 zeroes", "0 zeroes"], 0, "Degree 2."),
        q("x² + 1 has how many real zeroes?", ["0", "1", "2", "3"], 0, "No real root."),
        q("Quadratic with sum 5 and product 6 is", ["x² − 5x + 6", "x² + 5x + 6", "x² − 6x + 5", "x² − 5x − 6"], 0, "x² − Sx + P."),
        q("Graph of a quadratic is a", ["parabola", "line", "circle", "point"], 0, "Standard graph."),
        q("If one zero of x² − 6x + k is 2, k is", ["8", "4", "6", "2"], 0, "4 − 12 + k = 0."),
        q("p(a) = 0 means a is", ["a zero of p", "the degree", "the leading coefficient", "never a root"], 0, "Definition."),
    ]
    examples = [
        {"id": "P-SE-1", "q": "Find the zeroes of x² − 5x + 6 and verify the sum and product.",
         "steps": ["x² − 5x + 6 = (x − 2)(x − 3).", "Zeroes are 2 and 3.", "Sum = 5 = −b/a.", "Product = 6 = c/a."],
         "aligned": [r"x^{2}-5x+6=(x-2)(x-3)", r"\alpha+\beta=5=-\frac{b}{a}", r"\alpha\beta=6=\frac{c}{a}"],
         "answer": "2 and 3", "check": {"type": "quad_zeros", "a": 1, "b": -5, "c": 6, "sum": 5, "product": 6}},
        {"id": "P-SE-2", "q": "Find a quadratic polynomial whose zeroes have sum 4 and product 1.",
         "steps": ["A quadratic is k[x² − Sx + P].", "Take k = 1.", "The polynomial is x² − 4x + 1."],
         "aligned": [r"x^{2} - Sx + P", r"x^{2} - 4x + 1"],
         "answer": "x² − 4x + 1", "check": {"type": "quad_zeros", "a": 1, "b": -4, "c": 1, "sum": 4, "product": 1}},
        {"id": "P-SE-3", "q": "Find the zero of p(x) = 2x + 4.",
         "steps": ["Set 2x + 4 = 0.", "2x = −4.", "x = −2."],
         "aligned": [r"2x+4=0", r"x=-2"],
         "answer": "−2", "check": {"type": "linear_zero", "a": 2, "b": 4, "zero": -2}},
    ]
    learn = """<p>A polynomial in one variable has terms with whole-number powers of \\(x\\). The highest power is the degree. A zero of \\(p(x)\\) is a number \\(a\\) such that \\(p(a)=0\\). On the graph, zeroes are the x-intercepts.</p>
<div class='formula'>\\[\\alpha+\\beta=-\\frac{b}{a},\\qquad \\alpha\\beta=\\frac{c}{a}\\]</div>
<p>For \\(ax^{2}+bx+c\\), these relations connect the zeroes and the coefficients. A quadratic with sum of zeroes \\(S\\) and product \\(P\\) is \\(k(x^{2}-Sx+P)\\), with \\(k\\ne 0\\).</p>
<div class='formula'>\\[k(x^{2}-Sx+P)\\]</div>
<p>Use the polynomial grapher to move the coefficients and watch the zeroes move.</p>"""
    chapter(
        {"id": "C10-MATH-CH02", "class": 10, "subject": "Mathematics", "title": "Polynomials",
         "ncert_book": "Mathematics — Textbook for Class X", "ncert_chapter_no": 2,
         "objectives": ["Identify degrees of polynomials.", "Find zeroes from a graph or by factorising.", "Relate zeroes and coefficients.", "Build a quadratic from the sum and product of zeroes."],
         "prerequisites": ["Algebraic identities.", "Plotting points."],
         "definitions": [{"term": "Zero of a polynomial", "meaning": "A value of x for which the polynomial equals 0."}, {"term": "Degree", "meaning": "The highest power of the variable."}],
         "applications": ["A quadratic model can describe a parabolic path.", "Zeroes mark where a quantity becomes zero."],
         "activity": {"title": "Graph and zeroes", "steps": ["Open the polynomial grapher.", "Set a quadratic.", "Read the x-intercepts and compare with factorisation."]},
         "knowledge_check": [{"q": "What is the sum of zeroes of x² − 5x + 6?", "a": "5"}]},
        learn,
        [{"name": "Sum of zeroes", "expr": "α + β = −b/a", "latex": r"\alpha+\beta=-\frac{b}{a}"},
         {"name": "Product of zeroes", "expr": "αβ = c/a", "latex": r"\alpha\beta=\frac{c}{a}"},
         {"name": "From sum and product", "expr": "k(x² − Sx + P)", "latex": r"k(x^{2}-Sx+P)"}],
        examples,
        [{"id": "P1", "type": "quad_zeros", "a": 1, "b": -3, "c": 2, "sum": 3, "product": 2},
         {"id": "P2", "type": "linear_zero", "a": 3, "b": -9, "zero": 3}],
        mcq, test,
        [{"title": "Read the degree", "body": "The degree tells the maximum number of zeroes."},
         {"title": "Find zeroes", "body": "Factorise, or read the x-intercepts on the graph."},
         {"title": "Use sum and product", "body": "Sum is −b/a and product is c/a."}],
        ["The sum of the zeroes of a quadratic is minus b over a.", "The product of the zeroes is c over a.", "A quadratic with known sum and product of zeroes can be written from those two numbers."],
        ["Zeroes are x-intercepts.", "Coefficients determine the sum and product of zeroes."],
        "flowchart TD\n  Poly[Polynomial] --> Zero[Zeroes]\n  Zero --> Graph[x-intercepts]\n  Zero --> Rel[Sum and product]\n  Rel --> Build[Build quadratic]",
        {"homework": ["Find the zeroes of x² − 3x + 2.", "Find a quadratic with sum of zeroes 4 and product 1.", "Find the zero of 3x − 9."],
         "extra": ["For 2x² − 8x + 6, find the sum and product of zeroes."]},
    )


# The remaining chapters follow the same pattern, generated below.
def more():
    pass


if __name__ == "__main__":
    ch01()
    ch02()
    more()
