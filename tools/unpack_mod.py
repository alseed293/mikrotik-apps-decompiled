#!/usr/bin/env python3
"""unpack_mod.py — Extract obfuscated Python modules from MKCARDS-APP-MOD-V3 blobs.

Usage:
    python3 unpack_mod.py <app.zip> <output_dir>

What it does
------------
The MKCards app bundles Python sources inside
``assets/flutter_assets/app/app.zip``. Every module in that zip lives under
``x/<md5>.bin`` and has this layout::

    +0   18 bytes  b"MKCARDS-APP-MOD-V3\\x00"        magic marker
    +18   4 bytes  0xcb 0d 0d 0a                     CPython 3.12 .pyc magic
    +22   4 bytes  flags                             PEP 552 flags (0)
    +26   4 bytes  mtime
    +30   4 bytes  source_size
    +34  ...       raw marshal.dumps(co)             <-- NOT encrypted

So the "obfuscation" is only: renamed files, a 18-byte prefix, and a fake
filename ("<obf:md5>") inside the code object. This script reverses it and
writes standard, loadable ``.pyc`` files.

Also handles plain ``main.pyc`` in the same zip.
"""
import os
import sys
import zipfile
import marshal

MAGIC = b'MKCARDS-APP-MOD-V3\x00'
PY_MAGIC = b'\xcb\r\r\n'  # CPython 3.12
LEGACY_HEADER = PY_MAGIC + b'\x00' * 12


def find_code(body):
    """Find the code object start and load it, tolerating header variants."""
    for off in range(8, 64):
        if body[off] not in (0xe3,):  # TYPE_CODE 'c'
            continue
        try:
            return off, marshal.loads(body[off:])
        except (EOFError, ValueError, TypeError):
            continue
    return None, None


def process_zip(zip_path, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(os.path.join(out_dir, 'pyc'), exist_ok=True)
    ok = failed = 0
    with zipfile.ZipFile(zip_path) as z:
        for name in z.namelist():
            if not (name.startswith('x/') and name.endswith('.bin')):
                if name.endswith('.pyc'):
                    with open(os.path.join(out_dir, 'pyc', os.path.basename(name)), 'wb') as w:
                        w.write(z.read(name))
                continue
            raw = z.read(name)
            if not raw.startswith(MAGIC):
                print('skip (bad magic):', name)
                failed += 1
                continue
            body = raw[len(MAGIC):]
            offset, code = find_code(body)
            if code is None:
                print('FAIL:', name)
                failed += 1
                continue
            base = os.path.basename(name)[:-4]
            dst = os.path.join(out_dir, 'pyc', base + '.pyc')
            with open(dst, 'wb') as w:
                w.write(LEGACY_HEADER)
                marshal.dump(code, w)
            ok += 1
    print(f'unpacked: {ok}   failed: {failed}')
    print(f'-> {os.path.join(out_dir, "pyc")}')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    process_zip(sys.argv[1], sys.argv[2])