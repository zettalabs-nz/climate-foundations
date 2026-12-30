#!/usr/bin/env python3
"""Write made-up input files, in the formats the provider's GISTEMP 4.1 code reads,
into <run root>/tmp/input. No real observation is used anywhere.

Usage: python3 make_synthetic_gistemp.py <gistemp4.1 run root> [--stations N] [--seed S]
                                         [--shift C --shift-from YEAR --shift-frac F]
The planted truth: every station warms by TREND C per year from 1880; stations marked
urban (brightness 40) warm by a further URBAN C per year from 1950; the ocean warms by
OCEAN C per year. An optional step shift can be added to a fraction of stations.
"""
import argparse, math, pathlib, random, struct, sys

TREND, URBAN, OCEAN = 0.010, 0.010, 0.005
Y0, Y1 = 1880, 2025

ap = argparse.ArgumentParser()
ap.add_argument("root"); ap.add_argument("--stations", type=int, default=600)
ap.add_argument("--seed", type=int, default=1); ap.add_argument("--shift", type=float, default=0.0)
ap.add_argument("--shift-from", type=int, default=1953); ap.add_argument("--shift-frac", type=float, default=0.1)
ap.add_argument("--shift-seed", type=int, default=0)
a = ap.parse_args()
root = pathlib.Path(a.root).resolve()
sys.path.insert(0, str(root))
from steps import eqarea  # the provider's own grid, so the cell order matches

inp = root / "tmp" / "input"; inp.mkdir(parents=True, exist_ok=True)
rng = random.Random(a.seed)
stations = []
for i in range(a.stations):
    lat = math.degrees(math.asin(rng.uniform(-0.985, 0.985))); lon = rng.uniform(-179.9, 179.9)
    urban = rng.random() < 0.3
    stations.append(("SYN%08d" % i, lat, lon, urban, rng.uniform(-5, 25), rng.uniform(2, 12)))
shifted = set(random.Random(a.shift_seed).sample(range(a.stations), max(1, int(a.stations * a.shift_frac)))) if a.shift else set()

with open(inp / "v4.inv", "w") as f:
    for sid, lat, lon, urban, _, _ in stations:
        line = "%-11s %8.4f %9.4f %6.1f %-31s%5d" % (sid, lat, lon, 100.0, " MADE-UP STATION", 40 if urban else 0)
        assert line[69:74].strip().isdigit() and len(line) == 74, len(line)
        f.write(line + "\n")
with open(inp / "ghcnm.tavg.qcf.dat", "w") as f:
    for n, (sid, lat, lon, urban, mean, amp) in enumerate(stations):
        sign = 1 if lat >= 0 else -1
        for y in range(Y0, Y1 + 1):
            vals = []
            for m in range(12):
                t = mean - sign * amp * math.cos(2 * math.pi * m / 12) + TREND * (y - Y0) + rng.gauss(0, 0.5)
                if urban and y >= 1950: t += URBAN * (y - 1950)
                if n in shifted and y >= a.shift_from: t += a.shift
                vals.append("%5d   " % round(t * 100))
            line = "%s%4dTAVG%s" % (sid, y, "".join(vals)); assert len(line) == 115
            f.write(line + "\n")
(inp / "Ts.strange.v4.list.IN_full").write_text("XXX00000000 placeholder 1880/01\n")
(inp / "wrld-rad.data.txt").write_text("1 1 0\n")
(inp / "SBBX.ERSSTv5.gz").write_bytes(b"placeholder")
nm = (Y1 - Y0 + 1) * 12
title = ("Monthly Sea Surface Temperature anom (C) ERSSTv5 01/1880 - 12/%d" % Y1).ljust(80).encode()
orng = random.Random(a.seed + 1000)
with open(inp / "SBBX.ERSSTv5", "wb") as f:
    def rec(b): f.write(struct.pack(">i", len(b))); f.write(b); f.write(struct.pack(">i", len(b)))
    rec(struct.pack(">8i80s", nm, 1, 6, nm, nm * 2 + 5, Y0, 9999, 0, title))
    cells = list(eqarea.grid8k()); assert len(cells) == 8000
    for box in cells:
        s, n_, w, e = [int(round(x * 100)) for x in box]
        series = [OCEAN * (k / 12.0) - OCEAN * 86 + orng.gauss(0, 0.2) for k in range(nm)]
        rec(struct.pack(">7if%df" % nm, nm, s, n_, w, e, 0, 0, 0.0, *series))
print("wrote", a.stations, "stations,", len(shifted), "shifted by", a.shift, "into", inp)
