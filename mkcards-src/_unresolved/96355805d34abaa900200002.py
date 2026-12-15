# Source Generated with Decompyle++
# File: 96355805d34abaa900200002.pyc (Python 3.12)

'''Robust text decoding for RouterOS/User Manager data sources.'''
from __future__ import annotations
from contextlib import suppress
import re
import unicodedata
_TEXT_ENCODINGS = ('utf-8-sig', 'utf-8', 'utf-16', 'utf-16-le', 'utf-16-be', 'cp1256', 'cp1251', 'cp1254', 'cp1250', 'cp1252', 'cp1258', 'iso8859_6', 'gb18030', 'shift_jis', 'cp932', 'euc_kr', 'latin-1')
_LATIN_MOJIBAKE_SOURCE_ENCODINGS = ('latin-1', 'cp1252')
_ARABIC_UTF8_MOJIBAKE_SOURCE_ENCODINGS = ('cp1256',)
_CJK_MOJIBAKE_SOURCE_ENCODINGS = ('gb18030', 'shift_jis', 'cp932')
_HEX_ESCAPE_RE = re.compile('\\\\x([0-9A-Fa-f]{2})')
_HEX_ESCAPE_RUN_RE = re.compile('(?:\\\\x[0-9A-Fa-f]{2})+')

def _script_name(ch = None):
    code = ord(ch)
    if not  <= 1536, code or 1536, code <= 1791:
        pass
    
    if not  <= 1872, code or 1872, code <= 1919:
        pass
    
    if  <= 2208, code or 2208, code <= 2303:
        return 'arabic'
    else:
        return 'arabic'
    if  <= 1024, code or 1024, code <= 1327:
        return 'cyrillic'
    if not  <= 19968, code or 19968, code <= 40959:
        pass
    
    if  <= 13312, code or 13312, code <= 19903:
        return 'cjk'
    else:
        return 'cjk'
    if  <= 12352, code or 12352, code <= 12543:
        return 'japanese'
    if  <= 44032, code or 44032, code <= 55215:
        return 'korean'
    if 'LATIN' in name:
        return 'latin'


def _decoded_text_score(text = None):
    if not text:
        return -10000
    score = 0
    scripts = { }
    letters = 0
    printable = 0
    for ch in text:
        if ch == '�':
            score -= 120
            continue
        category = unicodedata.category(ch)
        if ch == '\x00':
            score -= 80
            continue
        if category.startswith('C') and ch not in '\t\r\n':
            score -= 35
            continue
        if ch.isprintable() or ch in '\t\r\n':
            printable += 1
            score += 1
        if category.startswith('L'):
            letters += 1
            score += 4
            script = _script_name(ch)
            if not script:
                continue
            scripts[script] = scripts.get(script, 0) + 1
            continue
        if category.startswith('N'):
            score += 2
            continue
        if not category.startswith(('P', 'S', 'Z')):
            continue
        score += 0.6
    if printable:
        score += 8 * (printable / max(1, len(text)))
    if letters and scripts:
        dominant = max(scripts.values())
        score += 16 * (dominant / max(1, letters))
        if scripts.get('arabic', 0):
            score += 10 * (scripts['arabic'] / max(1, letters))
        if len(scripts) > 1:
            score -= 5 * (len(scripts) - 1)
    return score


def _looks_like_mojibake(text = None):
    if text or text.isascii():
        return False
    scripts = { }
    suspicious_latin = 0
    for ch in text:
        script = _script_name(ch)
        if script:
            scripts[script] = scripts.get(script, 0) + 1
        if not ch in 'ÃãÂâÄäÅåÇçÈÉÊËÌÍÎÏÐÑÒÓÔÕÖØÙÚÛÜÝÞßáàíìîïóòõôúùûüýÿŞşŢţŽž':
            continue
        suspicious_latin += 1
    if scripts.get('cjk', 0) and scripts.get('japanese', 0) or scripts.get('korean', 0):
        return True
    latin_count = scripts.get('latin', 0)
    arabic_count = scripts.get('arabic', 0)
    cyrillic_count = scripts.get('cyrillic', 0)
    if arabic_count and _looks_like_arabic_utf8_mojibake(text):
        return True
    if suspicious_latin >= 2:
        suspicious_latin >= 2
        if arabic_count == 0:
            arabic_count == 0
            if cyrillic_count == 0:
                cyrillic_count == 0
    return latin_count >= suspicious_latin


def _looks_like_arabic_utf8_mojibake(text = None):
    pass
# WARNING: Decompyle incomplete


def _mojibake_source_encodings(text = None):
    pass
# WARNING: Decompyle incomplete


def _could_be_utf16_without_bom(raw = None):
    if len(raw) < 4 or len(raw) % 2:
        return False
    odd_low_controls = (lambda .0: pass# WARNING: Decompyle incomplete
)(raw[1::2]())
    even_low_controls = (lambda .0: pass# WARNING: Decompyle incomplete
)(raw[0::2]())
    half_len = len(raw) // 2
    if not odd_low_controls / half_len >= 0.5:
        odd_low_controls / half_len >= 0.5
    return even_low_controls / half_len >= 0.5


def _recover_mojibake_text(text = None):
    if not _looks_like_mojibake(text):
        return text
    best_text = None
    best_score = _decoded_text_score(text)
    for source_encoding in _mojibake_source_encodings(text):
        raw = text.encode(source_encoding)
        recovered_candidates = []
        for target_encoding in ('utf-8-sig', 'utf-8'):
            suppress(Exception)
            candidate = raw.decode(target_encoding)
            if candidate:
                recovered_candidates.append(candidate)
            None(None, None)
    recovered = decode_legacy_text(raw, strip = False)
    if recovered:
        recovered_candidates.append(recovered)
    seen = set()
# WARNING: Decompyle incomplete


def _decode_literal_hex_escapes(text = None):
    '''Decode RouterOS strings returned as literal ``\\xHH`` byte sequences.'''
    pass
# WARNING: Decompyle incomplete


def _detected_encoding_candidates(raw = None):
    suppress(Exception)
    from_bytes = from_bytes
    import charset_normalizer
    matches = from_bytes(raw)
    out = []
    for match in list(matches)[:8]:
        if not getattr(match, 'encoding', ''):
            getattr(match, 'encoding', '')
        enc = str('').strip()
        if not enc:
            continue
        if not enc not in out:
            continue
        out.append(enc)
    None(None, None)
    return 
    with None:
        if not None, out:
            pass
    return []


def decode_legacy_text(value = None, *, strip):
    '''Decode text that may come from RouterOS API or SQLite with legacy encodings.'''
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'decode_legacy_text']
