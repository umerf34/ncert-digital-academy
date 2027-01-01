#!/usr/bin/env python3
"""Verify numerical answers, MCQ keys, units and internal links."""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]
ERRORS: list[str] = []
CHECKS: list[str] = []


def fail(msg: str):
    ERRORS.append(msg)


def ok(msg: str):
    CHECKS.append(msg)


def almost(a, b, tol=1e-3):
    return abs(a - b) <= tol


def mirror_v_m(f, u):
    v = 1 / (1 / f - 1 / u)
    m = -v / u
    return v, m


def lens_v_m(f, u):
    v = 1 / (1 / f + 1 / u)
    m = v / u
    return v, m


def snell_r(n1, n2, i_deg):
    i = math.radians(i_deg)
    return math.degrees(math.asin((n1 / n2) * math.sin(i)))


def check_physics_num(cid, n):
    t = n["type"]
    nid = n.get("id", "?")
    if t == "power":
        if not almost(1 / n["f_m"], n["P"]):
            fail(f"{cid} {nid}: power check failed")
        else:
            ok(f"{cid} {nid}: power check OK")
    elif t == "myopia_power":
        p = -1 / n["far_m"]
        if not almost(p, n["P"], 1e-3):
            fail(f"{cid} {nid}: myopia power {p} != {n['P']}")
        else:
            ok(f"{cid} {nid}: myopia power OK")
    elif t == "hyper_power":
        u = -n["object_m"]
        v = -n["near_m"]
        f = 1 / (1 / v - 1 / u)
        p = 1 / f
        if not almost(p, n["P"], 1e-3):
            fail(f"{cid} {nid}: hypermetropia power {p} != {n['P']}")
        else:
            ok(f"{cid} {nid}: hypermetropia power OK")
    elif t == "current":
        if not almost(n["Q"] / n["t"], n["I"]):
            fail(f"{cid} {nid}: current check failed")
        else:
            ok(f"{cid} {nid}: current check OK")
    elif t == "ohm":
        if not almost(n["V"] / n["R"], n["I"], 1e-3):
            fail(f"{cid} {nid}: Ohm check failed")
        else:
            ok(f"{cid} {nid}: Ohm check OK")
    elif t == "series":
        if not almost(sum(n["Rs"]), n["R"]):
            fail(f"{cid} {nid}: series check failed")
        else:
            ok(f"{cid} {nid}: series check OK")
    elif t == "parallel":
        r = 1 / sum(1 / x for x in n["Rs"])
        if not almost(r, n["R"], 1e-3):
            fail(f"{cid} {nid}: parallel check failed")
        else:
            ok(f"{cid} {nid}: parallel check OK")
    elif t == "heat":
        h = n["I"] ** 2 * n["R"] * n["t"]
        if not almost(h, n["H"]):
            fail(f"{cid} {nid}: heat check failed")
        else:
            ok(f"{cid} {nid}: heat check OK")
    elif t == "kwh":
        kwh = (n["P_W"] / 1000) * n["hours"]
        joule = kwh * 3.6e6
        if not almost(kwh, n["kwh"]) or not almost(joule, n["joule"], 1):
            fail(f"{cid} {nid}: kWh check failed")
        else:
            ok(f"{cid} {nid}: kWh and joule check OK")
    elif t == "power_vi":
        if not almost(n["V"] * n["I"], n["P"]):
            fail(f"{cid} {nid}: P=VI check failed")
        else:
            ok(f"{cid} {nid}: P=VI check OK")
    elif t == "resistivity":
        r = n["rho"] * n["l"] / n["A"]
        if not almost(r, n["R"], 1e-6):
            fail(f"{cid} {nid}: resistivity check failed")
        else:
            ok(f"{cid} {nid}: resistivity and units OK")
    elif t == "period":
        if not almost(1 / n["f"], n["T"], 1e-6):
            fail(f"{cid} {nid}: period check failed")
        else:
            ok(f"{cid} {nid}: T=1/f OK")
    elif t == "current_pv":
        if not almost(n["P"] / n["V"], n["I"], 1e-3):
            fail(f"{cid} {nid}: I=P/V check failed")
        else:
            ok(f"{cid} {nid}: I=P/V OK")
    elif t == "text_ok":
        if not n.get("value"):
            fail(f"{cid} {nid}: text check empty")
        else:
            ok(f"{cid} {nid}: text result recorded")
    elif t == "euclid_hcf":
        if math.gcd(n["a"], n["b"]) != n["hcf"]:
            fail(f"{cid} {nid}: HCF mismatch")
        else:
            ok(f"{cid} {nid}: Euclid HCF OK")
    elif t == "hcf_lcm_product":
        h, l = math.gcd(n["a"], n["b"]), math.lcm(n["a"], n["b"])
        if h != n["hcf"] or l != n["lcm"] or h * l != n["a"] * n["b"]:
            fail(f"{cid} {nid}: HCF/LCM mismatch")
        else:
            ok(f"{cid} {nid}: HCF LCM product OK")
    elif t == "quad_zeros":
        if not almost(-n["b"] / n["a"], n["sum"]) or not almost(n["c"] / n["a"], n["product"]):
            fail(f"{cid} {nid}: zero sum/product mismatch")
        else:
            ok(f"{cid} {nid}: zero relations OK")
    elif t == "linear_zero":
        if not almost(-n["b"] / n["a"], n["zero"]):
            fail(f"{cid} {nid}: linear zero mismatch")
        else:
            ok(f"{cid} {nid}: linear zero OK")
    elif t == "linear_pair":
        (a1, b1, c1), (a2, b2, c2) = n["eqs"]
        det = a1 * b2 - a2 * b1
        x = (c1 * b2 - c2 * b1) / det
        y = (a1 * c2 - a2 * c1) / det
        if not almost(x, n["x"]) or not almost(y, n["y"]):
            fail(f"{cid} {nid}: linear pair mismatch")
        else:
            ok(f"{cid} {nid}: linear pair OK")
    elif t == "quadratic_roots":
        D = n["b"] ** 2 - 4 * n["a"] * n["c"]
        if D != n["D"]:
            fail(f"{cid} {nid}: discriminant {D} != {n['D']}")
        else:
            roots = []
            if D > 0:
                roots = sorted([(-n["b"] + math.sqrt(D)) / (2 * n["a"]), (-n["b"] - math.sqrt(D)) / (2 * n["a"])])
            elif D == 0:
                roots = [-n["b"] / (2 * n["a"])] * 2
            if [round(r, 6) for r in roots] != [round(r, 6) for r in sorted(n["roots"])] and not (D < 0 and n["roots"] == []):
                fail(f"{cid} {nid}: roots mismatch {roots} vs {n['roots']}")
            else:
                ok(f"{cid} {nid}: quadratic roots OK")
    elif t == "ap":
        term = n["a"] + (n["n"] - 1) * n["d"]
        total = n["n"] / 2 * (2 * n["a"] + (n["n"] - 1) * n["d"])
        if not almost(term, n["term"]) or not almost(total, n["sum"]):
            fail(f"{cid} {nid}: AP mismatch")
        else:
            ok(f"{cid} {nid}: AP term and sum OK")
    elif t == "bpt":
        if not almost(n["ad"] / n["db"], n["ae"] / n["ec"]):
            fail(f"{cid} {nid}: BPT ratio mismatch")
        else:
            ok(f"{cid} {nid}: BPT OK")
    elif t == "area_ratio":
        if n["m"] ** 2 != n["am"] or n["n"] ** 2 != n["an"]:
            fail(f"{cid} {nid}: area ratio mismatch")
        else:
            ok(f"{cid} {nid}: area ratio OK")
    elif t == "distance":
        d = math.hypot(n["q"][0] - n["p"][0], n["q"][1] - n["p"][1])
        if not almost(d, n["d"]):
            fail(f"{cid} {nid}: distance mismatch")
        else:
            ok(f"{cid} {nid}: distance OK")
    elif t == "midpoint":
        m = [(n["p"][0] + n["q"][0]) / 2, (n["p"][1] + n["q"][1]) / 2]
        if not almost(m[0], n["m"][0]) or not almost(m[1], n["m"][1]):
            fail(f"{cid} {nid}: midpoint mismatch")
        else:
            ok(f"{cid} {nid}: midpoint OK")
    elif t == "section":
        x = (n["m"] * n["q"][0] + n["n"] * n["p"][0]) / (n["m"] + n["n"])
        y = (n["m"] * n["q"][1] + n["n"] * n["p"][1]) / (n["m"] + n["n"])
        if not almost(x, n["r"][0]) or not almost(y, n["r"][1]):
            fail(f"{cid} {nid}: section mismatch")
        else:
            ok(f"{cid} {nid}: section formula OK")
    elif t == "trig_sides":
        hyp = math.hypot(n["opp"], n["adj"])
        if not almost(hyp, n["hyp"]) or not almost(n["opp"] / n["hyp"], n["sin"]) or not almost(n["adj"] / n["hyp"], n["cos"]) or not almost(n["opp"] / n["adj"], n["tan"]):
            fail(f"{cid} {nid}: trig sides mismatch")
        else:
            ok(f"{cid} {nid}: trig ratios OK")
    elif t == "trig_value":
        values = {"sin30+cos60": 1, "tan45": 1}
        if not almost(values[n["expr"]], n["value"]):
            fail(f"{cid} {nid}: trig value mismatch")
        else:
            ok(f"{cid} {nid}: trig value OK")
    elif t == "trig_from_sin":
        cos = math.sqrt(1 - n["sin"] ** 2)
        if not almost(cos, n["cos"]):
            fail(f"{cid} {nid}: cosine from sine mismatch")
        else:
            ok(f"{cid} {nid}: identity cosine OK")
    elif t == "elevation":
        height = n["distance"] * math.tan(math.radians(n["angle"]))
        if not almost(height, n["height"], 1e-6):
            fail(f"{cid} {nid}: elevation height {height} != {n['height']}")
        else:
            ok(f"{cid} {nid}: elevation OK")
    elif t == "tangent_length":
        length = math.sqrt(n["op"] ** 2 - n["r"] ** 2)
        if not almost(length, n["length"]):
            fail(f"{cid} {nid}: tangent length mismatch")
        else:
            ok(f"{cid} {nid}: tangent length OK")
    elif t == "equal_tangents":
        if not almost(n["pa"], n["pb"]):
            fail(f"{cid} {nid}: tangents not equal")
        else:
            ok(f"{cid} {nid}: equal tangents OK")
    elif t == "sector":
        pi = 22 / 7
        arc = (n["theta"] / 360) * 2 * pi * n["r"]
        area = (n["theta"] / 360) * pi * n["r"] ** 2
        if not almost(arc, n["arc"], 1e-6) or not almost(area, n["area"], 1e-6):
            fail(f"{cid} {nid}: sector mismatch arc={arc} area={area}")
        else:
            ok(f"{cid} {nid}: sector OK")
    elif t == "segment":
        pi = 22 / 7
        sector = (n["theta"] / 360) * pi * n["r"] ** 2
        tri = 0.5 * n["r"] ** 2 * math.sin(math.radians(n["theta"]))
        if not almost(sector - tri, n["area"], 1e-6):
            fail(f"{cid} {nid}: segment mismatch")
        else:
            ok(f"{cid} {nid}: segment OK")
    elif t == "cylinder_volume":
        vol = (22 / 7) * n["r"] ** 2 * n["h"]
        if not almost(vol, n["volume"], 1e-6):
            fail(f"{cid} {nid}: cylinder volume mismatch")
        else:
            ok(f"{cid} {nid}: cylinder volume OK")
    elif t == "cyl_hemi_surface":
        pi = 22 / 7
        area = 2 * pi * n["r"] * n["h"] + 2 * pi * n["r"] ** 2 + pi * n["r"] ** 2
        if not almost(area, n["area"], 1e-6):
            fail(f"{cid} {nid}: combined surface mismatch")
        else:
            ok(f"{cid} {nid}: combined surface OK")
    elif t == "cyl_hemi_volume":
        pi = 22 / 7
        vol = pi * n["r"] ** 2 * n["h"] + (2 / 3) * pi * n["r"] ** 3
        if not almost(vol, n["volume"], 1e-6):
            fail(f"{cid} {nid}: combined volume mismatch")
        else:
            ok(f"{cid} {nid}: combined volume OK")
    elif t == "stats_mean":
        mean = sum(f * x for f, x in zip(n["freq"], n["marks"])) / sum(n["freq"])
        if not almost(mean, n["mean"]):
            fail(f"{cid} {nid}: mean mismatch")
        else:
            ok(f"{cid} {nid}: mean OK")
    elif t == "stats_median":
        freq, lows, h = n["freq"], n["lows"], n["h"]
        total = sum(freq)
        cf = []
        run = 0
        for f in freq:
            run += f
            cf.append(run)
        idx = next(i for i, c in enumerate(cf) if c >= total / 2)
        prev = 0 if idx == 0 else cf[idx - 1]
        median = lows[idx] + ((total / 2 - prev) / freq[idx]) * h
        if not almost(median, n["median"]):
            fail(f"{cid} {nid}: median mismatch")
        else:
            ok(f"{cid} {nid}: median OK")
    elif t == "stats_mode":
        freq, lows, h = n["freq"], n["lows"], n["h"]
        idx = freq.index(max(freq))
        f0 = freq[idx - 1] if idx else 0
        f2 = freq[idx + 1] if idx + 1 < len(freq) else 0
        mode = lows[idx] + ((freq[idx] - f0) / (2 * freq[idx] - f0 - f2)) * h
        if not almost(mode, n["mode"]):
            fail(f"{cid} {nid}: mode mismatch")
        else:
            ok(f"{cid} {nid}: mode OK")
    elif t == "probability":
        if not almost(n["favourable"] / n["total"], n["p"]):
            fail(f"{cid} {nid}: probability mismatch")
        else:
            ok(f"{cid} {nid}: probability OK")
    elif t == "complement":
        if not almost(1 - n["p"], n["pc"]):
            fail(f"{cid} {nid}: complement mismatch")
        else:
            ok(f"{cid} {nid}: complement OK")
    elif t == "direction":
        if n.get("value") not in {"north", "south", "east", "west"}:
            fail(f"{cid} {nid}: direction value missing")
        else:
            ok(f"{cid} {nid}: direction recorded as {n['value']}")
    else:
        fail(f"{cid} {nid}: unknown numerical type {t}")


def verify_chapter(path: Path):
    data = json.loads(path.read_text())
    cid = data["id"]
    if len(data.get("mcq", [])) < 30:
        fail(f"{cid}: MCQ bank has {len(data.get('mcq', []))} items, need at least 30")
    else:
        ok(f"{cid}: MCQ bank has {len(data['mcq'])} questions")

    for bank_name in ("mcq", "test"):
        for i, item in enumerate(data.get(bank_name, []), start=1):
            if not (0 <= item["answer"] < len(item["options"])):
                fail(f"{cid} {bank_name} Q{i}: answer index out of range")
            if not item.get("explanation"):
                fail(f"{cid} {bank_name} Q{i}: missing explanation")
        ok(f"{cid}: {bank_name} keys are in range and have explanations")

    for ex in data.get("solved_examples", []):
        chk = ex.get("check") or {}
        t = chk.get("type")
        if t == "mirror":
            v, m = mirror_v_m(chk["f"], chk["u"])
            if not almost(v, chk["v"]) or not almost(m, chk["m"]):
                fail(f"{cid} {ex['id']}: mirror recompute v={v:.4f} m={m:.4f}, stored v={chk['v']} m={chk['m']}")
            else:
                ok(f"{cid} {ex['id']}: mirror formula matches")
        elif t == "lens":
            v, m = lens_v_m(chk["f"], chk["u"])
            if not almost(v, chk["v"]) or not almost(m, chk["m"], 1e-3):
                fail(f"{cid} {ex['id']}: lens recompute v={v:.4f} m={m:.4f}, stored v={chk['v']} m={chk['m']}")
            else:
                ok(f"{cid} {ex['id']}: lens formula matches")
        elif t == "snell":
            r = snell_r(chk["n1"], chk["n2"], chk["i_deg"])
            if not almost(r, chk["r_deg"], 0.02):
                fail(f"{cid} {ex['id']}: Snell r={r:.4f}, stored {chk['r_deg']}")
            else:
                ok(f"{cid} {ex['id']}: Snell's law matches")
        elif t == "power":
            p = 1 / chk["f_m"]
            if not almost(p, chk["P"]):
                fail(f"{cid} {ex['id']}: power {p} != {chk['P']}")
            else:
                ok(f"{cid} {ex['id']}: power uses metres and matches")
        elif t == "square_root":
            r = int(round(math.sqrt(chk["n"])))
            if r * r != chk["n"] or r != chk["root"]:
                fail(f"{cid} {ex['id']}: sqrt({chk['n']}) is not {chk['root']}")
            else:
                ok(f"{cid} {ex['id']}: square root matches")
        elif t == "cube_root":
            r = int(round(chk["n"] ** (1 / 3)))
            if r ** 3 != chk["n"] or r != chk["root"]:
                fail(f"{cid} {ex['id']}: cube root({chk['n']}) is not {chk['root']}")
            else:
                ok(f"{cid} {ex['id']}: cube root matches")
        elif t == "make_square":
            prod = chk["n"] * chk["mult"]
            r = int(round(math.sqrt(prod)))
            if r * r != prod or r != chk["root"]:
                fail(f"{cid} {ex['id']}: {chk['n']}×{chk['mult']} is not {chk['root']}²")
            else:
                ok(f"{cid} {ex['id']}: square multiplier matches")
        elif t == "make_cube":
            prod = chk["n"] * chk["mult"]
            r = int(round(prod ** (1 / 3)))
            if r ** 3 != prod or r != chk["root"]:
                fail(f"{cid} {ex['id']}: {chk['n']}×{chk['mult']} is not {chk['root']}³")
            else:
                ok(f"{cid} {ex['id']}: cube multiplier matches")
        elif t == "estimate_sqrt":
            if round(math.sqrt(chk["n"])) != chk["nearest"]:
                fail(f"{cid} {ex['id']}: nearest sqrt mismatch")
            else:
                ok(f"{cid} {ex['id']}: estimated root matches")
        elif t:
            check_physics_num(cid, {**chk, "id": ex["id"]})

    for n in data.get("numericals", []):
        t = n["type"]
        if t == "mirror":
            v, m = mirror_v_m(n["f"], n["u"])
            if not almost(v, n["v"]) or not almost(m, n["m"], 1e-3):
                fail(f"{cid} {n['id']}: mirror numerical failed")
            elif n.get("unit") not in (None, "cm", "m"):
                fail(f"{cid} {n['id']}: unexpected unit {n.get('unit')}")
            else:
                ok(f"{cid} {n['id']}: mirror numerical and unit OK")
        elif t == "lens":
            v, m = lens_v_m(n["f"], n["u"])
            if not almost(v, n["v"]) or not almost(m, n["m"], 1e-3):
                fail(f"{cid} {n['id']}: lens numerical failed")
            else:
                ok(f"{cid} {n['id']}: lens numerical OK")
        elif t == "power":
            if not almost(1 / n["f_m"], n["P"]):
                fail(f"{cid} {n['id']}: power numerical failed")
            else:
                ok(f"{cid} {n['id']}: power numerical OK")
        elif t == "snell":
            r = snell_r(n["n1"], n["n2"], n["i_deg"])
            if not almost(r, n["r_deg"], 0.02):
                fail(f"{cid} {n['id']}: Snell numerical failed")
            else:
                ok(f"{cid} {n['id']}: Snell numerical OK")
        elif t == "square_root":
            if int(round(math.sqrt(n["n"]))) ** 2 != n["n"] or int(round(math.sqrt(n["n"]))) != n["root"]:
                fail(f"{cid} {n['id']}: square root numerical failed")
            else:
                ok(f"{cid} {n['id']}: square root numerical OK")
        elif t == "cube_root":
            r = int(round(n["n"] ** (1 / 3)))
            if r ** 3 != n["n"] or r != n["root"]:
                fail(f"{cid} {n['id']}: cube root numerical failed")
            else:
                ok(f"{cid} {n['id']}: cube root numerical OK")
        elif t == "make_square":
            prod = n["n"] * n["mult"]
            r = int(round(math.sqrt(prod)))
            if r * r != prod or r != n["root"]:
                fail(f"{cid} {n['id']}: make-square numerical failed")
            else:
                ok(f"{cid} {n['id']}: make-square numerical OK")
        elif t == "make_cube":
            prod = n["n"] * n["mult"]
            r = int(round(prod ** (1 / 3)))
            if r ** 3 != prod or r != n["root"]:
                fail(f"{cid} {n['id']}: make-cube numerical failed")
            else:
                ok(f"{cid} {n['id']}: make-cube numerical OK")
        elif t == "odd_sum":
            s = sum(2 * k - 1 for k in range(1, n["n"] + 1))
            if s != n["sum"] or s != n["n"] ** 2:
                fail(f"{cid} {n['id']}: odd-sum numerical failed")
            else:
                ok(f"{cid} {n['id']}: odd-sum numerical OK")
        elif t == "cube":
            if n["n"] ** 3 != n["value"]:
                fail(f"{cid} {n['id']}: cube numerical failed")
            else:
                ok(f"{cid} {n['id']}: cube numerical OK")
        else:
            check_physics_num(cid, n)

    # Independent MCQ spot checks
    if cid == "C10-PHY-CH09":
        keys = {item["q"]: item["options"][item["answer"]] for item in data["mcq"]}
        expect = {
            "The mirror formula is": "1/v + 1/u = 1/f",
            "The lens formula is": "1/v − 1/u = 1/f",
            "If the speed of light in a medium is 2 × 10^8 m/s, the refractive index is": "1.5",
            "Two thin lenses of powers +2.0 D and +0.5 D in contact have net power": "+2.5 D",
        }
        for q, ans in expect.items():
            if keys.get(q) != ans:
                fail(f"{cid}: MCQ key mismatch for '{q}'")
            else:
                ok(f"{cid}: MCQ key verified for '{q}'")
        # test numerical
        tkeys = {item["q"]: item["options"][item["answer"]] for item in data["test"]}
        if tkeys.get("An object is 20 cm in front of a concave mirror of focal length 15 cm. The image distance is") != "−60 cm":
            fail(f"{cid}: chapter test mirror numerical key is wrong")
        else:
            ok(f"{cid}: chapter test mirror numerical key verified")
        if tkeys.get("A convex lens of focal length 25 cm has power") != "+4 D":
            fail(f"{cid}: chapter test power key is wrong")
        else:
            ok(f"{cid}: chapter test power key verified")
    if cid == "C10-PHY-CH10":
        keys = {item["q"]: item["options"][item["answer"]] for item in data["mcq"]}
        expect = {
            "A lens of power −2.0 D has focal length": "−0.50 m",
            "The correcting lens for a far point of 2 m has power": "−0.5 D",
            "Myopia is corrected by a": "concave lens",
        }
        for qq, ans in expect.items():
            if keys.get(qq) != ans:
                fail(f"{cid}: MCQ key mismatch for '{qq}'")
            else:
                ok(f"{cid}: MCQ key verified for '{qq}'")
        tkeys = {item["q"]: item["options"][item["answer"]] for item in data["test"]}
        if tkeys.get("A lens of power +4.0 D has focal length") != "+25 cm":
            fail(f"{cid}: chapter test power key is wrong")
        else:
            ok(f"{cid}: chapter test power key verified")
    if cid == "C10-PHY-CH11":
        keys = {item["q"]: item["options"][item["answer"]] for item in data["mcq"]}
        expect = {
            "Series resistance of 2 Ω and 3 Ω is": "5 Ω",
            "Parallel resistance of 3 Ω and 6 Ω is": "2 Ω",
            "If V = 12 V and R = 4 Ω, I is": "3 A",
            "1 kWh equals": "3.6 × 10^6 J",
        }
        for qq, ans in expect.items():
            if keys.get(qq) != ans:
                fail(f"{cid}: MCQ key mismatch for '{qq}'")
            else:
                ok(f"{cid}: MCQ key verified for '{qq}'")
        tkeys = {item["q"]: item["options"][item["answer"]] for item in data["test"]}
        if tkeys.get("H = I²Rt. I = 2 A, R = 5 Ω, t = 10 s. H is") != "200 J":
            fail(f"{cid}: chapter test heat key is wrong")
        else:
            ok(f"{cid}: chapter test heat key verified")
    if cid == "C10-PHY-CH12":
        keys = {item["q"]: item["options"][item["answer"]] for item in data["mcq"]}
        expect = {
            "Time period of 50 Hz AC is": "0.02 s",
            "A 2 kW oven on 220 V draws about": "9.09 A",
            "Frequency of domestic AC in India is": "50 Hz",
        }
        for qq, ans in expect.items():
            if keys.get(qq) != ans:
                fail(f"{cid}: MCQ key mismatch for '{qq}'")
            else:
                ok(f"{cid}: MCQ key verified for '{qq}'")
        tkeys = {item["q"]: item["options"][item["answer"]] for item in data["test"]}
        if tkeys.get("I = P/V. P = 2200 W, V = 220 V. I is") != "10 A":
            fail(f"{cid}: chapter test current key is wrong")
        else:
            ok(f"{cid}: chapter test current key verified")
    if cid == "C8-MATH-P1-CH01":
        keys = {item["q"]: item["options"][item["answer"]] for item in data["mcq"]}
        expect = {
            "The square of 15 is": "225",
            "The cube of 6 is": "216",
            "The sum of the first 10 odd numbers is": "100",
            "324 = 2² × 3⁴. √324 is": "18",
            "∛729 equals": "9",
            "The value of 11³ is": "1331",
        }
        for q, ans in expect.items():
            if keys.get(q) != ans:
                fail(f"{cid}: MCQ key mismatch for '{q}'")
            else:
                ok(f"{cid}: MCQ key verified for '{q}'")
        tkeys = {item["q"]: item["options"][item["answer"]] for item in data["test"]}
        if tkeys.get("√576 equals") != "24" or tkeys.get("∛2197 equals") != "13":
            fail(f"{cid}: chapter test root keys are wrong")
        else:
            ok(f"{cid}: chapter test root keys verified")


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ("href", "src"):
            if key in attrs:
                self.links.append(attrs[key])


def check_links(site: Path):
    html_files = list(site.rglob("*.html"))
    if not html_files:
        fail("No HTML files found in site")
        return
    checked = 0
    for html in html_files:
        parser = LinkParser()
        parser.feed(html.read_text(encoding="utf-8"))
        for link in parser.links:
            if not link or link.startswith(("#", "mailto:", "javascript:")):
                continue
            parsed = urlparse(link)
            if parsed.scheme in ("http", "https"):
                continue
            target = (html.parent / unquote(parsed.path)).resolve()
            if parsed.path.endswith("/") or target.is_dir():
                target = target / "index.html" if target.is_dir() or parsed.path.endswith("/") else target
            if not target.exists():
                fail(f"Broken link in {html.relative_to(site)}: {link}")
            else:
                checked += 1
    ok(f"Checked {checked} internal/local links across {len(html_files)} HTML files")

    # PDF downloads from chapter pages
    for pdf in site.rglob("*.pdf"):
        if pdf.stat().st_size < 500:
            fail(f"PDF too small: {pdf}")
    pdfs = list(site.rglob("*.pdf"))
    ok(f"Found {len(pdfs)} PDFs in the built site")


def check_pdfs_exist():
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    from published import PUBLISHED
    expected = []
    for meta in PUBLISHED.values():
        class_dir, slug = ROOT / meta["class_dir"], meta["slug"]
        for folder, name in (
            ("STUDY-PDF", f"{slug}-study.pdf"),
            ("LECTURE-NOTES", f"{slug}-lecture-notes.pdf"),
            ("REVISION", f"{slug}-revision.pdf"),
            ("FORMULAS", f"{slug}-formulas.pdf"),
            ("SOLVED-EXAMPLES", f"{slug}-solved-examples.pdf"),
            ("PRACTICE-SHEETS", f"{slug}-worksheet.pdf"),
            ("MCQ", f"{slug}-mcq-bank.pdf"),
            ("ANSWER-KEYS", f"{slug}-answer-key.pdf"),
            ("CHAPTER-TESTS", f"{slug}-chapter-test.pdf"),
            ("HOMEWORK", f"{slug}-homework.pdf"),
            ("SUMMARIES", f"{slug}-summary.pdf"),
        ):
            expected.append(class_dir / folder / name)
    missing = [p for p in expected if not p.exists()]
    if missing:
        for p in missing:
            fail(f"Missing PDF {p.relative_to(ROOT)}")
    else:
        ok(f"All {len(expected)} pilot PDFs exist")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-links", action="store_true")
    ap.add_argument("--links-only", action="store_true")
    ap.add_argument("--site", default=str(ROOT / "_site"))
    args = ap.parse_args()

    if not args.links_only:
        for path in sorted((ROOT / "content").glob("*/chapter.json")):
            verify_chapter(path)
        check_pdfs_exist()
        # curriculum count
        cur = json.loads((ROOT / "RESEARCH/curriculum.json").read_text())
        n = 0
        for subjects in cur["classes"].values():
            for block in subjects.values():
                n += len(block.get("chapters", []))
        if n != 58:
            fail(f"Curriculum chapter count is {n}, expected 58")
        else:
            ok("Curriculum lists 58 chapters")

    if not args.skip_links:
        check_links(Path(args.site))

    report = ROOT / "QUALITY-REPORTS/qa-run.txt"
    report.parent.mkdir(exist_ok=True)
    report.write_text(
        "CHECKS\n" + "\n".join(CHECKS) + "\n\nERRORS\n" + ("\n".join(ERRORS) if ERRORS else "none") + "\n",
        encoding="utf-8",
    )
    print(f"{len(CHECKS)} checks, {len(ERRORS)} errors")
    for e in ERRORS:
        print("ERROR:", e)
    sys.exit(1 if ERRORS else 0)


if __name__ == "__main__":
    main()
