#!/usr/bin/env python3
"""recover_names.py — Recover real module paths for the obfuscated code objects.

The MKCards obfuscator replaces ``co_filename`` with ``<obf:md5>`` but leaves
everything else intact. Two reliable signals leak the original path:

1. **Docstrings.** Most modules start with ``mkcards.<pkg>.<mod>  description``.
2. **Import graph.** Other modules import ``from mkcards.x.y import A, B``; a
   candidate module is the one whose top-level ``co_names`` export all of A, B.

Usage:
    python3 recover_names.py <pyc_dir> [-o module_map.json]
"""
import os
import sys
import json
import glob
import re
import dis
import marshal
import argparse

RE_MOD = re.compile(r'\bmkcards(?:\.[A-Za-z0-9_]+)+')


def load_pyc(path):
    data = open(path, 'rb').read()
    return marshal.loads(data[16:])


def imported_symbols(co):
    """dotted module -> set of names imported from it (recursively)."""
    out = {}
    stack = [co]
    while stack:
        c = stack.pop()
        cur = None
        try:
            for ins in dis.get_instructions(c):
                if ins.opname == 'IMPORT_NAME':
                    cur = ins.argval
                elif ins.opname == 'IMPORT_FROM' and cur:
                    out.setdefault(cur, set()).add(ins.argval)
        except Exception:
            pass
        stack.extend(k for k in c.co_consts if hasattr(k, 'co_code'))
    return out


def inner_names(co):
    out = set()
    stack = [co]
    while stack:
        c = stack.pop()
        for k in c.co_consts:
            if hasattr(k, 'co_code'):
                out.add(k.co_name)
                stack.append(k)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pyc_dir')
    ap.add_argument('-o', '--output', default='module_map.json')
    args = ap.parse_args()

    code = {}
    for p in sorted(glob.glob(os.path.join(args.pyc_dir, '*.pyc'))):
        code[os.path.basename(p)[:-4]] = load_pyc(p)

    resolved = {}

    # --- Pass 1: docstrings
    for base, co in code.items():
        doc = co.co_consts[0] if co.co_consts and isinstance(co.co_consts[0], str) else ''
        m = RE_MOD.search(doc)
        if m:
            resolved[base] = m.group(0)

    # --- Pass 2: import graph (public symbols)
    imports = {}
    for co in code.values():
        for d, names in imported_symbols(co).items():
            imports.setdefault(d, set()).update(names)

    for _round in range(6):
        missing = {d: s for d, s in imports.items()
                   if d.startswith('mkcards') and d not in set(resolved.values())}
        cands = []
        for base, co in code.items():
            if base in resolved:
                continue
            syms = {n for n in co.co_names if not n.startswith('_')}
            for d, wanted in missing.items():
                pub = {w for w in wanted if not w.startswith('_')}
                if not pub:
                    continue
                score = len(syms & pub) / len(pub)
                if score >= 0.6:
                    cands.append((score, base, d))
        cands.sort(reverse=True)
        used_b, used_d, added = set(), set(), 0
        for score, base, d in cands:
            if base in used_b or d in used_d:
                continue
            resolved[base] = d
            used_b.add(base)
            used_d.add(d)
            added += 1
        if not added:
            break

    # --- Pass 3: class-name evidence for what remains
    missing = {d for d in imports if d.startswith('mkcards.') and d not in set(resolved.values())}
    for base, co in code.items():
        if base in resolved:
            continue
        inn = inner_names(co)
        for d in sorted(missing):
            pub = {w for w in imports[d] if not w.startswith('_')}
            if pub and pub <= inn:
                resolved[base] = d
                missing.discard(d)
                break

    json.dump(resolved, open(args.output, 'w'), indent=1, sort_keys=True, ensure_ascii=False)
    print(f'resolved {len(resolved)} / {len(code)} modules -> {args.output}')


if __name__ == '__main__':
    main()