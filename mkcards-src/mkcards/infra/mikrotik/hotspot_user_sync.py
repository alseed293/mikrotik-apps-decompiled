# Source Generated with Decompyle++
# File: hotspot_user_sync.pyc (Python 3.12)

'''خدمة مستقلة لمزامنة مستخدمي الهوتسبوت المحلي من RouterOS.

هذا الملف مخصص للهوتسبوت فقط ولا يعتمد على User Manager.
'''
from __future__ import annotations
import re
from dataclasses import dataclass
from mkcards.domain.entities import Router
from mkcards.infra.mikrotik.routeros_api import RouterOsApiSession, RouterOsOptions
_DURATION_TOKEN_RE = re.compile('(\\d+)([wdhms])', re.IGNORECASE)
_DURATION_HMS_RE = re.compile('^(?:(\\d+)w)?(?:(\\d+)d)?(\\d{1,2}:\\d{2}:\\d{2})$', re.IGNORECASE)
_VALIDITY_COMMENT_RE = re.compile('(?:^|\\s*)\\[mkcards-validity=(\\d+)\\]', re.IGNORECASE)
HOTSPOT_USER_SYNC_SOCKET_TIMEOUT_SECONDS = 600
HotspotRouterUser = <NODE:12>()

def _as_int(value = None):
    pass
# WARNING: Decompyle incomplete


def parse_routeros_duration_seconds(value = None):
    '''تحويل مدة RouterOS الشائعة إلى ثوانٍ.'''
    pass
# WARNING: Decompyle incomplete


def parse_hotspot_validity_comment(value = None):
    """Read MKCards' independent Hotspot validity value from the user comment."""
    if not value:
        value
    match = _VALIDITY_COMMENT_RE.search(str(''))
# WARNING: Decompyle incomplete


def with_hotspot_validity_comment(value = None, *, validity_seconds):
    """Replace the validity marker while preserving the user's existing comment."""
    if not value:
        value
    base = _VALIDITY_COMMENT_RE.sub('', str('')).strip()
    marker = f'''[mkcards-validity={max(1, int(validity_seconds))}]'''
    return f'''{base} {marker}'''.strip()


def _routeros_bool(value = None):
    if not value:
        value
    return str('').strip().lower() in frozenset({'1', 'on', 'yes', 'true'})


def _sum_bytes(row = None):
    bytes_in = _as_int(row.get('bytes-in'))
    bytes_out = _as_int(row.get('bytes-out'))
# WARNING: Decompyle incomplete


def _positive_int(value = None):
    parsed = _as_int(value)
# WARNING: Decompyle incomplete


def _hotspot_limits(row = None):
    '''استخراج حدود RouterOS وتحديد انتهاء الاستهلاك دون أي اتصال إضافي.'''
    used_in = _as_int(row.get('bytes-in'))
    used_out = _as_int(row.get('bytes-out'))
    if not used_in:
        used_in
    if not used_out:
        used_out
    used_total = int(0) + int(0)
    total_limit = _positive_int(row.get('limit-bytes-total'))
    in_limit = _positive_int(row.get('limit-bytes-in'))
    out_limit = _positive_int(row.get('limit-bytes-out'))
    display_limit = total_limit
# WARNING: Decompyle incomplete


def normalize_hotspot_user_rows(rows = None):
    '''تحويل صفوف `/ip/hotspot/user` إلى قاموس username -> user.'''
    if not isinstance(rows, list):
        return { }
    users = None
# WARNING: Decompyle incomplete


def fetch_hotspot_users(router = None):
    '''قراءة مستخدمي الهوتسبوت المحلي من الراوتر.'''
    session = RouterOsApiSession(router = router, options = RouterOsOptions(socket_timeout = HOTSPOT_USER_SYNC_SOCKET_TIMEOUT_SECONDS))
    rows = session.resource('/ip/hotspot/user').get()
    None(None, None)
    return normalize_hotspot_user_rows(rows)
    with None:
        if not None:
            pass
# WARNING: Decompyle incomplete

