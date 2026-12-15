# Source Generated with Decompyle++
# File: routeros_version.pyc (Python 3.12)

'''
RouterOS version detection helpers.

Used to choose version-specific User Manager command families at runtime.
'''
from __future__ import annotations
from dataclasses import dataclass
import re
from typing import TYPE_CHECKING, Any
if TYPE_CHECKING:
    from mkcards.infra.mikrotik.routeros_api import RouterOsApiSession
else:
    RouterOsApiSession = Any
_SESSION_VERSION_CACHE_ATTR = '_mkcards_routeros_version_info'
_VERSION_NUMBER_RE = re.compile('\\d+')
RouterOsVersionInfo = <NODE:12>()

def parse_routeros_version(value = None):
    if not value:
        value
    text = str('').strip()
    if not text:
        return RouterOsVersionInfo(raw = None, major = None, minor = None, patch = None)
# WARNING: Decompyle incomplete


def _first_row(rows = None):
    if isinstance(rows, dict):
        return rows
    if None(rows, list):
        for row in rows:
            if not isinstance(row, dict):
                continue
            
            return rows, row


def _package_version_from_rows(rows = None):
    if not isinstance(rows, list):
        return None
    preferred_names = {
        'routeros',
        'system'}
    for preferred in preferred_names:
        for row in rows:
            if not isinstance(row, dict):
                continue
            if not row.get('name'):
                row.get('name')
            name = str('').strip().lower()
            if not row.get('version'):
                row.get('version')
            version = str('').strip()
            if not name == preferred:
                continue
            if not version:
                continue
            
            
            return preferred_names, rows, version
    for str('').strip() in rows:
        if not isinstance(row, dict):
            continue
        if not row.get('version'):
            row.get('version')
        if not version:
            continue
        
        return rows, version


def detect_routeros_version(session = None):
    cached = getattr(session, _SESSION_VERSION_CACHE_ATTR, None)
    if isinstance(cached, RouterOsVersionInfo):
        return cached
    version_text = None
# WARNING: Decompyle incomplete

__all__ = [
    'RouterOsVersionInfo',
    'detect_routeros_version',
    'parse_routeros_version']
