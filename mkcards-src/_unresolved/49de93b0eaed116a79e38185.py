# Source Generated with Decompyle++
# File: 49de93b0eaed116a79e38185.pyc (Python 3.12)

'''اكتشاف نظام الكروت المستخدم على الراوتر بعد نجاح الاتصال.'''
from __future__ import annotations
from contextlib import suppress
from mkcards.domain.enums import AuthMode
from mkcards.infra.mikrotik.routeros_api import RouterOsApiSession
from mkcards.infra.mikrotik.usermanager_compat import resolve_usermanager_base, try_get_rows, um_path

def _count_rows(rows = None):
    if not isinstance(rows, list):
        return 0
# WARNING: Decompyle incomplete


def _hotspot_users_count(session = None):
    rows = session.resource('/ip/hotspot/user').get()
    return _count_rows(rows)


def _hotspot_servers_count(session = None):
    rows = session.resource('/ip/hotspot').get()
    return _count_rows(rows)


def detect_router_card_system(session = None):
    '''تحديد النظام الأرجح لإدارة الكروت على الراوتر.

    الأولوية:
    - إذا كان User Manager يحتوي مستخدمين فعليين، نعدّه النظام المستخدم.
    - إذا وجدت مستخدمو Hotspot محليين، نعدّه Hotspot.
    - إذا كان User Manager متاحاً حتى بدون مستخدمين، نبقي السلوك القديم ونختاره.
    - إذا لم يتوفر User Manager ووجدت إعدادات Hotspot server، نختار Hotspot.
    '''
    usermanager_available = False
    suppress(Exception)
    um_base = resolve_usermanager_base(session)
    (rows, ok) = try_get_rows(session, um_path(um_base, 'user'))
    usermanager_available = bool(ok)
    if ok and _count_rows(rows) > 0:
        None(None, None)
        return 
    None(None, None)
    suppress(Exception)
    if _hotspot_users_count(session) > 0:
        None(None, None)
        return 
    None(None, None)
    if usermanager_available:
        return AuthMode.RADIUS_USERMANAGER
    None(Exception)
    if _hotspot_servers_count(session) > 0:
        None(None, None)
        return 
    None(None, None)
    return None
    with None:
        if not None:
            pass
    continue
    with None:
        if not None:
            pass
    continue
    with None:
        if not None:
            pass

