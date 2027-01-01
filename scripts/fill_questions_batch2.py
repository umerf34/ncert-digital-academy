#!/usr/bin/env python3
"""Fill question banks for Class 10 Physics chapters 10, 11 and 12."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def q(text, options, answer, explanation):
    assert 0 <= answer < len(options)
    return {"q": text, "options": options, "answer": answer, "explanation": explanation}


def bank(items):
    assert len(items) >= 30
    return items


EYE_MCQ = bank([
    q("The light-sensitive screen of the eye is the", ["cornea", "iris", "retina", "pupil"], 2, "The eye lens forms the image on the retina."),
    q("Most refraction of light entering the eye occurs at the", ["retina", "cornea", "optic nerve", "iris"], 1, "The outer surface of the cornea provides most of the refraction."),
    q("The ability of the eye lens to change its focal length is called", ["dispersion", "accommodation", "scattering", "twinkling"], 1, "Ciliary muscles change the lens curvature."),
    q("The near point of a normal young adult eye is about", ["25 m", "2.5 cm", "25 cm", "infinity"], 2, "Least distance of distinct vision is about 25 cm."),
    q("The far point of a normal eye is", ["25 cm", "1 m", "infinity", "2.3 cm"], 2, "A normal eye can focus parallel rays from a distant object."),
    q("Myopia is also called", ["far-sightedness", "near-sightedness", "cataract", "presbyopia"], 1, "A myopic person sees nearby objects clearly."),
    q("In myopia, the image of a distant object forms", ["on the retina", "in front of the retina", "behind the retina", "on the cornea"], 1, "The eye converges the rays too strongly or the eyeball is too long."),
    q("Myopia is corrected by a", ["convex lens", "concave lens", "bifocal lens only", "plane glass"], 1, "A concave lens diverges the rays so the image falls on the retina."),
    q("Hypermetropia is corrected by a", ["concave lens", "convex lens", "concave mirror", "prism"], 1, "A convex lens gives the extra converging power needed for near objects."),
    q("Presbyopia is mainly due to", ["infection", "weakening of ciliary muscles with age", "colour blindness", "a prism in the eye"], 1, "Accommodation decreases with age."),
    q("A bifocal lens has", ["two convex parts only", "an upper concave part and a lower convex part", "two prisms", "no power"], 1, "The upper part helps distant vision and the lower part helps near vision."),
    q("The power of a lens is", ["P = f", "P = 1/f with f in metres", "P = 1/f with f in centimetres", "P = 2f"], 1, "Power is the reciprocal of focal length in metres."),
    q("A lens of power −2.0 D has focal length", ["+0.50 m", "−0.50 m", "−2.0 m", "+2.0 m"], 1, "f = 1/P = −0.50 m."),
    q("The splitting of white light into colours is", ["reflection", "dispersion", "scattering only", "diffusion"], 1, "Dispersion occurs because different colours bend by different amounts."),
    q("In a glass prism, the colour that bends most is", ["red", "yellow", "green", "violet"], 3, "Violet has the smallest wavelength and bends most."),
    q("The sequence of colours in a spectrum is remembered as", ["ROYGBIV", "VIBGYOR", "RGB", "CMYK"], 1, "Violet to red is VIBGYOR."),
    q("A rainbow is formed by", ["only reflection", "dispersion by water droplets", "only scattering", "the eye lens"], 1, "Droplets refract, disperse, reflect and refract sunlight."),
    q("To see a rainbow, the Sun should be", ["in front of the observer", "behind the observer", "overhead at noon only", "below the horizon"], 1, "The rainbow forms opposite the Sun."),
    q("Twinkling of stars is due to", ["scattering only", "atmospheric refraction", "dispersion in the eye", "the vacuum of space"], 1, "Starlight is refracted by unsteady layers of air."),
    q("Planets do not twinkle because they", ["emit no light", "are extended sources", "are hotter than stars", "have no atmosphere"], 1, "Brightness changes from many points average out."),
    q("The clear sky looks blue because of", ["dispersion in rain only", "scattering of shorter wavelengths", "reflection from the ocean only", "the colour of air molecules"], 1, "Fine particles scatter blue light more strongly than red."),
    q("If Earth had no atmosphere, the sky would look", ["blue", "red", "dark", "green"], 2, "There would be no scattering of sunlight."),
    q("The Tyndall effect is", ["a defect of vision", "scattering that makes a beam visible", "a type of mirror", "AC current"], 1, "Colloidal particles scatter light and reveal the path of the beam."),
    q("Danger signal lights are red because red light is", ["scattered most", "scattered least", "absorbed by the eye", "ultraviolet"], 1, "Longer wavelengths scatter less, so red remains visible in fog."),
    q("Cataract is", ["a prism defect", "clouding of the eye lens", "a type of myopia only", "twinkling"], 1, "The lens becomes milky; surgery can restore vision."),
    q("The pupil controls", ["the colour of the iris", "the amount of light entering the eye", "the focal length only", "dispersion"], 1, "The iris changes the size of the pupil."),
    q("A person who cannot see beyond 2 m has far point", ["infinity", "2 m", "25 cm", "2 cm"], 1, "The far point is the farthest clear-vision distance."),
    q("The correcting lens for a far point of 2 m has power", ["+0.5 D", "−0.5 D", "+2 D", "−2 D"], 1, "f = −2 m, P = −0.5 D."),
    q("Hypermetropia means the near point is", ["exactly 25 cm", "farther than 25 cm", "at infinity", "zero"], 1, "Nearby objects must be held farther away."),
    q("Ciliary muscles change the", ["size of the retina", "curvature of the eye lens", "colour of the iris", "length of the optic nerve"], 1, "They control accommodation."),
    q("White light can be recovered from a spectrum by", ["a plane mirror only", "an inverted second prism", "a concave lens only", "scattering"], 1, "Newton recombined the colours with a second prism."),
    q("Atmospheric refraction makes the Sun visible", ["only at noon", "about 2 minutes before actual sunrise", "only at night", "never"], 1, "Refraction lifts the apparent position of the Sun."),
])

EYE_TEST = [
    q("The image formed on the retina is", ["virtual and erect", "real and inverted", "real and erect", "virtual and inverted"], 1, "The eye lens forms a real inverted image."),
    q("Myopia is corrected using a lens of power", ["positive", "negative", "zero", "infinite"], 1, "A concave lens has negative power."),
    q("A lens of power +4.0 D has focal length", ["+25 cm", "−25 cm", "+4 cm", "+40 cm"], 0, "f = 1/4 = 0.25 m = 25 cm."),
    q("The colour that bends least in a prism is", ["violet", "blue", "red", "indigo"], 2, "Red bends least."),
    q("Stars twinkle but planets do not mainly because stars", ["are point sources", "are hotter", "are blue", "have no light"], 0, "A star is nearly a point source."),
    q("The near point of a normal eye is about", ["25 cm", "25 m", "2.5 cm", "infinity"], 0, "Least distance of distinct vision."),
    q("Hypermetropia is corrected by a", ["concave lens", "convex lens", "plane mirror", "glass slab"], 1, "A convex lens is converging."),
    q("The sky appears dark to an astronaut because", ["space has no scattering atmosphere around the observer", "the Sun is off", "stars stop shining", "the eye fails"], 0, "Scattering needs an atmosphere."),
    q("VIBGYOR starts with", ["red", "violet", "green", "yellow"], 1, "Violet is at the most-bent end."),
    q("Power −0.5 D corresponds to focal length", ["−2.0 m", "+2.0 m", "−0.5 m", "+0.5 m"], 0, "f = 1/P = −2.0 m."),
]

ELEC_MCQ = bank([
    q("Electric current is", ["charge × time", "rate of flow of charge", "work per charge", "force per charge"], 1, "I = Q/t."),
    q("The SI unit of current is the", ["volt", "ohm", "ampere", "watt"], 2, "1 A = 1 C/s."),
    q("Potential difference is", ["charge per second", "work done per unit charge", "current × time", "resistance × time"], 1, "V = W/Q."),
    q("The SI unit of potential difference is the", ["ampere", "volt", "ohm", "coulomb"], 1, "1 V = 1 J/C."),
    q("Ohm's law is", ["V = I/R", "V = IR", "I = VR", "R = VI"], 1, "At constant temperature, V = IR."),
    q("The SI unit of resistance is the", ["volt", "ampere", "ohm", "watt"], 2, "1 Ω = 1 V/A."),
    q("An ammeter is connected", ["in parallel", "in series", "across the battery only", "to earth only"], 1, "It must carry the current being measured."),
    q("A voltmeter is connected", ["in series", "in parallel", "in the fuse only", "to the earth wire only"], 1, "It measures potential difference across a component."),
    q("Resistance of a wire increases when", ["length decreases", "length increases", "area increases", "temperature of a metal decreases always"], 1, "R = ρl/A."),
    q("If the area of cross-section is doubled, resistance", ["doubles", "halves", "stays the same", "becomes zero"], 1, "R is inversely proportional to A."),
    q("Resistivity is a property of the", ["length only", "material", "battery", "switch"], 1, "ρ depends on the material and temperature."),
    q("In a series combination, the current", ["is different in each resistor", "is the same in each resistor", "is zero", "is infinite"], 1, "There is only one path."),
    q("Series resistance of 2 Ω and 3 Ω is", ["1.2 Ω", "5 Ω", "6 Ω", "0.5 Ω"], 1, "R = 2 + 3 = 5 Ω."),
    q("Parallel resistance of 3 Ω and 6 Ω is", ["9 Ω", "2 Ω", "3 Ω", "18 Ω"], 1, "1/R = 1/3 + 1/6 = 1/2, so R = 2 Ω."),
    q("Household appliances are connected in", ["series", "parallel", "a single loop only", "open circuit"], 1, "Each appliance gets the supply voltage and can work independently."),
    q("Joule heating is given by", ["H = IR", "H = I²Rt", "H = I/R", "H = V/I"], 1, "Heat depends on the square of current."),
    q("Electric power P equals", ["V/I", "VI", "V + I", "I/V"], 1, "P = VI."),
    q("The SI unit of power is the", ["joule", "watt", "ohm", "coulomb"], 1, "1 W = 1 J/s."),
    q("1 kWh equals", ["3.6 × 10^6 J", "360 J", "1000 J", "3.6 J"], 0, "1 kW × 1 h = 1000 × 3600 J."),
    q("A fuse works because of", ["magnetic effect only", "heating effect", "chemical effect only", "refraction"], 1, "Excess current heats and melts the fuse wire."),
    q("If V = 12 V and R = 4 Ω, I is", ["3 A", "48 A", "0.33 A", "8 A"], 0, "I = V/R = 3 A."),
    q("A 220 V, 0.50 A bulb has power", ["110 W", "440 W", "220 W", "0.5 W"], 0, "P = VI = 110 W."),
    q("Nichrome is used in heating elements because it has", ["very low resistivity", "high resistivity and high melting point", "zero resistance", "no heating effect"], 1, "It converts electrical energy into heat without melting easily."),
    q("The device that measures current is the", ["voltmeter", "ammeter", "galvanometer used only as a compass", "rheostat"], 1, "An ammeter measures current."),
    q("If current is doubled and resistance is unchanged, heat in the same time becomes", ["double", "four times", "half", "unchanged"], 1, "H is proportional to I²."),
    q("Commercial unit of electrical energy is the", ["watt", "kilowatt hour", "ohm", "ampere"], 1, "Meters record energy in kWh."),
    q("Ohm's law holds when", ["temperature changes freely", "temperature is constant", "the wire melts", "current is zero only"], 1, "Resistance of a metal depends on temperature."),
    q("A graph of V against I for an ohmic conductor is", ["a circle", "a straight line through the origin", "a parabola", "a horizontal line always"], 1, "V is proportional to I."),
    q("Two 4 Ω resistors in parallel have equivalent resistance", ["8 Ω", "2 Ω", "4 Ω", "16 Ω"], 1, "1/R = 1/4 + 1/4 = 1/2, R = 2 Ω."),
    q("Power can also be written as", ["I²R", "I/R", "R/I", "V/R"], 0, "P = I²R = V²/R = VI."),
    q("If 2 C of charge flows in 4 s, current is", ["8 A", "0.5 A", "2 A", "4 A"], 1, "I = Q/t = 0.5 A."),
    q("A short thick copper wire has resistance that is", ["very high", "very low", "infinite", "negative"], 1, "Copper has low resistivity, and a thick short wire has small R."),
])

ELEC_TEST = [
    q("I = Q/t. If Q = 10 C and t = 2 s, I is", ["5 A", "20 A", "0.2 A", "12 A"], 0, "10/2 = 5 A."),
    q("V = 6 V and I = 2 A. R is", ["3 Ω", "12 Ω", "8 Ω", "4 Ω"], 0, "R = V/I = 3 Ω."),
    q("Three 2 Ω resistors in series have total resistance", ["2 Ω", "6 Ω", "0.67 Ω", "8 Ω"], 1, "2+2+2 = 6 Ω."),
    q("H = I²Rt. I = 2 A, R = 5 Ω, t = 10 s. H is", ["100 J", "200 J", "50 J", "20 J"], 1, "4 × 5 × 10 = 200 J."),
    q("A 500 W heater used for 2 h uses", ["1 kWh", "0.5 kWh", "2 kWh", "500 kWh"], 0, "0.5 kW × 2 h = 1 kWh."),
    q("1 kWh in joules is", ["3.6 × 10^6", "3.6 × 10^3", "1000", "3600"], 0, "Definition of the commercial unit."),
    q("An ammeter has", ["high resistance", "low resistance", "infinite resistance", "no terminals"], 1, "It should not change the circuit current much."),
    q("Parallel combination of 4 Ω and 4 Ω is", ["8 Ω", "2 Ω", "4 Ω", "1 Ω"], 1, "Equal resistors in parallel: half."),
    q("P = VI. V = 220 V, I = 0.5 A. P is", ["110 W", "440 W", "220.5 W", "0.5 W"], 0, "220 × 0.5 = 110 W."),
    q("Doubling the length of a wire, with area fixed,", ["halves R", "doubles R", "does not change R", "makes R zero"], 1, "R is proportional to length."),
]

MAG_MCQ = bank([
    q("Magnetic field lines outside a bar magnet run from", ["south to north", "north to south", "east to west", "the centre outward only"], 1, "By convention, field lines leave the north pole and enter the south pole outside the magnet."),
    q("Magnetic field lines", ["cross each other", "never cross", "are always straight", "start at infinity only"], 1, "Crossing would mean two directions at one point."),
    q("Crowded field lines mean the field is", ["weaker", "stronger", "zero", "electric"], 1, "The density of lines shows field strength."),
    q("A compass needle is", ["a charged rod", "a small magnet", "a fuse", "a solenoid only"], 1, "It aligns with the magnetic field."),
    q("A current-carrying wire produces", ["only heat", "a magnetic field", "only light", "no field"], 1, "Oersted's observation."),
    q("Field lines around a straight current-carrying wire are", ["straight lines", "concentric circles", "parabolas", "random dots"], 1, "The field circles the wire."),
    q("The right-hand thumb rule gives", ["force on a wire", "direction of magnetic field due to current", "resistance", "power"], 1, "Thumb: current; fingers: field."),
    q("A solenoid carrying current behaves like a", ["charged sphere", "bar magnet", "fuse", "lens"], 1, "One end acts as north and the other as south."),
    q("The field inside a long solenoid is", ["zero", "nearly uniform", "circular only", "always changing randomly"], 1, "Field lines inside are nearly parallel."),
    q("An electromagnet often has a core of", ["wood", "soft iron", "glass", "rubber"], 1, "Soft iron is strongly magnetised and demagnetised easily."),
    q("Fleming's left-hand rule gives the direction of", ["magnetic field due to a wire", "force on a current-carrying conductor", "current in a cell", "induced charge only"], 1, "Forefinger field, middle finger current, thumb force."),
    q("In Fleming's left-hand rule, the forefinger shows", ["current", "magnetic field", "force", "voltage"], 1, "Field direction."),
    q("The force on a current-carrying conductor is largest when current and field are", ["parallel", "perpendicular", "at 0°", "unrelated"], 1, "The force is maximum at 90°."),
    q("Direct current", ["reverses every second", "flows in one direction", "has frequency 50 Hz always", "exists only in magnets"], 1, "DC does not reverse."),
    q("Alternating current", ["flows only one way", "reverses direction periodically", "is produced only by a cell", "has zero frequency"], 1, "AC changes direction periodically."),
    q("Frequency of domestic AC in India is", ["60 Hz", "50 Hz", "220 Hz", "5 Hz"], 1, "Indian mains is 50 Hz."),
    q("Time period of 50 Hz AC is", ["50 s", "0.02 s", "0.5 s", "2 s"], 1, "T = 1/f = 0.02 s."),
    q("Potential difference between live and neutral in India is", ["5 V", "220 V", "50 V", "15 V"], 1, "Domestic supply is 220 V."),
    q("The earth wire is usually", ["red", "green", "black", "blue only"], 1, "Green insulation is used for earth."),
    q("Appliances in a house are connected in", ["series", "parallel", "open circuit", "a single fuse only"], 1, "Each appliance then gets 220 V."),
    q("A fuse is connected in the", ["earth wire only", "live wire", "neutral only always", "appliance body only"], 1, "It must break the live supply if current is too high."),
    q("A short circuit happens when", ["the switch is open", "live and neutral touch directly", "the earth wire is connected", "the voltage is 220 V normally"], 1, "Resistance becomes very small and current becomes very large."),
    q("Overloading can be caused by", ["one low-power bulb", "too many appliances on one socket", "an open switch", "a compass"], 1, "The total current exceeds the rating."),
    q("A 15 A circuit is used for", ["only a night lamp", "heavy appliances such as a geyser", "the earth wire", "a compass"], 1, "Higher current rating for high-power devices."),
    q("Earthing protects the user because the metal body is kept at", ["220 V", "earth potential", "50 Hz", "infinite potential"], 1, "Leakage current flows to earth instead of through the user."),
    q("If current in a wire is reversed, the magnetic field", ["stays the same", "reverses", "becomes zero", "becomes electric"], 1, "Field direction depends on current direction."),
    q("MRI uses", ["only lenses", "magnetic fields of the body", "only fuses", "dispersion"], 1, "Magnetic resonance imaging."),
    q("The motor, generator and electromagnetic induction are", ["the only exam topics", "formative only in CBSE 2026-27", "not in NCERT", "chemistry topics"], 1, "They remain in the book but are formative for the year-end exam."),
    q("Like magnetic poles", ["attract", "repel", "have no effect", "become electric"], 1, "North-north or south-south repel."),
    q("A 1000 W, 220 V appliance draws about", ["4.55 A", "220 A", "1000 A", "0.22 A"], 0, "I = P/V ≈ 4.55 A."),
    q("A 2 kW oven on 220 V draws about", ["9.09 A", "2 A", "220 A", "5 A exactly"], 0, "2000/220 ≈ 9.09 A, so a 5 A circuit is unsuitable."),
    q("Field lines form", ["open curves that stop in space", "closed curves", "only straight lines", "squares"], 1, "Inside the magnet they continue from south to north."),
])

MAG_TEST = [
    q("T = 1/f. For f = 50 Hz, T is", ["0.02 s", "50 s", "0.5 s", "2 s"], 0, "1/50 = 0.02 s."),
    q("Right-hand thumb rule: the thumb shows", ["field", "current", "force", "voltage"], 1, "Thumb points along the current."),
    q("Fleming's left-hand rule uses the", ["right hand", "left hand", "both feet", "a compass only"], 1, "It is the left-hand rule."),
    q("Domestic supply in India is", ["DC 50 V", "AC 220 V, 50 Hz", "AC 5 V", "DC 220 V"], 1, "Standard Indian mains."),
    q("The earth wire is", ["live", "a safety wire", "the fuse itself", "always red"], 1, "It reduces shock risk."),
    q("A fuse melts due to", ["dispersion", "heating by excess current", "refraction", "twinkling"], 1, "Joule heating."),
    q("Inside a long solenoid the field is", ["zero", "nearly uniform", "only circular", "random"], 1, "Like a bar magnet inside."),
    q("I = P/V. P = 2200 W, V = 220 V. I is", ["10 A", "1 A", "220 A", "0.1 A"], 0, "2200/220 = 10 A."),
    q("Motor and generator in CBSE 2026-27 are", ["summative only", "formative only", "deleted from NCERT", "maths topics"], 1, "Formative assessment only."),
    q("Field lines", ["cross at poles", "never intersect", "are imaginary so they may cross", "exist only in wires"], 1, "Two directions at one point are impossible."),
]


def worksheet(mcq, fills, tfs, matches, extras):
    def level(slice_mcq, fill, tf, match, extra):
        return {
            "mcq": slice_mcq,
            "fill": fill,
            "tf": tf,
            "match": match,
            "vsa": extra["vsa"],
            "short": extra["short"],
            "long": extra["long"],
            "numerical": extra["numerical"],
            "application": extra["application"],
            "hots": extra["hots"],
            "case": extra["case"],
        }
    return {
        "basic": level(mcq[:6], fills[0], tfs[0], matches[0], extras[0]),
        "intermediate": level(mcq[6:12], fills[1], tfs[1], matches[1], extras[1]),
        "advanced": level(mcq[12:18], fills[2], tfs[2], matches[2], extras[2]),
    }


EYE_WS = worksheet(
    EYE_MCQ,
    [["The image in the eye is formed on the ______.", "Changing the focal length of the eye lens is called ______.", "The near point of a normal eye is about ______ cm.", "Myopia is corrected by a ______ lens.", "______ bends most in a prism."],
     ["Splitting of white light is called ______.", "Hypermetropia is corrected by a ______ lens.", "The blue sky is due to ______."],
     ["A far point of 2.0 m needs a lens of power ______ D.", "The clear sky looks ______."]],
    [["The far point of a normal eye is 25 cm.", "Myopia is corrected by a concave lens.", "The near point of a normal young adult is about 25 cm.", "Violet bends least in a prism.", "Stars twinkle due to atmospheric refraction."],
     ["Hypermetropia is corrected by a convex lens.", "Planets twinkle more than stars.", "The sky is blue due to scattering."],
     ["CBSE 2026-27 assesses the colour of the Sun at sunrise as a scattering topic.", "A rainbow is seen with the Sun behind the observer."]],
    [[["Myopia", "Concave lens"], ["Hypermetropia", "Convex lens"], ["Retina", "Screen of the eye"], ["Near point", "About 25 cm"]],
     [["Dispersion", "Splitting of white light"], ["Twinkling", "Atmospheric refraction"], ["Tyndall effect", "Visible path of a beam"]],
     [["−2.0 D", "f = −0.50 m"], ["+2.0 D", "f = +0.50 m"], ["VIBGYOR", "Spectrum colours"]]],
    [
        {"vsa": ["Name the screen of the eye.", "What is the near point of a normal eye?", "Which lens corrects myopia?", "Which colour bends most in a prism?"],
         "short": ["Define accommodation.", "Why is a normal eye unable to see clearly closer than 25 cm?", "Why do stars twinkle?"],
         "long": ["Describe myopia and its correction.", "Explain dispersion by a prism."],
         "numerical": ["A lens has power −2.0 D. Find f.", "A far point is 2.0 m. Find the correcting power."],
         "application": ["Why are danger lights red?"],
         "hots": ["Why does the sky look dark at very high altitude?"],
         "case": ["A student cannot read the blackboard from the last row. (a) Name the defect. (b) Which lens is used? (c) Where does the image of a distant object form without correction?"]},
        {"vsa": ["Define hypermetropia.", "What is VIBGYOR?"],
         "short": ["How is hypermetropia corrected?", "Why do planets not twinkle?", "What is the Tyndall effect?"],
         "long": ["Explain the working of the human eye.", "Explain rainbow formation."],
         "numerical": ["Near point is 1.00 m. Find the power needed to read at 25 cm.", "Power +2.0 D. Find f."],
         "application": ["How do bifocal lenses help?"],
         "hots": ["A person needs −1.5 D for distance and +2.0 D for near vision. Find both focal lengths."],
         "case": ["White light enters a prism. (a) Name the phenomenon. (b) Which colour bends least? (c) How can white light be recovered?"]},
        {"vsa": ["Far point of a myopic eye is 80 cm. Find the power."],
         "short": ["Show that a far point of 1.25 m needs −0.80 D.", "Explain why red is used for danger signals."],
         "long": ["A hypermetrope has near point 75 cm. Find the power needed to read at 25 cm."],
         "numerical": ["Far point 1.25 m. Find P.", "Near point 0.75 m. Find P for reading at 25 cm.", "f = 0.40 m. Find P."],
         "application": ["Why can cataract be treated by replacing the cloudy lens?"],
         "hots": ["Compare atmospheric refraction and scattering for stars and the blue sky."],
         "case": ["An optician writes −0.50 D. (a) Nature of lens. (b) Focal length. (c) Defect corrected. (d) Far point of the unaided eye."]},
    ],
)

ELEC_WS = worksheet(
    ELEC_MCQ,
    [["The SI unit of current is the ______.", "The SI unit of potential difference is the ______.", "The SI unit of resistance is the ______.", "Ohm's law is V = ______.", "An ammeter is connected in ______."],
     ["Household appliances are connected in ______.", "Joule heating is H = ______.", "Commercial energy is measured in ______."],
     ["1 kWh = ______ J.", "If the area of a wire is doubled, resistance ______."]],
    [["Current is the rate of flow of charge.", "An ammeter is connected in series.", "A voltmeter is connected in series.", "Resistance increases with length.", "1 kWh = 3600 J."],
     ["In a parallel combination, the voltage is the same across each resistor.", "Series equivalent resistance is smaller than the smallest resistor.", "H = I²Rt."],
     ["Doubling the area of a wire halves its resistance.", "Ohm's law holds at any temperature."]],
    [[["I = Q/t", "Current"], ["V = IR", "Ohm's law"], ["Ammeter", "Series"], ["Voltmeter", "Parallel"]],
     [["Series", "Same current"], ["Parallel", "Same voltage"], ["Fuse", "Heating effect"]],
     [["1 kWh", "3.6 × 10^6 J"], ["P = VI", "Power"], ["R = ρl/A", "Resistivity"]]],
    [
        {"vsa": ["Define electric current.", "Write Ohm's law.", "SI unit of resistance?", "How is an ammeter connected?"],
         "short": ["State two factors that affect resistance of a wire.", "Why are appliances connected in parallel?", "What is a fuse?"],
         "long": ["State Ohm's law and draw a V–I graph.", "Explain series and parallel combinations."],
         "numerical": ["Q = 30 C, t = 10 s. Find I.", "V = 12 V, R = 6 Ω. Find I."],
         "application": ["Why is copper used for connecting wires?"],
         "hots": ["Why does a fuse wire melt while the connecting wires do not?"],
         "case": ["A 12 V battery is connected to 6 Ω. (a) Find I. (b) Where is the ammeter placed? (c) Where is the voltmeter placed?"]},
        {"vsa": ["Write R = ρl/A.", "1 kWh = ? J"],
         "short": ["Derive equivalent resistance of two resistors in series.", "State Joule's law of heating.", "Define electric power."],
         "long": ["Explain the heating effect and two applications.", "Explain resistivity."],
         "numerical": ["4 Ω and 6 Ω in series across 20 V. Find R and I.", "Same resistors in parallel. Find R.", "I = 2 A, R = 5 Ω, t = 10 s. Find H."],
         "application": ["Why is nichrome used in a heater?"],
         "hots": ["Two bulbs of different power are connected in series. Which glows more? Give a reason in terms of current and resistance."],
         "case": ["A 500 W heater runs 4 h. (a) Energy in kWh. (b) Energy in joules. (c) If the rate is ₹5 per kWh, find the cost."]},
        {"vsa": ["Find I if P = 110 W and V = 220 V."],
         "short": ["Show that 2 Ω and 2 Ω in parallel give 1 Ω.", "A wire is stretched to double length. What happens to R if volume is constant?"],
         "long": ["A circuit has 3 Ω and 6 Ω in parallel, then 2 Ω in series, across 12 V. Find total R and current."],
         "numerical": ["V = 220 V, R = 110 Ω. Find I.", "ρ = 1.6 × 10^−8 Ω m, l = 2.0 m, A = 1.0 × 10^−6 m². Find R.", "I = 3 A, R = 4 Ω, t = 5 s. Find H."],
         "application": ["A bill uses kWh. Why not joules?"],
         "hots": ["Compare heat in 2 minutes for the same V across R and across 2R."],
         "case": ["Three resistors 2 Ω, 3 Ω and 5 Ω are in series on 20 V. (a) Total R. (b) Current. (c) Voltage across 5 Ω. (d) Power in 5 Ω."]},
    ],
)

MAG_WS = worksheet(
    MAG_MCQ,
    [["Outside a bar magnet, field lines leave the ______ pole.", "Outside a bar magnet, field lines enter the ______ pole.", "Field lines around a straight wire are ______.", "AC frequency in India is ______ Hz.", "The earth wire is usually ______."],
     ["A long coil of many turns is a ______.", "Fleming's ______-hand rule gives the force on a conductor.", "A ______ melts when current is too high."],
     ["The time period of 50 Hz AC is ______ s.", "Domestic appliances are connected in ______."]],
    [["Magnetic field lines never cross.", "Magnetic field lines cross at the poles.", "A current-carrying solenoid acts like a bar magnet.", "AC frequency in India is 50 Hz.", "The earth wire is red."],
     ["Fleming's left-hand rule gives the direction of force.", "DC reverses 50 times each second.", "A fuse melts when the current is too high."],
     ["Motor and generator are summative topics in CBSE 2026-27.", "Domestic appliances are connected in parallel."]],
    [[["Field lines", "Never cross"], ["Right-hand thumb rule", "Field due to current"], ["Solenoid", "Bar-magnet-like field"], ["Fuse", "Safety device"]],
     [["AC", "Reverses periodically"], ["DC", "One direction"], ["Earth wire", "Shock protection"]],
     [["50 Hz", "0.020 s"], ["220 V", "Live to neutral"], ["Formative", "Motor and generator"]]],
    [
        {"vsa": ["What is a magnetic field?", "State one property of field lines.", "Frequency of AC in India?", "Colour of the earth wire?"],
         "short": ["State the right-hand thumb rule.", "What is a solenoid?", "Why are appliances connected in parallel?"],
         "long": ["Draw field lines of a bar magnet and state two properties.", "Describe a domestic circuit."],
         "numerical": ["f = 50 Hz. Find T.", "P = 1000 W, V = 220 V. Find I."],
         "application": ["Why is a fuse used?"],
         "hots": ["Why can field lines never intersect?"],
         "case": ["A compass is placed near a current-carrying wire. (a) What does the deflection show? (b) What happens if current is reversed? (c) Name the rule for field direction."]},
        {"vsa": ["State Fleming's left-hand rule.", "Define short circuit."],
         "short": ["Distinguish AC and DC.", "Explain earthing.", "What is overloading?"],
         "long": ["Explain the magnetic field of a straight wire, a loop and a solenoid.", "Explain the force on a current-carrying conductor."],
         "numerical": ["T = 0.025 s. Find f.", "2 kW oven on 220 V. Find I and comment on a 5 A fuse."],
         "application": ["Why is soft iron used in an electromagnet?"],
         "hots": ["Current east to west. Field direction below the wire?"],
         "case": ["A 5 A circuit supplies a 2 kW oven at 220 V. (a) Find I. (b) What happens to the fuse? (c) What precaution is needed?"]},
        {"vsa": ["Label motor and generator as summative or formative for CBSE 2026-27."],
         "short": ["A 2200 W heater on 220 V. Find I.", "Explain why the field inside a solenoid is uniform."],
         "long": ["Describe safety measures in domestic circuits, including fuse, earthing and avoiding overload."],
         "numerical": ["f = 25 Hz. Find T.", "P = 60 W, V = 220 V. Find I.", "P = 2200 W, V = 220 V. Find I."],
         "application": ["How does MRI use magnetism?"],
         "hots": ["Formative: why does a current-carrying coil in a magnetic field rotate in a motor?"],
         "case": ["Live and neutral wires touch because insulation is damaged. (a) Name the fault. (b) What happens to current? (c) How does a fuse help? (d) Why is earthing still needed for metal appliances?"]},
    ],
)


def attach(cid, mcq, test, ws, homework, fills, tfs):
    path = ROOT / "content" / cid / "chapter.json"
    data = json.loads(path.read_text())
    data["mcq"] = mcq
    data["test"] = test
    data["worksheet"] = ws
    data["homework"] = homework
    data["fill_answers"] = fills
    data["tf_answers"] = tfs
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print(cid, "MCQ", len(mcq), "test", len(test))


def main():
    attach(
        "C10-PHY-CH10", EYE_MCQ, EYE_TEST, EYE_WS,
        {"homework": ["Draw a labelled diagram of the human eye.", "A far point is 1.5 m. Find the correcting power.", "Explain why the sky is blue.", "Why do planets not twinkle?", "Write four exam points on defects of vision."],
         "extra": ["Near point 1.0 m. Find the power for reading at 25 cm.", "Explain Newton's recombination experiment."]},
        {"basic": ["retina", "accommodation", "25", "concave", "violet"], "intermediate": ["dispersion", "convex", "scattering"], "advanced": ["−0.50", "blue"]},
        {"basic": ["False", "True", "True", "False", "True"], "intermediate": ["True", "False", "True"], "advanced": ["False", "True"]},
    )
    attach(
        "C10-PHY-CH11", ELEC_MCQ, ELEC_TEST, ELEC_WS,
        {"homework": ["Q = 20 C flows in 5 s. Find I.", "Three 4 Ω resistors in parallel. Find R.", "A 100 W lamp runs 10 h a day for 30 days. Find energy in kWh.", "State Ohm's law.", "Why is a fuse fitted in the live wire?"],
         "extra": ["2 Ω, 3 Ω and 5 Ω in series on 20 V. Find current and voltage across 5 Ω.", "Show that 1 kWh = 3.6 × 10^6 J."]},
        {"basic": ["ampere", "volt", "ohm", "IR", "series"], "intermediate": ["parallel", "I²Rt", "kWh"], "advanced": ["3.6 × 10^6", "halves"]},
        {"basic": ["True", "True", "False", "True", "False"], "intermediate": ["True", "False", "True"], "advanced": ["True", "False"]},
    )
    attach(
        "C10-PHY-CH12", MAG_MCQ, MAG_TEST, MAG_WS,
        {"homework": ["Find T for 50 Hz.", "State the right-hand thumb rule.", "State Fleming's left-hand rule.", "A 1500 W heater on 220 V. Find I.", "Why is earthing needed?"],
         "extra": ["Current east to west: field direction above and below the wire.", "Label motor and generator as formative for CBSE 2026-27."]},
        {"basic": ["north", "south", "circles", "50", "green"], "intermediate": ["solenoid", "left", "fuse"], "advanced": ["0.020", "parallel"]},
        {"basic": ["True", "False", "True", "True", "False"], "intermediate": ["True", "False", "True"], "advanced": ["False", "True"]},
    )


if __name__ == "__main__":
    main()
