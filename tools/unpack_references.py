#!/usr/bin/env python3
"""Unpack the browser bundle of IPCC AR6 WGI per-chapter reference files and write checksums.

Bundle format: for each file, a line "FILE <name> <bytes>\n" followed by exactly that many bytes.
Usage: python3 -I tools/unpack_references.py <bundle> <output directory>
"""
import hashlib
import pathlib
import re
import sys

bundle, outdir = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
data = bundle.read_bytes()
pos, lines = 0, []
while pos < len(data):
    end = data.index(b"\n", pos)
    m = re.fullmatch(rb"FILE (IPCC_AR6_WGI_References_Chapter\d\d\.bib) (\d+)", data[pos:end])
    if not m:
        sys.exit("bad header at byte %d" % pos)
    name, size = m.group(1).decode(), int(m.group(2))
    body = data[end + 1:end + 1 + size]
    if len(body) != size:
        sys.exit("short file %s" % name)
    (outdir / name).write_bytes(body)
    lines.append("%s  %s  %d" % (hashlib.sha256(body).hexdigest(), name, size))
    pos = end + 1 + size
(outdir / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n")
print("\n".join(l[:12] + " " + l.split("  ", 1)[1] for l in lines))
