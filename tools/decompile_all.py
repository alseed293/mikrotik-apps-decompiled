#!/usr/bin/env python3
"""decompile_all.py — Run pycdc over every .pyc and grade the result.

Build pycdc first::

    git clone --depth 1 https://github.com/zrax/pycdc
    cd pycdc && cmake -S . -B build && cmake --build build -j

Usage:
    python3 decompile_all.py <pyc_dir> <src_out> [--pycdc PATH]
"""
import argparse
import os
import re
import subprocess
import glob
import json
from collections import Counter


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pyc_dir')
    ap.add_argument('src_out')
    ap.add_argument('--pycdc', default='pycdc')
    args = ap.parse_args()

    report = []
    for pyc in sorted(glob.glob(os.path.join(args.pyc_dir, '**', '*.pyc'), recursive=True)):
        rel = os.path.relpath(pyc, args.pyc_dir)[:-4]
        dst = os.path.join(args.src_out, rel + '.py')
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        try:
            p = subprocess.run([args.pycdc, pyc], capture_output=True, text=True, timeout=180)
        except subprocess.TimeoutExpired:
            report.append({'module': rel, 'status': 'timeout'})
            continue
        src = p.stdout
        open(dst, 'w').write(src)
        unsupported = len(re.findall(r'^Unsupported opcode:', src, re.M))
        broken = (not src.strip()) or 'Could not load' in p.stderr
        status = 'failed' if broken else ('partial' if unsupported else 'ok')
        report.append({'module': rel, 'status': status, 'unsupported': unsupported,
                       'bytes': len(src)})

    print(Counter(r['status'] for r in report))
    json.dump(report, open(os.path.join(args.src_out, '..', 'decompile_report.json'), 'w'), indent=1)


if __name__ == '__main__':
    main()