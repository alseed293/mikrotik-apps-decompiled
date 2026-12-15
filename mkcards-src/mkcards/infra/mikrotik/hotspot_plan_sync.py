# Source Generated with Decompyle++
# File: hotspot_plan_sync.pyc (Python 3.12)

'''خدمة مستقلة لمزامنة باقات الهوتسبوت المحلية مع RouterOS.'''
from __future__ import annotations
from dataclasses import dataclass
from typing import Any
from mkcards.domain.entities import Plan, Router
from mkcards.infra.mikrotik.routeros_api import RouterOsApiSession
from mkcards.infra.mikrotik.usermanager_profiles import _parse_routeros_interval_seconds
HOTSPOT_USER_PROFILE_RESOURCE = '/ip/hotspot/user/profile'
HotspotPlanSyncResult = <NODE:12>()
HotspotUserProfileInfo = <NODE:12>()

def _as_str(value = None):
    pass
# WARNING: Decompyle incomplete


def _as_int(value = None):
    text = _as_str(value)
    if not text:
        return None
    if text.lower() in frozenset({'not used', 'inf', 'none', 'infinite', 'unlimited'}):
        return None
    
    try:
        number = int(float(text))
        if number > 0:
            return number
        return None
    except Exception:
        return None



def hotspot_plan_profile_name(plan = None):
    if not plan.hotspot_user_profile:
        plan.hotspot_user_profile
        if not plan.name:
            plan.name
    return str('').strip()


def _is_builtin_profile(profile_name = None):
    if not profile_name:
        profile_name
    return str('').strip().lower() in frozenset({'', 'default'})


def _profile_id_by_name(resource = None, profile_name = None):
    rows = resource.get()
    if not isinstance(rows, list):
        return None
    if not profile_name:
        profile_name
    wanted = str('').strip()
    for row in rows:
        if not isinstance(row, dict):
            continue
        if not row.get('name'):
            row.get('name')
        if str('').strip() != wanted:
            continue
        if not row.get('.id'):
            row.get('.id')
            if not row.get('id'):
                row.get('id')
        rid = str('').strip()
        if not rid:
            rid
        
        return rows, None


def fetch_hotspot_plan_profiles(*, router):
    '''قراءة بروفايلات مستخدمي Hotspot من الراوتر لاستيرادها كباقات محلية.'''
    session = RouterOsApiSession(router = router)
    resource = session.resource(HOTSPOT_USER_PROFILE_RESOURCE)
    rows = resource.get()
    None(None, None)
# WARNING: Decompyle incomplete


def _set_profile_name(resource = None, rid = None, profile_name = None):
    pass
# WARNING: Decompyle incomplete


def _hotspot_profile_payload(plan = None):
    payload = { }
    shared_users = getattr(plan, 'hotspot_shared_users', None)
# WARNING: Decompyle incomplete


def _set_profile_fields(resource = None, rid = None, payload = None):
    if not payload:
        return None
# WARNING: Decompyle incomplete


def _remove_profile(resource = None, rid = None):
    pass
# WARNING: Decompyle incomplete


def sync_hotspot_plan_profile(*, router, plan, previous_plan):
    '''إنشاء/تسمية بروفايل مستخدم هوتسبوت مخصص للباقة.'''
    profile_name = hotspot_plan_profile_name(plan)
# WARNING: Decompyle incomplete


def delete_hotspot_plan_profile(*, router, plan):
    '''حذف بروفايل مستخدم هوتسبوت مخصص عند حذف الباقة.'''
    profile_name = hotspot_plan_profile_name(plan)
    if _is_builtin_profile(profile_name):
        if not profile_name:
            profile_name
        return HotspotPlanSyncResult(profile_name = 'default', action = 'skipped_builtin')
    session = None(router = router)
    profiles = session.resource(HOTSPOT_USER_PROFILE_RESOURCE)
    rid = _profile_id_by_name(profiles, profile_name)
    if not rid:
        None(None, None)
        return 
    None(profiles, rid)
    None(None, None)
    return 
    with None:
        if not None, HotspotPlanSyncResult(profile_name = profile_name, action = 'deleted'):
            pass

