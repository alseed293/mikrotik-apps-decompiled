# Source Generated with Decompyle++
# File: usermanager_compat.pyc (Python 3.12)

'''
User Manager (UM) compatibility helpers.

RouterOS + User Manager paths differ by major version:
- RouterOS v6 uses `/tool/user-manager/...`
- RouterOS v7 uses `/user-manager/...`

The rest of the codebase should avoid hard-coding one path and instead
resolve the version-appropriate base path at runtime.
'''
from __future__ import annotations
import threading
import time
from typing import Any
from routeros_api import exceptions as ros_exceptions
from mkcards.infra.mikrotik.routeros_api import RouterOsApiSession
from mkcards.infra.mikrotik.routeros_version import detect_routeros_version
UM_BASE_CANDIDATES: 'tuple[str, ...]' = ('/tool/user-manager', '/user-manager')
_SESSION_UM_BASE_CACHE_ATTR = '_mkcards_um_base'
_UM_BASE_CACHE_LOCK = threading.Lock()
_UM_BASE_CACHE: 'dict[tuple[str, int, str, str, str], tuple[float, str]]' = { }

def _um_base_cache_ttl_sec():
    return 1800


def _um_base_cache_key(session = None, *, probe_suffix):
    router = getattr(session, '_router', None)
    if not getattr(router, 'host', ''):
        getattr(router, 'host', '')
    host = str('')
    if not getattr(router, 'username', ''):
        getattr(router, 'username', '')
    username = str('')
    if not getattr(router, 'router_uid', ''):
        getattr(router, 'router_uid', '')
    router_uid = str('')
    
    try:
        if not getattr(router, 'port', 0):
            getattr(router, 'port', 0)
        port = int(0)
        if not probe_suffix:
            probe_suffix
        if not str('').strip().lower():
            str('').strip().lower()
        return (host, port, username, router_uid, 'profile')
    except Exception:
        port = 0
        continue



def _get_cached_um_base(session = None, *, probe_suffix):
    key = _um_base_cache_key(session, probe_suffix = probe_suffix)
    _UM_BASE_CACHE_LOCK
    entry = _UM_BASE_CACHE.get(key)
# WARNING: Decompyle incomplete


def _set_cached_um_base(session = None, *, probe_suffix, base):
    if not base:
        base
    clean_base = str('').strip()
    if not clean_base:
        return None
    key = _um_base_cache_key(session, probe_suffix = probe_suffix)
    _UM_BASE_CACHE_LOCK
    _UM_BASE_CACHE[key] = (time.monotonic(), clean_base)
    None(None, None)
    return None
    with None:
        if not None:
            pass


def is_no_such_command_error(exc = None):
    """Best-effort check for 'path does not exist' RouterOS errors."""
    pass
# WARNING: Decompyle incomplete


def _is_socket_error(exc = None):
    pass
# WARNING: Decompyle incomplete


def _has_socket_error(exc = None):
    seen = set()
    current = exc
# WARNING: Decompyle incomplete


def um_path(base = None, suffix = None):
    """Join UM base path with a resource suffix (e.g. base + 'profile/limitation')."""
    if not base:
        base
    base_clean = str('').strip().rstrip('/')
    if not suffix:
        suffix
    suf = str('').strip()
    if suf.startswith('/'):
        suf = suf[1:]
    if suf:
        return f'''{base_clean}/{suf}'''


def is_root_usermanager_base(base = None):
    if not base:
        base
    return str('').strip().rstrip('/') == '/user-manager'


def preferred_um_base_candidates(session = None):
    pass
# WARNING: Decompyle incomplete


def try_get_rows(session = None, path = None, *, query):
    '''Return (rows, ok). ok=False means the request failed (unsupported/connection/etc).'''
    pass
# WARNING: Decompyle incomplete


def resolve_usermanager_base(session = None, *, probe_suffix):
    '''Resolve the working UM base path for this router/session.

    Raises:
        ValueError("err_um_not_supported") if UM is not available on the router.
    '''
    pass
# WARNING: Decompyle incomplete

