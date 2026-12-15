# Source Generated with Decompyle++
# File: app_updates.pyc (Python 3.12)

'''Parse and evaluate the small update manifest published by the control server.'''
from __future__ import annotations
from dataclasses import dataclass
import os
import re
import sys
from typing import Any, Mapping, Sequence
from urllib.parse import unquote, urlparse
_VERSION_PART_RE = re.compile('\\d+')
_SHA256_RE = re.compile('^[a-fA-F0-9]{64}$')
_TRUE_VALUES = frozenset({
    '1',
    'on',
    'yes',
    'true'})
_PLATFORM_ARTIFACT_RE = re.compile('^mkcards-(?P<platform>android|windows)-(?P<version>[A-Za-z0-9][A-Za-z0-9._+\\-]{0,79})-(?P<version_code>[1-9][0-9]{0,9})-[a-fA-F0-9]{8,64}\\.(?P<extension>apk|exe|msi)$', flags = re.IGNORECASE)
_PLATFORM_DOWNLOAD_EXTENSIONS = {
    'android': frozenset({
        '.apk'}),
    'windows': frozenset({
        '.exe',
        '.msi'}) }

def _clean_text(value = None, *, limit):
    if not value:
        value
    text = str('').strip()
    if not text:
        return None
    return text[:limit]


def _positive_int(value = None):
    
    try:
        if not value:
            value
        parsed = int(str('').strip())
        if parsed > 0:
            return parsed
        return None
    except (TypeError, ValueError):
        return None



def _flag(value = None, default = None):
    if isinstance(value, bool):
        return value
    if not value:
        value
    text = None('').strip().lower()
    if not text:
        return default
    return None in _TRUE_VALUES


def _version_key(value = None):
    '''Return a small SemVer-like key without adding another runtime dependency.'''
    text = _clean_text(value, limit = 80)
# WARNING: Decompyle incomplete


def compare_versions(left = None, right = None):
    '''Compare two version names, returning -1/0/1 or ``None`` when invalid.'''
    left_key = _version_key(left)
    right_key = _version_key(right)
# WARNING: Decompyle incomplete


def normalize_platform(value = None):
    text = _clean_text(value, limit = 40)
# WARNING: Decompyle incomplete


def current_version_code():
    '''Read the embedded build number without hashing or scanning release files.'''
    pass
# WARNING: Decompyle incomplete


def _is_safe_download_url(value = None):
    text = _clean_text(value, limit = 2048)
# WARNING: Decompyle incomplete


def _localized_text(payload = None, key = None, lang = None, *, limit):
    value = payload.get(key)
    if isinstance(value, Mapping):
        if not value.get(lang):
            value.get(lang)
            if not value.get('en'):
                value.get('en')
        return _clean_text(value.get('ar'), limit = limit)
    if not payload.get(f'''{key}_{lang}'''):
        payload.get(f'''{key}_{lang}''')
    return None(value, limit = limit)


def _localized_notes(payload = None, lang = None):
    value = payload.get('release_notes')
    if isinstance(value, Mapping):
        if not value.get(lang):
            value.get(lang)
            if not value.get('en'):
                value.get('en')
        value = value.get('ar')
    if not payload.get(f'''release_notes_{lang}'''):
        payload.get(f'''release_notes_{lang}''')
    value = value
    if isinstance(value, str):
        candidates = value.splitlines()
    elif not isinstance(value, Sequence) and isinstance(value, (bytes, bytearray)):
        candidates = value
    else:
        candidates = ()
    notes = []
    for candidate in candidates:
        text = _clean_text(candidate, limit = 240)
        if text and text not in notes:
            notes.append(text)
        if not len(notes) >= 6:
            continue
        candidates
        return tuple(notes)
    return tuple(notes)


def _artifact_release_identity(payload = None, *, platform):
    """Recover identity from the server's versioned artifact name.

    Older multi-platform manifests put release identity at the root, making a
    Windows publish look like an Android publish (and vice versa). The server
    already gives every stored artifact an immutable platform/version/code
    filename, so it is a safe compatibility source until all manifests carry
    identity inside each platform object.
    """
    filename = _clean_text(payload.get('artifact_filename'), limit = 240)
# WARNING: Decompyle incomplete


def _platform_payload(payload = None, platform = None):
    platforms = payload.get('platforms')
    if not isinstance(platforms, Mapping):
        return dict(payload)
    selected = None.get(platform)
    if isinstance(selected, Mapping) and platform in frozenset({'linux', 'macos', 'windows'}):
        selected = platforms.get('desktop')
    if not isinstance(selected, Mapping):
        selected = platforms.get('default')
    if not isinstance(selected, Mapping):
        return None
    resolved = dict(selected)
    declared_platform = _clean_text(resolved.get('platform'), limit = 40)
# WARNING: Decompyle incomplete


def _download_url_matches_platform(download_url = None, platform = None):
    pass
# WARNING: Decompyle incomplete

AppUpdateInfo = <NODE:12>()

def _is_older(*, current_version, current_code, target_version, target_code):
    pass
# WARNING: Decompyle incomplete


def evaluate_app_update(payload = None, *, current_version, current_code, platform):
    '''Return an actionable update only when the manifest is valid and newer.'''
    if not isinstance(payload, Mapping) or _flag(payload.get('enabled'), True):
        return None
    normalized_platform = normalize_platform(platform)
    resolved = _platform_payload(payload, normalized_platform)
# WARNING: Decompyle incomplete

__all__ = [
    'AppUpdateInfo',
    'compare_versions',
    'current_version_code',
    'evaluate_app_update',
    'normalize_platform']
