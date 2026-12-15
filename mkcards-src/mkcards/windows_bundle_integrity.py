# Source Generated with Decompyle++
# File: windows_bundle_integrity.pyc (Python 3.12)

from __future__ import annotations
import base64
import hashlib
import json
import os
import sys
import threading
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Any
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from mkcards.runtime_bootstrap import load_runtime_profile
_MANIFEST_NAME = 'mkcards_install_manifest.json'
_MANIFEST_SCHEMA = 'mkcards-windows-bundle-v1'
_EXECUTABLE_SUFFIXES = frozenset({
    '.py',
    '.bin',
    '.dll',
    '.exe',
    '.pyc',
    '.pyd',
    '.zip'})
_CACHE_LOCK = threading.Lock()
_CACHED_REPORT: "'WindowsBundleIntegrityReport | None'" = None
WindowsBundleIntegrityReport = <NODE:12>()

def _b64u_decode(value = None):
    if not value:
        value
    text = str('').strip()
    return base64.urlsafe_b64decode(text + '=' * ((4 - len(text) % 4) % 4))


def _unsigned_manifest(payload = None):
    unsigned = json.loads(json.dumps(payload, ensure_ascii = False))
    unsigned.pop('signature', None)
    return unsigned


def canonical_windows_bundle_manifest_bytes(payload = None):
    return json.dumps(_unsigned_manifest(payload), ensure_ascii = True, separators = (',', ':'), sort_keys = True).encode('utf-8')


def _sha256_file(path = None):
    pass
# WARNING: Decompyle incomplete


def _normalize_manifest_path(value = None):
    if not value:
        value
    text = str('').strip()
    if text and '\x00' in text and '\\' in text or text.startswith('/'):
        return None
    path = PurePosixPath(text)
    if path.as_posix() != text:
        return None
    if (lambda .0: pass# WARNING: Decompyle incomplete
)(path.parts()):
        return None
    return text


def _path_has_link_or_junction(path = None, *, root):
    current = path
    if current != root:
        
        try:
            if current.is_symlink():
                return True
                
                try:
                    is_junction = getattr(current, 'is_junction', None)
                    if callable(is_junction) and bool(is_junction()):
                        return True
                    current = current.parent
                    if current != root:
                        continue
                    return False
                except OSError:
                    return True




def _embedded_profile_public_key_sha256():
    profile = load_runtime_profile()
    runtime_profile = profile.get('runtime_profile')
    if not isinstance(runtime_profile, dict):
        return None
    if not runtime_profile.get('public_key_sha256'):
        runtime_profile.get('public_key_sha256')
    value = str('').strip().lower()
    if len(value) != 64 or (lambda .0: pass# WARNING: Decompyle incomplete
)(value()):
        return None
    return value


def verify_windows_bundle(app_root = None, *, force):
    pass
# WARNING: Decompyle incomplete


def _verify_windows_bundle_root(root = None, *, expected_key_hash):
    manifest_path = root / _MANIFEST_NAME
# WARNING: Decompyle incomplete


def enforce_windows_bundle_at_startup():
    if not sys.platform != 'win32' or bool(getattr(sys, 'frozen', False)):
        return WindowsBundleIntegrityReport(True)
    report = None(force = True)
    if not report.verified:
        if not report.issue_code:
            report.issue_code
        raise SystemExit('windows_bundle_integrity_invalid')
    return report


def current_windows_bundle_sha256():
    report = verify_windows_bundle()
    if report.verified:
        return report.bundle_sha256

__all__ = [
    'WindowsBundleIntegrityReport',
    'canonical_windows_bundle_manifest_bytes',
    'current_windows_bundle_sha256',
    'enforce_windows_bundle_at_startup',
    'verify_windows_bundle']
