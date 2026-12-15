# Source Generated with Decompyle++
# File: hotspot_login.pyc (Python 3.12)

'''Helpers for resolving and building MikroTik HotSpot login URLs.'''
from __future__ import annotations
import ipaddress
from typing import Protocol
from urllib.parse import urlencode, urlsplit, urlunsplit

class _RouterOsResource(Protocol):
    
    def get(self, **kwargs):
        pass



class _RouterOsSession(Protocol):
    
    def resource(self = None, path = None):
        pass



def _rows(value = None):
    if isinstance(value, dict):
        return [
            value]
    if not None(value, (list, tuple)):
        return []
# WARNING: Decompyle incomplete


def _row_text(row = None, *keys):
    for key in keys:
        if not row.get(key):
            row.get(key)
        value = str('').strip()
        if not value:
            continue
        
        return keys, value
    return ''


def _is_enabled(row = None):
    disabled = _row_text(row, 'disabled').lower()
    return disabled not in frozenset({'1', 'on', 'yes', 'true'})


def _usable_hotspot_address(value = None):
    if not value:
        value
    text = str('').strip()
    if text or text.lower() in frozenset({'::', '0.0.0.0', 'none', 'null'}):
        return ''
    return text


def normalize_hotspot_login_url(address = None):
    '''Return an absolute ``/login`` URL from a DNS name, IP, or URL.'''
    raw = _usable_hotspot_address(address)
    if not raw:
        return ''
    if raw.startswith('//'):
        raw = f'''http:{raw}'''
# WARNING: Decompyle incomplete


def build_hotspot_login_url(address = None, *, username, password):
    '''Build the per-card URL encoded into the QR image.'''
    base_url = normalize_hotspot_login_url(address)
    if not base_url:
        return ''
    if not username:
        username
    if not password:
        password
    query = urlencode({
        'username': str(''),
        'password': str('') })
    return f'''{base_url}?{query}'''


def resolve_hotspot_login_address(session = None, *, profile_name, fallback):
    '''Resolve ``dns-name`` then ``hotspot-address`` from the relevant profile.

    The explicitly configured HotSpot server profile wins.  Without one, the
    profiles referenced by enabled ``/ip/hotspot`` servers are tried before
    the remaining profiles.
    '''
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'build_hotspot_login_url',
    'normalize_hotspot_login_url',
    'resolve_hotspot_login_address']
