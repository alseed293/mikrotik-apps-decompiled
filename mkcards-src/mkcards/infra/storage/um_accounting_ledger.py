# Source Generated with Decompyle++
# File: um_accounting_ledger.pyc (Python 3.12)

'''منطق سجل الحسابات التراكمي لـ User Manager.







هذا الملف يفصل قلب المنطق عن `AppController` حتى يصبح قابلاً لإعادة



الاستخدام في سيرفر/خدمة خلفية بدون أي اعتماد على Flet.







الفكرة:



- نبني فهارس نشاط الجلسات من `sessions_rows`.



- نحوّل كل صف مستخدم من User Manager إلى "حالة محاسبية" موحدة.



- نحفظ السجل بشكل تراكمي بدون تكرار عبر upsert على `(router_id, username)`,



  مع `router_uid` كهوية مستقرة لإعادة الربط إذا حُذف الراوتر محلياً.



'''
from __future__ import annotations
from contextlib import suppress
import json
import re
from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path
from typing import Mapping
from sqlalchemy import delete, func, or_, select, update
from sqlalchemy.dialects.sqlite import insert as sqlite_insert
from sqlalchemy.orm import Session
from mkcards.infra.mikrotik.usermanager_profiles import _parse_bytes, _parse_routeros_interval_seconds
from mkcards.infra.storage.models import UmCardLedgerORM
from mkcards.infra.text_encoding import decode_legacy_text
UmSessionActivityIndex = <NODE:12>()
UmAccountingNormalizationContext = <NODE:12>()
NormalizedUmAccountingUser = <NODE:12>()

def _normalize_router_uid(value = dataclass(frozen = True)):
    if not value:
        value
    text = str('').strip().lower()
    if not text:
        text


def decode_um_text(value = None, *, strip):
    return decode_legacy_text(value, strip = strip)


def make_um_json_safe_value(value = None):
    pass
# WARNING: Decompyle incomplete


def make_um_json_safe_mapping(row = None):
    safe = { }
    for key, value in row.items():
        key_text = decode_um_text(key, strip = False)
        if not key_text:
            key_text = str(key)
        safe[key_text] = make_um_json_safe_value(value)
    return safe


def extract_accounting_profile_key(raw_json = None, *, fallback_profile):
    raw = { }
    if raw_json:
        suppress(Exception)
        parsed = json.loads(raw_json)
        if isinstance(parsed, dict):
            raw = parsed
        None(None, None)
    for key in ('mkc_profile_key', 'actual-profile', 'actual_profile', 'profile', 'profile-name'):
        value = raw.get(key)
        if not value:
            value
        text = str('').strip()
        if not text:
            continue
        
        return ('mkc_profile_key', 'actual-profile', 'actual_profile', 'profile', 'profile-name'), text
    if not fallback_profile:
        fallback_profile
    if not fallback:
        fallback
    return None
    with None:
        if not str('').strip():
            pass
    continue


def _as_int(value = None):
    pass
# WARNING: Decompyle incomplete


def _as_bool(value = None):
    pass
# WARNING: Decompyle incomplete


def _pick_str(row = None, *keys):
    pass
# WARNING: Decompyle incomplete


def _parse_routeros_datetime(value = None):
    pass
# WARNING: Decompyle incomplete


def build_um_session_activity_index(sessions_rows = None):
    bytes_by_user = { }
    uptime_by_user = { }
    first_session_by_user = { }
# WARNING: Decompyle incomplete


def normalize_um_accounting_user_row(row = None, *, session_index, context):
    pass
# WARNING: Decompyle incomplete


def build_synced_um_user_row(row = None, *, router_id, router_uid, sync_dt, created_at):
    return {
        'router_id': int(router_id),
        'router_uid': _normalize_router_uid(router_uid),
        'remote_id': row.remote_id,
        'customer': row.customer,
        'username': row.username,
        'disabled': bool(row.disabled),
        'expired': bool(row.expired),
        'profile': row.profile,
        'used_bytes': row.used_bytes,
        'limit_bytes': row.limit_bytes,
        'uptime_used_seconds': row.uptime_used_seconds,
        'uptime_limit_seconds': row.uptime_limit_seconds,
        'raw_json': row.raw_json,
        'created_at': created_at,
        'synced_at': sync_dt }


def build_um_accounting_ledger_row(row = None, *, router_id, router_uid, sync_dt):
    pass
# WARNING: Decompyle incomplete


def detach_um_accounting_ledger_rows(session = None, *, router_id, router_uid):
    normalized_uid = _normalize_router_uid(router_uid)
    if not normalized_uid:
        return 0
    result = session.execute(update(UmCardLedgerORM).where(UmCardLedgerORM.router_id == int(router_id)).values(router_id = None, router_uid = normalized_uid, present = False))
    if not result.rowcount:
        result.rowcount
    return int(0)


def rebind_um_accounting_ledger_rows(session = None, *, router_id, router_uid):
    normalized_uid = _normalize_router_uid(router_uid)
    if not normalized_uid:
        return 0
    router_id_int = int(router_id)
    session.execute(update(UmCardLedgerORM).where(UmCardLedgerORM.router_id == router_id_int).where(or_(UmCardLedgerORM.router_uid.is_(None), func.trim(UmCardLedgerORM.router_uid) == '', func.lower(func.trim(UmCardLedgerORM.router_uid)) != normalized_uid)).values(router_uid = normalized_uid))
    has_detached = session.execute(select(UmCardLedgerORM.id).where(UmCardLedgerORM.router_uid == normalized_uid).where(or_(UmCardLedgerORM.router_id.is_(None), UmCardLedgerORM.router_id != router_id_int)).limit(1)).scalar_one_or_none()
# WARNING: Decompyle incomplete


def upsert_um_accounting_ledger_rows(session = None, *, router_id, router_uid, ledger_rows, sync_dt, insert_chunk_size):
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'UmSessionActivityIndex',
    'UmAccountingNormalizationContext',
    'NormalizedUmAccountingUser',
    'decode_um_text',
    'make_um_json_safe_mapping',
    'make_um_json_safe_value',
    'build_um_session_activity_index',
    'normalize_um_accounting_user_row',
    'build_synced_um_user_row',
    'build_um_accounting_ledger_row',
    'detach_um_accounting_ledger_rows',
    'extract_accounting_profile_key',
    'rebind_um_accounting_ledger_rows',
    'upsert_um_accounting_ledger_rows']
