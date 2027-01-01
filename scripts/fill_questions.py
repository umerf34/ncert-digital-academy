#!/usr/bin/env python3
"""Fill MCQ banks, tests, worksheets and homework for the two pilot chapters."""
from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def q(text, options, answer, explanation):
    assert 0 <= answer < len(options)
    return {"q": text, "options": options, "answer": answer, "explanation": explanation}


LIGHT_MCQ = [
    q("The angle of incidence is the angle between the incident ray and the",
      ["mirror surface", "normal", "reflected ray", "principal axis"], 1,
      "Angles in reflection and refraction are measured from the normal."),
    q("The laws of reflection apply to",
      ["only plane mirrors", "only spherical mirrors", "all reflecting surfaces", "only polished metal"], 2,
      "The two laws hold for plane and curved reflecting surfaces."),
    q("The centre of the reflecting surface of a spherical mirror is the",
      ["focus", "pole", "centre of curvature", "aperture"], 1,
      "The pole P lies on the mirror. C is not on the mirror."),
    q("For a spherical mirror of small aperture, the relation between R and f is",
      ["R = f", "R = 2f", "R = f/2", "R = 3f"], 1,
      "The focus lies midway between P and C, so R = 2f."),
    q("The focal length of a concave mirror is taken as",
      ["positive", "negative", "zero", "always 20 cm"], 1,
      "The focus of a concave mirror lies to the left of the pole, so f is negative."),
    q("An object is placed between the pole and focus of a concave mirror. The image is",
      ["real and inverted", "real and erect", "virtual and erect", "virtual and inverted"], 2,
      "This is the shaving-mirror case: virtual, erect and enlarged."),
    q("A convex mirror always forms an image that is",
      ["real and inverted", "virtual, erect and diminished", "virtual and enlarged", "real and same size"], 1,
      "For a real object, a convex mirror gives a virtual, erect, diminished image."),
    q("Rear-view mirrors of vehicles are convex because they",
      ["form enlarged images", "form erect images and give a wide field of view", "form real images", "have negative focal length"], 1,
      "The image is erect, and the outward curve shows a larger area of traffic."),
    q("In the NCERT sign convention, the object distance u is",
      ["always positive", "always negative", "positive for convex mirrors", "zero"], 1,
      "The object is placed to the left, against the incident light, so u is negative."),
    q("The mirror formula is",
      ["1/v − 1/u = 1/f", "1/v + 1/u = 1/f", "v + u = f", "1/v + 1/u = 2/f"], 1,
      "For spherical mirrors, 1/v + 1/u = 1/f."),
    q("Magnification of a spherical mirror is",
      ["m = v/u", "m = −v/u", "m = −u/v", "m = f/u"], 1,
      "For mirrors, m = h′/h = −v/u."),
    q("A negative value of magnification for a mirror means the image is",
      ["virtual and erect", "real and inverted", "always diminished", "at infinity"], 1,
      "Negative m means h′ is negative, so the image is inverted and real."),
    q("The SI unit of focal length is",
      ["dioptre", "metre", "candela", "lux"], 1,
      "Focal length is a length, so its SI unit is the metre."),
    q("Refraction occurs because light",
      ["changes speed when it enters a new medium", "always slows in air", "is absorbed", "travels only in vacuum"], 0,
      "A change in speed at a boundary usually changes the direction of the ray."),
    q("The absolute refractive index of a medium is",
      ["v/c", "c/v", "c × v", "c − v"], 1,
      "n = c/v, where c is the speed in vacuum and v is the speed in the medium."),
    q("When light goes from air into glass, it bends",
      ["away from the normal", "towards the normal", "along the normal always", "back into air"], 1,
      "Glass is optically denser, so the ray bends towards the normal."),
    q("Snell's law for light going from medium 1 to medium 2 is",
      ["n1 / sin i = n2 / sin r", "n1 sin i = n2 sin r", "n1 + sin i = n2 + sin r", "sin i = sin r"], 1,
      "n1 sin i = n2 sin r."),
    q("A ray of light incident along the normal to a glass slab",
      ["bends towards the normal", "goes undeviated", "reflects fully", "stops"], 1,
      "The angle of incidence is 0°, so the ray does not change direction."),
    q("The lateral shift of a ray through a rectangular glass slab is zero when",
      ["the slab is thick", "the ray is incident along the normal", "the glass is dense", "the ray is white"], 1,
      "Along the normal there is no change in direction, so there is no sideways shift."),
    q("A convex lens is also called a",
      ["diverging lens", "converging lens", "plane lens", "cylindrical mirror"], 1,
      "A convex lens converges a parallel beam to its focus."),
    q("The focal length of a concave lens is",
      ["positive", "negative", "infinite", "equal to R"], 1,
      "A concave lens diverges light, and its focal length is negative."),
    q("The lens formula is",
      ["1/v + 1/u = 1/f", "1/v − 1/u = 1/f", "v − u = f", "1/v − 1/u = 2/f"], 1,
      "For spherical lenses, 1/v − 1/u = 1/f."),
    q("Magnification produced by a lens is",
      ["m = −v/u", "m = v/u", "m = u/v", "m = −u/v"], 1,
      "For lenses, m = h′/h = v/u."),
    q("A convex lens used as a magnifying glass has the object",
      ["beyond 2F", "at 2F", "between the optical centre and F", "at infinity"], 2,
      "Between O and F a convex lens forms a virtual, erect, enlarged image."),
    q("The power of a lens is",
      ["P = f", "P = 1/f with f in metres", "P = 1/f with f in centimetres", "P = 2f"], 1,
      "P = 1/f only when f is in metres. The unit is the dioptre."),
    q("1 dioptre is the power of a lens of focal length",
      ["1 cm", "1 mm", "1 m", "100 cm only if concave"], 2,
      "1 D = 1 m⁻¹."),
    q("The power of a concave lens is",
      ["positive", "negative", "zero", "always −1 D"], 1,
      "A concave lens has negative focal length, so its power is negative."),
    q("Two thin lenses of powers +2.0 D and +0.5 D in contact have net power",
      ["+1.5 D", "+2.5 D", "+2.0 D", "+0.5 D"], 1,
      "Powers add: 2.0 + 0.5 = 2.5 D."),
    q("A dentist uses a concave mirror to see teeth because the mirror can form",
      ["a diminished real image", "an enlarged virtual image", "no image", "an inverted image only"], 1,
      "When the tooth is between P and F, the image is virtual, erect and enlarged."),
    q("If the speed of light in a medium is 2 × 10^8 m/s, the refractive index is",
      ["1.5", "0.67", "2.0", "1.33"], 0,
      "n = c/v = (3 × 10^8) / (2 × 10^8) = 1.5."),
    q("An object is at C of a concave mirror. The image is",
      ["at F, diminished", "at C, same size, real and inverted", "behind the mirror", "at infinity"], 1,
      "When the object is at C, the image is also at C, real, inverted and the same size."),
    q("The SI unit of power of a lens is",
      ["metre", "dioptre", "watt", "candela"], 1,
      "Lens power is measured in dioptres."),
]

# Verify a few computed MCQ facts
assert abs((3e8) / (2e8) - 1.5) < 1e-9
assert 2.0 + 0.5 == 2.5

LIGHT_TEST = [
    q("A ray parallel to the principal axis of a concave mirror, after reflection, passes through",
      ["the pole", "the principal focus", "the centre of curvature", "infinity"], 1,
      "That is the definition of the principal focus of a concave mirror."),
    q("The radius of curvature of a convex mirror is 30 cm. Its focal length is",
      ["+15 cm", "−15 cm", "+30 cm", "−30 cm"], 0,
      "f = R/2 = +15 cm for a convex mirror."),
    q("Which mirror can form a virtual, erect and enlarged image?",
      ["convex mirror", "plane mirror only", "concave mirror", "none"], 2,
      "A concave mirror does this when the object is between P and F."),
    q("An object is 20 cm in front of a concave mirror of focal length 15 cm. The image distance is",
      ["−60 cm", "+60 cm", "−12 cm", "+12 cm"], 0,
      "1/v = 1/f − 1/u = −1/15 + 1/20 = −1/60, so v = −60 cm."),
    q("Light enters water from air. Compared with air, the speed of light in water is",
      ["greater", "smaller", "the same", "zero"], 1,
      "Water has n > 1, so v = c/n is smaller."),
    q("A convex lens of focal length 25 cm has power",
      ["+4 D", "+0.25 D", "−4 D", "+25 D"], 0,
      "f = 0.25 m, P = 1/0.25 = +4 D."),
    q("For a lens, a negative magnification means the image is",
      ["virtual", "real and inverted", "erect", "always diminished"], 1,
      "m = v/u is negative when v is positive and u is negative, which is a real inverted image."),
    q("The splitting of white light is not part of this chapter. In this chapter, a glass slab mainly shows",
      ["dispersion only", "lateral displacement of the ray", "polarisation", "interference"], 1,
      "A rectangular slab shifts the ray sideways; the emergent ray is parallel to the incident ray."),
    q("If u = −30 cm and v = −60 cm for a mirror, magnification is",
      ["+2", "−2", "+0.5", "−0.5"], 1,
      "m = −v/u = −(−60)/(−30) = −2."),
    q("A concave lens always forms, for a real object, an image that is",
      ["real and inverted", "virtual, erect and diminished", "virtual and enlarged", "real and enlarged"], 1,
      "A concave lens diverges rays, so the image is virtual, erect and smaller."),
]

SQUARE_MCQ = [
    q("Which of the following is a perfect square?",
      ["50", "72", "81", "90"], 2, "9 × 9 = 81."),
    q("Which of the following is a perfect cube?",
      ["64", "16", "36", "48"], 0, "4 × 4 × 4 = 64."),
    q("A perfect square cannot end with the digit",
      ["0", "1", "5", "8"], 3, "Squares never end with 2, 3, 7 or 8."),
    q("The square of 15 is",
      ["30", "125", "225", "215"], 2, "15 × 15 = 225."),
    q("The cube of 6 is",
      ["36", "216", "18", "666"], 1, "6 × 6 × 6 = 216."),
    q("The sum of the first 10 odd numbers is",
      ["20", "50", "100", "110"], 2, "The sum of the first n odd numbers is n², so 10² = 100."),
    q("The 12th odd number is",
      ["12", "23", "24", "25"], 1, "The nth odd number is 2n − 1, so 24 − 1 = 23."),
    q("If 20² = 400, then 21² equals",
      ["400 + 20", "400 + 21", "400 + 41", "400 + 42"], 2,
      "21² = 20² + (2×20 + 1) = 400 + 41."),
    q("How many natural numbers lie between 10² and 11²?",
      ["10", "19", "20", "21"], 2, "There are 2n numbers between n² and (n+1)², so 20."),
    q("The positive square root of 144 is",
      ["11", "12", "14", "16"], 1, "12 × 12 = 144."),
    q("Every positive perfect square has",
      ["one integer square root", "two integer square roots", "no integer square root", "three integer square roots"], 1,
      "Both +k and −k square to k²."),
    q("324 = 2² × 3⁴. √324 is",
      ["16", "18", "36", "12"], 1, "√324 = 2 × 3² = 18."),
    q("A number is a perfect square if, in its prime factorisation,",
      ["every exponent is odd", "every exponent is even", "there is only one prime", "the number is even"], 1,
      "Even exponents allow the factors to be split into two identical groups."),
    q("A number is a perfect cube if, in its prime factorisation,",
      ["every exponent is even", "every exponent is a multiple of 3", "every exponent is 1", "the number ends with 0"], 1,
      "Each prime must appear in groups of three."),
    q("∛729 equals",
      ["7", "8", "9", "27"], 2, "9 × 9 × 9 = 729."),
    q("The cube of an odd number is",
      ["even", "odd", "a square always", "ending with 2"], 1, "Odd × odd × odd is odd."),
    q("The cube of a 2-digit number cannot have",
      ["4 digits", "5 digits", "6 digits", "3 digits"], 3,
      "10³ = 1000, which already has 4 digits."),
    q("1729 equals",
      ["1³ + 12³ only", "9³ + 10³ only", "1³ + 12³ and 9³ + 10³", "7³ + 10³"], 2,
      "1729 is the Hardy–Ramanujan number: 1 + 1728 = 729 + 1000 = 1729."),
    q("The side of a square of area 196 cm² is",
      ["12 cm", "13 cm", "14 cm", "16 cm"], 2, "√196 = 14 cm."),
    q("The edge of a cube of volume 512 cm³ is",
      ["6 cm", "7 cm", "8 cm", "9 cm"], 2, "8³ = 512."),
    q("Which number is not a perfect square?",
      ["1089", "1024", "2025", "2032"], 3, "2032 ends with 2, so it cannot be a square."),
    q("The smallest number by which 12 must be multiplied to make a square is",
      ["2", "3", "6", "12"], 1, "12 = 2² × 3, so multiply by 3 to get 36."),
    q("The smallest number by which 4 must be multiplied to make a cube is",
      ["2", "4", "8", "16"], 0, "4 = 2², so multiply by 2 to get 8 = 2³."),
    q("√2.25 equals",
      ["0.15", "1.5", "2.5", "1.25"], 1, "1.5 × 1.5 = 2.25."),
    q("The square of an even number is",
      ["odd", "even", "prime", "ending with 5"], 1, "Even × even is even."),
    q("If a number ends with 5, its square ends with",
      ["0", "5", "25 only written as 5", "1"], 1, "Numbers ending with 5 have squares ending with 25, so the units digit is 5."),
    q("1³ + 2³ + 3³ equals",
      ["6", "36", "14", "18"], 1, "1 + 8 + 27 = 36, which is also (1+2+3)²."),
    q("The cube root of 1000 is",
      ["10", "100", "30", "20"], 0, "10³ = 1000."),
    q("Between 1 and 100 there are how many perfect squares?",
      ["9", "10", "11", "8"], 1, "1² through 10², so 10 squares."),
    q("The units digit of 17² is",
      ["1", "7", "9", "4"], 2, "7² = 49, so the units digit is 9."),
    q("Which statement is true?",
      ["Every number ending with 6 is a square", "A square can end with 3", "If a number ends with 7 it is not a square", "Cubes cannot end with 8"], 2,
      "Ending with 7 rules a square out. Cubes can end with 8, as 2³ = 8."),
    q("The value of 11³ is",
      ["121", "1111", "1331", "1221"], 2, "11 × 11 × 11 = 1331."),
]

SQUARE_TEST = [
    q("Which number is a perfect square?",
      ["200", "225", "250", "275"], 1, "15² = 225."),
    q("The sum 1 + 3 + 5 + 7 + 9 equals",
      ["16", "25", "36", "20"], 1, "Five odd numbers sum to 5² = 25."),
    q("√576 equals",
      ["22", "24", "26", "28"], 1, "24² = 576."),
    q("∛2197 equals",
      ["11", "12", "13", "17"], 2, "13³ = 2197."),
    q("The smallest multiplier that makes 18 a perfect square is",
      ["2", "3", "6", "9"], 0, "18 = 2 × 3², so multiply by 2 to get 36."),
    q("A cube number can end with",
      ["only 0, 1, 8", "any digit from 0 to 9", "only even digits", "never 7"], 1,
      "Unlike squares, cubes may end with any digit."),
    q("How many natural numbers lie between 7² and 8²?",
      ["7", "13", "14", "15"], 2, "2 × 7 = 14."),
    q("The edge of a cube whose volume is 729 cm³ is",
      ["7 cm", "8 cm", "9 cm", "27 cm"], 2, "9³ = 729."),
    q("Which is the Hardy–Ramanujan number?",
      ["1728", "1729", "4104 only", "1000"], 1, "1729 = 1³ + 12³ = 9³ + 10³."),
    q("If 35² = 1225, then 36² is",
      ["1225 + 35", "1225 + 36", "1225 + 71", "1225 + 72"], 2,
      "Add the 36th odd number, 71."),
]


def worksheet_light():
    return {
        "basic": {
            "mcq": LIGHT_MCQ[:6],
            "fill": [
                "The angle of incidence is equal to the angle of ______.",
                "The centre of the reflecting surface of a spherical mirror is called the ______.",
                "For a spherical mirror of small aperture, R = ______ f.",
                "The SI unit of power of a lens is the ______.",
                "Light bends ______ the normal when it enters glass from air.",
            ],
            "tf": [
                "A convex mirror can form a real image of a real object.",
                "The object distance u is negative in the NCERT convention.",
                "A plane mirror forms a real image.",
                "The focal length of a concave lens is negative.",
                "1 dioptre is the power of a lens of focal length 1 cm.",
            ],
            "match": [
                ["Concave mirror", "f is negative"],
                ["Convex lens", "f is positive"],
                ["n = c/v", "Absolute refractive index"],
                ["P = 1/f", "Power of a lens"],
            ],
            "vsa": [
                "Define the principal focus of a concave mirror.",
                "Name the mirror used as a rear-view mirror.",
                "Write the mirror formula.",
                "What is refraction of light?",
            ],
            "short": [
                "State the two laws of reflection.",
                "List two uses of a concave mirror.",
                "Why does a pencil partly in water look bent?",
                "Define 1 dioptre.",
            ],
            "long": [
                "Describe the New Cartesian sign convention for spherical mirrors.",
                "Draw a labelled ray diagram for an object beyond C of a concave mirror. State the nature of the image.",
            ],
            "numerical": [
                "The radius of curvature of a spherical mirror is 20 cm. Find its focal length.",
                "Find the power of a convex lens of focal length 50 cm.",
            ],
            "application": [
                "Why can a small convex mirror show a tall building?",
                "A solar cooker uses a concave reflector. Why?",
            ],
            "hots": [
                "An object is moved from infinity towards a convex mirror. How does the image change?",
            ],
            "case": [
                "A driver looks at a convex wing mirror and sees a car behind. The image is erect and small. (a) Why is the image erect? (b) Why is a convex mirror preferred to a plane mirror? (c) Is the focal length positive or negative?",
            ],
        },
        "intermediate": {
            "mcq": LIGHT_MCQ[6:12],
            "fill": [
                "Magnification of a mirror is m = ______.",
                "The lens formula is 1/v − 1/u = ______.",
                "Absolute refractive index n = ______.",
            ],
            "tf": [
                "For a lens, m = v/u.",
                "A ray along the normal to a glass slab is laterally displaced.",
                "Powers of thin lenses in contact are added algebraically.",
            ],
            "match": [
                ["Object at F of concave mirror", "Image at infinity"],
                ["Object between O and F of convex lens", "Virtual enlarged image"],
                ["Concave lens", "Always virtual diminished image"],
            ],
            "vsa": [
                "Write the relation between m, v and u for a lens.",
                "Give the sign of f for a convex mirror.",
            ],
            "short": [
                "Distinguish a real image from a virtual image.",
                "State Snell's law.",
                "Why is the emergent ray from a glass slab parallel to the incident ray?",
            ],
            "long": [
                "Explain image formation by a convex lens for an object between F and 2F. Include a ray diagram description.",
                "Describe refraction through a rectangular glass slab.",
            ],
            "numerical": [
                "An object 3 cm high is 30 cm in front of a concave mirror of focal length 20 cm. Find v, m and h′.",
                "A convex lens has f = 16 cm. An object is 24 cm from the lens. Find v and m.",
                "Light goes from air to glass, n = 1.50, i = 30°. Find r.",
            ],
            "application": [
                "An optician writes +2.0 D. What kind of lens is this, and what is its focal length?",
            ],
            "hots": [
                "A concave mirror forms a three-times magnified real image of an object 10 cm in front of it. Where is the image?",
            ],
            "case": [
                "Meera places a candle 24 cm from a convex lens of focal length 16 cm and catches a sharp image on a screen. (a) Find v. (b) Is the image erect or inverted? (c) If the candle is 2 cm tall, how tall is the image?",
            ],
        },
        "advanced": {
            "mcq": LIGHT_MCQ[12:18],
            "fill": [
                "If n = 1.5, the speed of light in the medium is ______ m/s, taking c = 3 × 10^8 m/s.",
                "For a mirror, m = −2 means the image is ______ times the object and inverted.",
            ],
            "tf": [
                "If m is positive for a mirror, the image is virtual.",
                "A concave lens can form a real image of a real object.",
            ],
            "match": [
                ["+4 D", "f = +25 cm"],
                ["−2 D", "f = −50 cm"],
                ["n = 1.33", "approximate refractive index of water"],
            ],
            "vsa": [
                "A lens has power −2.5 D. Find f in metres.",
            ],
            "short": [
                "Show that a convex mirror always gives |m| < 1 for a real object at a finite distance.",
                "Find the net power of lenses +1.5 D and −0.5 D in contact.",
            ],
            "long": [
                "An object is placed 20 cm from a concave lens of focal length 12 cm. Find the image position, nature and magnification. Show every sign.",
            ],
            "numerical": [
                "A convex mirror has R = 2.4 m. A scooter is 3.6 m away. Find v and m.",
                "A concave lens has f = 20 cm and the object is 20 cm away. Find v and m.",
                "Find r when light goes from air to water, n = 1.33, i = 45°.",
            ],
            "application": [
                "A camera uses a convex lens to form a real image on a sensor. Where must the object lie relative to F?",
            ],
            "hots": [
                "Two thin lenses of focal lengths 20 cm and −50 cm are placed in contact. Find the power and focal length of the combination.",
            ],
            "case": [
                "In a lab, parallel rays from a distant window form a sharp image 15 cm from a convex lens. (a) What is f? (b) What is P? (c) Where is the image of an object placed 30 cm from the lens? (d) Find m.",
            ],
        },
    }


def worksheet_square():
    return {
        "basic": {
            "mcq": SQUARE_MCQ[:6],
            "fill": [
                "The square of 9 is ______.",
                "The cube of 5 is ______.",
                "A perfect square cannot end with the digit 2, 3, 7 or ______.",
                "The positive square root of 64 is ______.",
                "The cube root of 27 is ______.",
            ],
            "tf": [
                "Every number ending with 6 is a perfect square.",
                "The cube of an odd number is odd.",
                "1 is both a square and a cube.",
                "A square can end with exactly three zeros.",
                "√81 = 9.",
            ],
            "match": [
                ["16", "4²"],
                ["125", "5³"],
                ["√49", "7"],
                ["∛8", "2"],
            ],
            "vsa": [
                "Define a perfect square.",
                "Write the first five perfect cubes.",
                "What is the units digit of 14²?",
                "Find √121.",
            ],
            "short": [
                "Why is 26 not a perfect square?",
                "Show that 1 + 3 + 5 + 7 = 16.",
                "Find the side of a square of area 81 cm².",
            ],
            "long": [
                "Explain how prime factorisation shows whether a number is a perfect square. Use 324 as your example.",
                "Describe the pattern of sums of odd numbers that gives square numbers.",
            ],
            "numerical": [
                "Find 18².",
                "Find 7³.",
                "Find √196.",
            ],
            "application": [
                "A square tile has area 225 cm². Find its side.",
            ],
            "hots": [
                "How many natural numbers lie between 9² and 10²?",
            ],
            "case": [
                "A locker puzzle opens only lockers whose numbers are squares. (a) Is locker 36 open? (b) Is locker 40 open? (c) Why do square lockers stay open?",
            ],
        },
        "intermediate": {
            "mcq": SQUARE_MCQ[6:12],
            "fill": [
                "The nth odd number is ______.",
                "If 15² = 225, then 16² = 225 + ______.",
                "1729 = 1³ + 12³ = 9³ + ______.",
            ],
            "tf": [
                "The cube of a 2-digit number can have 3 digits.",
                "∛1000 = 10.",
                "If every prime exponent is even, the number is a square.",
            ],
            "match": [
                ["Even exponents", "Perfect square"],
                ["Exponents multiple of 3", "Perfect cube"],
                ["varga", "Square"],
                ["ghana", "Cube"],
            ],
            "vsa": [
                "Find ∛64.",
                "Is 200 a perfect square? Give a reason.",
            ],
            "short": [
                "Find √2025 by prime factorisation.",
                "Estimate √50 to the nearest integer.",
                "Find the smallest number by which 24 must be multiplied to make a square.",
            ],
            "long": [
                "Find whether 1156 is a perfect square using prime factors, and find its square root.",
                "Explain how to find a cube root by grouping prime factors in triplets. Use 3375.",
            ],
            "numerical": [
                "Find ∛13824.",
                "Find the smallest multiplier that makes 648 a square, and the square root of the product.",
                "A cube has volume 512 cm³. Find its edge.",
            ],
            "application": [
                "A cubical vessel has volume 1331 cm³. Find the length of its inner edge.",
            ],
            "hots": [
                "Find the smallest square number divisible by 4, 9 and 10.",
            ],
            "case": [
                "Ravi must pack 216 small cubes into one large cube. (a) What is the edge of the large cube? (b) How many small cubes lie on one face? (c) Is 216 also a square?",
            ],
        },
        "advanced": {
            "mcq": SQUARE_MCQ[12:18],
            "fill": [
                "The next taxicab number after 1729 is 4104 = 2³ + 16³ = ______³ + ______³.",
                "√180 to the nearest integer is ______.",
            ],
            "tf": [
                "There is no perfect cube that ends with 8.",
                "The cube of a 2-digit number may have seven digits.",
            ],
            "match": [
                ["4104", "2³ + 16³ = 9³ + 15³"],
                ["13832", "18³ + 20³ = 2³ + 24³"],
                ["36²", "1296"],
            ],
            "vsa": [
                "Guess ∛1331 without full factorisation.",
            ],
            "short": [
                "Find the smallest number by which 1323 must be multiplied to make a cube.",
                "Show that 500 is not a perfect cube.",
            ],
            "long": [
                "Without listing all squares, estimate √250 and justify the estimate.",
                "Compare 67³ − 66³ with 67² − 66² and explain which is greater.",
            ],
            "numerical": [
                "Find √1764.",
                "Find the smallest multiplier that makes 9408 a square, and the square root of the product.",
                "Find ∛10648.",
            ],
            "application": [
                "A square handkerchief of integer side must be cut from a cloth of area 125 cm². What is the largest possible integer side?",
            ],
            "hots": [
                "The successive differences of cubes become constant at which level? Compute the first three levels for 1, 8, 27, 64, 125.",
            ],
            "case": [
                "A designer wants a square mosaic of 2025 small tiles. (a) How many tiles lie on one side? (b) If 2025 tiles are rearranged, can they form a cube? (c) What is the units digit of 45²?",
            ],
        },
    }


def homework_light():
    return {
        "homework": [
            "Draw ray diagrams for a concave mirror when the object is (i) beyond C (ii) between P and F.",
            "An object is 18 cm in front of a convex mirror of focal length 12 cm. Find v and m.",
            "A convex lens of power +5 D is used as a magnifying glass. Find its focal length in centimetres.",
            "Light goes from air into a liquid with n = 1.25. If i = 40°, find r.",
            "Write four exam points on sign convention.",
        ],
        "extra": [
            "A needle is placed 50 cm from a convex lens and a real image of the same size forms on the other side. Find the object distance, f and P. (Hint: |m| = 1 and the image is real.)",
            "Explain why the letters under a glass slab appear raised.",
        ],
    }


def homework_square():
    return {
        "homework": [
            "List all perfect squares between 50 and 150.",
            "Find √1089 by prime factorisation.",
            "Find ∛2744.",
            "Find the smallest number by which 180 must be multiplied to make a cube.",
            "A square garden has area 441 m². Find the cost of fencing it at ₹20 per metre.",
        ],
        "extra": [
            "Show that 4104 = 2³ + 16³ = 9³ + 15³.",
            "Find how many cubes there are between 100 and 1000.",
        ],
    }


def attach(path: Path, mcq, test, worksheet, homework):
    data = json.loads(path.read_text())
    data["mcq"] = mcq
    data["test"] = test
    data["worksheet"] = worksheet
    data["homework"] = homework
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print(f"Updated {path} with {len(mcq)} MCQs and {len(test)} test items")


def main():
    # Independent checks for a few worksheet numericals
    assert 20 / 2 == 10
    assert 1 / 0.50 == 2
    v = 1 / (1 / -15 - 1 / -20)
    assert abs(v + 60) < 1e-9
    assert 15 ** 2 == 225
    assert 13 ** 3 == 2197
    assert 24 ** 2 == 576
    assert 45 ** 2 == 2025
    assert round(math.sqrt(180)) == 13
    attach(ROOT / "content/C10-PHY-CH09/chapter.json", LIGHT_MCQ, LIGHT_TEST, worksheet_light(), homework_light())
    attach(ROOT / "content/C8-MATH-P1-CH01/chapter.json", SQUARE_MCQ, SQUARE_TEST, worksheet_square(), homework_square())


if __name__ == "__main__":
    main()
