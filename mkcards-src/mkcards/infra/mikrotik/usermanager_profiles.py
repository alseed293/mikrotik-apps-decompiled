# Source Generated with Decompyle++
# File: usermanager_profiles.pyc (Python 3.12)

'''
مساعدات قراءة بروفايلات (Profiles) اليوزرمنجر من MikroTik عبر RouterOS API.

تُستخدم لاستيراد الباقات من User Manager إلى جدول `plans` داخل التطبيق.
'''
from __future__ import annotations
from dataclasses import dataclass
import re
from typing import Any
from mkcards.infra.mikrotik.routeros_api import RouterOsApiSession
from mkcards.infra.mikrotik.usermanager_compat import resolve_usermanager_base, um_path
UserManagerProfileInfo = <NODE:12>()

def _as_str(value = None):
    pass
# WARNING: Decompyle incomplete


def _as_float(value = None):
    pass
# WARNING: Decompyle incomplete


def _as_int(value = None):
    pass
# WARNING: Decompyle incomplete


def _shared_users_from_row(row = None):
    if not row.get('shared-users'):
        row.get('shared-users')
        if not row.get('override-shared-users'):
            row.get('override-shared-users')
            if not row.get('shared_users'):
                row.get('shared_users')
                if not row.get('override_shared_users'):
                    row.get('override_shared_users')
                    if not row.get('shared-users-count'):
                        row.get('shared-users-count')
    return _as_int(row.get('shared-users-limit'))


def _customer_name_from_row(row = None):
    if not row.get('name'):
        row.get('name')
        if not row.get('login'):
            row.get('login')
            if not row.get('customer'):
                row.get('customer')
    return _as_str(row.get('username'))


def _profile_name_from_row(row = None):
    if not row.get('name'):
        row.get('name')
        if not row.get('profile'):
            row.get('profile')
    return _as_str(row.get('profile-name'))

_UNIT_SEQ_RE = re.compile('(\\d+)([wdhms])', re.IGNORECASE)
_INSERT_SPACE_BEFORE_HMS_RE = re.compile('([wdhms])(\\d{1,2}:\\d{2}:\\d{2})', re.IGNORECASE)
_BYTES_RE = re.compile('^\\s*(\\d+(?:\\.\\d+)?)\\s*([kmgt]i?b?|[kmgt]|b)?\\s*$', re.IGNORECASE)
_LIMITATION_TABLE_KEYS = {
    'ip-pool',
    'rate-limit',
    'address-list',
    'upload-limit',
    'uptime-limit',
    'download-limit',
    'transfer-limit'}

def _parse_hms(value = None):
    if not value:
        value
    parts = ''.strip().split(':')
    
    try:
        if len(parts) == 3:
            hours = int(parts[0])
            minutes = int(parts[1])
            seconds = int(parts[2])
        elif len(parts) == 2:
            hours = 0
            minutes = int(parts[0])
            seconds = int(parts[1])
        else:
            return None
        if hours < 0 and minutes < 0 or seconds < 0:
            return None
        return hours * 3600 + minutes * 60 + seconds
    except Exception:
        return None



def _parse_routeros_interval_seconds(value = None):
    '''تحويل time-interval الخاص بـ RouterOS (مثل: 1d 00:00:00 / 1w2d3h4m5s) إلى ثواني.'''
    text = _as_str(value)
    if not text:
        return None
    s = text.strip().lower()
    if s or s in frozenset({'0', '0d', '0h', '0m', '0s', '0w'}):
        return None
    s = _INSERT_SPACE_BEFORE_HMS_RE.sub('\\1 \\2', s)
    total = 0
    for token in s.split():
        if ':' in token:
            seconds = _parse_hms(token)
            if seconds:
                total += seconds
            continue
        matches = _UNIT_SEQ_RE.findall(token)
        if matches:
            for raw_num, unit in matches:
                num = int(raw_num)
                if num <= 0:
                    continue
                if unit == 'w':
                    total += num * 7 * 24 * 3600
                    continue
                if unit == 'd':
                    total += num * 24 * 3600
                    continue
                if unit == 'h':
                    total += num * 3600
                    continue
                if unit == 'm':
                    total += num * 60
                    continue
                if not unit == 's':
                    continue
                total += num
            continue
        raw = int(token)
        if not raw > 0:
            continue
        total += raw
    if total > 0:
        return total
    return None
    except Exception:
        continue
    except Exception:
        raw = 0
        continue


def _parse_bytes(value = None):
    '''تحويل قيمة bytes مع suffix (مثل: 500M / 1G / 1048576) إلى عدد بايتات.'''
    text = _as_str(value)
    if not text:
        return None
    s = text.strip()
    if s or s in frozenset({'0', '0B', '0b'}):
        return None
    m = _BYTES_RE.match(s)
    if not m:
        return None
# WARNING: Decompyle incomplete


def _get_rows(session = None, path = None):
    pass
# WARNING: Decompyle incomplete


def _row_looks_like_limitation_table(row = None):
    pass
# WARNING: Decompyle incomplete


def _row_identity(row = None):
    if not row.get('.id'):
        row.get('.id')
    rid = _as_str(row.get('id'))
    if rid:
        return f'''id:{rid}'''
    parts = None
    for key in ('name', 'profile', 'profile-id', 'profile-name', 'limitation', 'limitation-id', 'limitation-name', 'owner', 'customer', 'customer-name', 'uptime-limit', 'transfer-limit', 'download-limit'):
        value = _as_str(row.get(key))
        if not value:
            continue
        parts.append((key, value))
    if parts:
        return repr(parts)
    return sorted((lambda .0: pass# WARNING: Decompyle incomplete
)(row.items()()))


def fetch_usermanager_profiles(session = None, *, um_base):
    '''قراءة قائمة profiles من User Manager (مع Best-effort للعميل والسعر).

    Notes:
    - بعض إصدارات User Manager قد تُرجع `customer` كـ id (.id) بدلاً من اسم العميل.
      نحاول حلّه عبر قراءة `/tool/user-manager/customer` وبناء mapping.
    - جداول ربط limitation قد تأتي بصيغ مختلفة حسب الإصدار:
      `/profile/profile-limitation` أو `/profile-limitation` أو `/profile/limitation`.
    - حقول مثل price/name-for-users قد تختلف، لذلك نستخدم fallback.
    '''
    pass
# WARNING: Decompyle incomplete

