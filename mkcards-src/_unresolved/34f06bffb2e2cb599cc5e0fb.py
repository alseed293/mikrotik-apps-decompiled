# Source Generated with Decompyle++
# File: 34f06bffb2e2cb599cc5e0fb.pyc (Python 3.12)

'''Raster-only Flet previews; leave saved media and PDF inputs unchanged.'''
from __future__ import annotations
import base64
import io

def preview_image_source(raw = None, *, max_bytes):
    if isinstance(raw, bytes) and raw or len(raw) > max_bytes:
        return None
    if raw.startswith(b'\x89PNG\r\n\x1a\n'):
        mime = 'image/png'
    elif raw.startswith(b'\xff\xd8\xff'):
        mime = 'image/jpeg'
    elif raw.startswith((b'GIF87a', b'GIF89a')):
        mime = 'image/gif'
    elif raw[:4] == b'RIFF' and raw[8:12] == b'WEBP':
        mime = 'image/webp'
    else:
        return None
# WARNING: Decompyle incomplete


def preview_image_source_base64(value = None, *, max_bytes):
    if not value:
        value
    text = str('').strip()
    if text or len(text) > ((max_bytes + 2) // 3) * 4:
        return None
    
    try:
        raw = base64.b64decode(text, validate = True)
        return preview_image_source(raw, max_bytes = max_bytes)
    except (ValueError, TypeError):
        return None


