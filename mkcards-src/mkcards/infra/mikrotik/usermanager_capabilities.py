# Source Generated with Decompyle++
# File: usermanager_capabilities.pyc (Python 3.12)

'''
Best-effort configuration helpers for User Manager profiles/limitations.

We apply plan validity/time/download limits to User Manager profiles before provisioning.
The API fields vary between RouterOS versions, so we try multiple key names and fall back
gracefully when a field is not supported.
'''
from __future__ import annotations
import logging
import os
import re
import time
from contextlib import contextmanager
from dataclasses import replace
from typing import Any
from routeros_api import exceptions as ros_exceptions
from mkcards.domain.entities import Plan
from mkcards.domain.enums import AuthMode
from mkcards.infra.mikrotik.routeros_api import RouterOsApiSession
from mkcards.infra.mikrotik.routeros_version import detect_routeros_version
from mkcards.infra.mikrotik.usermanager_capabilities import UserManagerCapabilityProfile, prefer_observed_field, remember_usermanager_capability_observation, select_usermanager_capabilities
from mkcards.infra.mikrotik.usermanager_compat import is_root_usermanager_base, resolve_usermanager_base, um_path
from mkcards.infra.mikrotik.usermanager_profiles import _parse_bytes as _parse_um_bytes, _parse_routeros_interval_seconds as _parse_um_interval
_LOG = logging.getLogger('mkcards')
_SETTINGS_ERROR_KEY = 'err_um_apply_settings_failed'
_DOWNLOAD_LIMIT_RE = re.compile('^\\s*(\\d+(?:\\.\\d+)?)\\s*([kmgt]i?b?|[kmgt]|b)?\\s*$', re.IGNORECASE)
_ROOT_V7_UM_ADD_SOCKET_TIMEOUT_S = 25
_ROOT_V7_UM_ID_WAIT_DELAYS_ENV = 'MKCARDS_UM_V7_LIMITATION_ID_WAIT_DELAYS_SEC'

def _is_routeros_item_id(value = None):
    if not value:
        value
    return str('').strip().startswith('*')


def _env_flag(name = None, default = None):
    raw = os.environ.get(name)
# WARNING: Decompyle incomplete


def _env_float_sequence(name = None, default = None):
    raw = os.environ.get(name)
# WARNING: Decompyle incomplete


def _is_socket_error(exc = None):
    pass
# WARNING: Decompyle incomplete


def _is_transport_socket_error(exc = None):
    pass
# WARNING: Decompyle incomplete


def _is_timeout_like_error(exc = None):
    pass
# WARNING: Decompyle incomplete


def _has_socket_error(exc = None):
    seen = set()
    current = exc
# WARNING: Decompyle incomplete


def _coerce_socket_timeout(value = None):
    pass
# WARNING: Decompyle incomplete


def _current_session_socket_timeout(session = None):
    options = getattr(session, '_options', None)
    options_timeout = _coerce_socket_timeout(getattr(options, 'socket_timeout', None))
# WARNING: Decompyle incomplete


def _set_session_options_socket_timeout(session = None, timeout_s = None):
    options = getattr(session, '_options', None)
# WARNING: Decompyle incomplete


def _set_session_pool_socket_timeout(session = None, timeout_s = None):
    pool = getattr(session, '_pool', None)
# WARNING: Decompyle incomplete

_temporary_session_socket_timeout = (lambda session = None, timeout_s = None: pass# WARNING: Decompyle incomplete
)()

def ensure_usermanager_profile_settings(session = None, plan = None, *, um_base, apply_optional_profile_fields):
    for attempt in range(2):
        
        return range(2), _ensure_usermanager_profile_settings_once(session, plan, um_base = um_base, apply_optional_profile_fields = apply_optional_profile_fields)
    return None
    except Exception:
        if not attempt >= 1 or _has_socket_error(exc):
            raise 
        _LOG.info('um_profile_settings: socket error detected, reconnecting and retrying once')
        session.reconnect()
        None = None
        exc = None
        del exc
        continue
        exc = None
        del exc


def _ensure_usermanager_profile_settings_once(session = None, plan = None, *, um_base, apply_optional_profile_fields):
    '''Apply plan validity/time/download limits to User Manager profile (best-effort).'''
    if plan.auth_mode != AuthMode.RADIUS_USERMANAGER:
        return None
    if not plan.usermanager_profile:
        return None
    validity_seconds = _plan_validity_seconds(plan)
    time_seconds = _plan_time_seconds(plan)
    download_limit = _plan_download_limit(plan)
    if not um_base:
        um_base
    um_base = resolve_usermanager_base(session)
# WARNING: Decompyle incomplete


def _find_profile_row(session = None, profile_name = None, *, um_base):
    if not profile_name:
        profile_name
    target = str('').strip()
    if not target:
        return None
    for key in ('name', 'profile', 'profile-name'):
        rows = _get_rows(session, um_path(um_base, 'profile'), query = {
            key: target })
        row = _find_profile_row_in(rows, profile_name) if rows else None
        if not row:
            continue
        
        return ('name', 'profile', 'profile-name'), row
    if not rows:
        return None
    return _find_profile_row_in(rows, profile_name)


def _find_limitation_row(session = None, limitation_name = None, customer_name = None, *, um_base):
    if not limitation_name:
        limitation_name
    target = str('').strip()
    if not target:
        return None
    used_full_scan = False
    (rows, ok) = _try_get_rows(session, um_path(um_base, 'limitation'), query = {
        'name': target })
    if not ok and rows:
        if is_root_usermanager_base(um_base):
            rows = _get_rows(session, um_path(um_base, 'limitation'))
            used_full_scan = True
            if not rows:
                return None
                return None
    if not ok:
        rows = _get_rows(session, um_path(um_base, 'limitation'))
        used_full_scan = True
        if not rows:
            return None
    target = target.lower()
    matched_without_id = None
    for row in rows:
        if not isinstance(row, dict):
            continue
        if not row.get('name'):
            row.get('name')
            if not row.get('limitation'):
                row.get('limitation')
        name = _as_str(row.get('limitation-name'))
        if name or name.strip().lower() != target:
            continue
        if not row.get('owner'):
            row.get('owner')
            if not row.get('customer'):
                row.get('customer')
        owner = _as_str(row.get('customer-name'))
        if customer_name and owner and owner.strip().lower() != customer_name.strip().lower():
            continue
        if not row.get('.id'):
            row.get('.id')
            if not row.get('id'):
                row.get('id')
        if _as_str(row.get('numbers')):
            
            return rows, row
        rows
# WARNING: Decompyle incomplete


def _recover_limitation_row_after_add_error(*, session, um_base, profile_name, limitation_name, customer_name, exc):
    if not _has_socket_error(exc):
        return None
# WARNING: Decompyle incomplete


def _wait_for_limitation_row_id(*, session, um_base, limitation_name, customer_name):
    best_row = None
    capability_profile = select_usermanager_capabilities(version_info = detect_routeros_version(session), um_base = um_base)
    if not capability_profile.limitation_id_wait_delays_s:
        capability_profile.limitation_id_wait_delays_s
    delays = _env_float_sequence(_ROOT_V7_UM_ID_WAIT_DELAYS_ENV, (5, 7, 10, 15))
# WARNING: Decompyle incomplete


def _recover_profile_limitation_link_after_add_error(*, session, path, use_root_v7_mapping, root_v7_mapping_path, profile_key, profile_name, limitation_name, profile_targets, limitation_targets, exc):
    if not _has_socket_error(exc):
        return False
    for delay_s in (0, 0.2, 0.6):
        if delay_s > 0:
            time.sleep(delay_s)
        rows = []
        if use_root_v7_mapping and path == root_v7_mapping_path:
            (rows, ok) = _try_get_rows(session, path, query = None)
            if not ok:
                rows = []
            elif not profile_key:
                profile_key
        for query in ({
            'profile': profile_name }, {
            'profile': profile_name }, {
            'profile-name': profile_name }, None):
            (rows, ok) = _try_get_rows(session, path, query = query)
            if not ok:
                continue
            if not rows:
                continue
            ({
                'profile': profile_name }, {
                'profile': profile_name }, {
                'profile-name': profile_name }, None)
    for row in rows:
        if not isinstance(row, dict):
            continue
        if not row.get('profile'):
            row.get('profile')
            if not row.get('profile-id'):
                row.get('profile-id')
        profile_ref = _as_str(row.get('profile-name'))
        if not row.get('limitation'):
            row.get('limitation')
            if not row.get('limitation-id'):
                row.get('limitation-id')
        limitation_ref = _as_str(row.get('limitation-name'))
        if not profile_ref or limitation_ref:
            continue
        if profile_ref.strip().lower() not in profile_targets:
            continue
        if limitation_ref.strip().lower() not in limitation_targets:
            continue
        _LOG.info('um_profile_settings: profile-limitation add reported error but row exists profile=%s limitation=%s err=%s', profile_name, limitation_name, exc)
        session.reconnect()
        rows
        return True
    continue
    return False
    except Exception:
        return True


def _ensure_usermanager_runtime_settings(session = None, *, um_base):
    if not _get_usermanager_settings_row(session, um_base = um_base):
        _get_usermanager_settings_row(session, um_base = um_base)
    settings_before = { }
    if not _supports_usermanager_runtime_settings(um_base = um_base, settings_row = settings_before):
        _LOG.info('um_profile_settings: runtime settings skipped base=%s reason=unsupported_root_settings', um_base)
        return None
    enabled_before = _as_str(settings_before.get('enabled'))
    if not settings_before.get('use-profiles'):
        settings_before.get('use-profiles')
    use_profiles_before = _as_str(settings_before.get('use_profiles'))
    needs_enabled = not _is_enabled_like(enabled_before)
    needs_use_profiles = not _is_enabled_like(use_profiles_before)
    if not needs_enabled and needs_use_profiles:
        return None
    
    try:
        resource = session.resource(str(um_base).strip().rstrip('/'))
        if needs_enabled:
            _try_usermanager_root_set(resource, key = 'enabled')
        if needs_use_profiles:
            _try_usermanager_root_set(resource, key = 'use-profiles')
        if not _get_usermanager_settings_row(session, um_base = um_base):
            _get_usermanager_settings_row(session, um_base = um_base)
        settings_after = settings_before
        if not settings_after.get('use-profiles'):
            settings_after.get('use-profiles')
        _LOG.info('um_profile_settings: runtime settings base=%s enabled_before=%s use_profiles_before=%s enabled_after=%s use_profiles_after=%s', um_base, enabled_before, use_profiles_before, _as_str(settings_after.get('enabled')), _as_str(settings_after.get('use_profiles')))
        return None
    except Exception:
        exc = None
        if _has_socket_error(exc):
            raise 
        _LOG.info('um_profile_settings: runtime settings resource skipped base=%s err=%s', um_base, exc)
        exc = None
        del exc
        return None
        exc = None
        del exc



def _try_usermanager_root_set(resource = None, *, key):
    attempts = [
        {
            key: 'yes' },
        {
            key: True },
        {
            key: 'true' }]
    last_exc = None
    socket_exc = None
# WARNING: Decompyle incomplete


def _get_usermanager_settings_row(session = None, *, um_base):
    (rows, ok) = _try_get_rows(session, str(um_base).strip().rstrip('/'), query = None)
    if not ok or rows:
        return None
    for row in rows:
        if not isinstance(row, dict):
            continue
        
        return rows, row


def _supports_usermanager_runtime_settings(*, um_base, settings_row):
    if is_root_usermanager_base(um_base):
        return True
# WARNING: Decompyle incomplete


def _is_enabled_like(value = None):
    if not value:
        value
    return str('').strip().lower() in frozenset({'1', 'on', 'yes', 'true'})


def _try_profile_set(resource = None, profile_id = None, profile_row = None, attempts = None, *, suppress_warning):
    if not attempts:
        return None
    last_exc = None
    socket_exc = None
# WARNING: Decompyle incomplete


def _try_profile_set_optional(resource = None, profile_id = None, profile_row = None, *, attempts, context):
    if not attempts:
        return None
    
    try:
        _try_profile_set(resource, profile_id, profile_row, attempts, suppress_warning = True)
        return None
    except Exception:
        exc = None
        if _has_socket_error(exc):
            raise 
        _LOG.info('um_profile_settings: optional profile set skipped (%s): %s', context, exc)
        exc = None
        del exc
        return None
        exc = None
        del exc



def _try_limitation_set(resource = None, limitation_id = None, limitation_row = None, attempts = ('limitation_id', 'str | None', 'limitation_row', 'dict[str, Any] | None', 'attempts', 'list[dict[str, Any]]', 'return', 'None')):
    if not attempts:
        return None
# WARNING: Decompyle incomplete


def _try_add_limitation(resource = None, payload = None):
    attempts = [
        dict(payload)]
# WARNING: Decompyle incomplete


def _ensure_profile_limitation_link(*, session, um_base, profile_id, profile_name, limitation_id, limitation_name):
    if not profile_id:
        profile_id
    profile_key = profile_name
    if not limitation_id:
        limitation_id
    limitation_key = limitation_name
    use_root_v7_mapping = bool(is_root_usermanager_base(um_base))
    root_v7_mapping_path = um_path(um_base, 'profile-limitation')
# WARNING: Decompyle incomplete


def _try_get_rows(session = None, path = None, query = None):
    '''Return (rows, ok). ok=False means the query itself failed (unsupported/connection/etc).'''
    pass
# WARNING: Decompyle incomplete


def _resource_available(session = None, path = None, *, probe):
    '''Best-effort check whether a RouterOS resource path is available.'''
    (_rows, ok) = _try_get_rows(session, path, query = probe)
    if ok:
        return True
# WARNING: Decompyle incomplete


def _unique_paths(*paths):
    ordered = []
    for raw in paths:
        if not raw:
            raw
        path = str('').strip()
        if not path:
            continue
        if not path not in ordered:
            continue
        ordered.append(path)
    return tuple(ordered)


def _profile_limitation_paths(um_base = None):
    return _unique_paths(um_path(um_base, 'profile-limitation'), um_path(um_base, 'profile/limitation'))


def _profile_limitation_mapping_paths(um_base = None):
    pass
# WARNING: Decompyle incomplete


def _resolve_profile_limitation_path(session = None, um_base = None):
    probe = {
        'name': '__mkcards_probe__' }
    candidates = _profile_limitation_paths(um_base)
    for path in candidates:
        (_rows, ok) = _try_get_rows(session, path, query = probe)
        if ok:
            
            return candidates, path
        (_rows, ok) = candidates(session, path, query = None)
        if not ok:
            continue
        
        return None, path
    return candidates[0]


def _get_rows(session = None, path = None, query = None):
    (rows, _ok) = _try_get_rows(session, path, query = query)
    return rows


def _find_profile_row_in(rows = None, profile_name = None):
    if not profile_name:
        profile_name
    target = str('').strip().lower()
    for row in rows:
        for key in ('name', 'profile', 'profile-name'):
            value = _as_str(row.get(key))
            if not value:
                continue
            if not value.strip().lower() == target:
                continue
            
            
            return rows, ('name', 'profile', 'profile-name'), row


def _profile_limitations_is_limits(rows = None):
    if not rows:
        return False
    sample_keys = set(rows[0].keys())
    return bool(sample_keys.intersection({
        'rate-limit',
        'upload-limit',
        'uptime',
        'download',
        'time-limit',
        'uptime-limit',
        'download-limit',
        'transfer-limit'}))


def _apply_profile_limitation_limits(*, session, um_base, rows, profile_id, profile_name, customer_name, time_seconds, download_limit, capability_profile):
    resource = session.resource(_resolve_profile_limitation_path(session, um_base))
    row = _find_profile_limitation_row(rows, profile_id, profile_name)
# WARNING: Decompyle incomplete


def _find_profile_limitation_row(rows = None, profile_id = None, profile_name = None):
    if not profile_name:
        profile_name
    targets = {
        str('').strip().lower()}
    if profile_id:
        targets.add(str(profile_id).strip().lower())
    for row in rows:
        if not row.get('profile'):
            row.get('profile')
            if not row.get('profile-id'):
                row.get('profile-id')
        profile_ref = _as_str(row.get('profile-name'))
        if profile_ref and profile_ref.strip().lower() in targets:
            
            return rows, row
        if not row.get('name'):
            row.get('name')
            if not row.get('limitation'):
                row.get('limitation')
        if not row_name:
            continue
        if not row_name.strip().lower() in targets:
            continue
        
        return rows(row.get('limitation-name')), row


def _ensure_profile_limitation_row(*, session, um_base, resource, profile_id, profile_name, customer_name):
    add_payloads = [
        {
            'name': profile_name }]
    if customer_name:
        add_payloads.extend([
            {
                'name': profile_name,
                'owner': customer_name },
            {
                'name': profile_name,
                'customer': customer_name }])
    if not profile_id:
        profile_id
    profile_key = profile_name
    add_payloads.extend([
        {
            'profile': profile_key },
        {
            'profile-name': profile_name },
        {
            'profile': profile_name },
        {
            'name': profile_name,
            'profile': profile_key }])
    seen = set()
# WARNING: Decompyle incomplete


def _try_profile_limitation_set(resource = None, row_id = None, row = None, attempts = ('row_id', 'str | None', 'row', 'dict[str, Any] | None', 'attempts', 'list[dict[str, Any]]', 'profile_id', 'str | None', 'profile_name', 'str', 'customer_name', 'str | None', 'return', 'None'), *, profile_id, profile_name, customer_name):
    if not attempts:
        return None
    last_exc = None
    timeout_exc = None
# WARNING: Decompyle incomplete


def _get_profile_limitation_rows(*, session, um_base, profile_id, profile_name, customer_name):
    paths = _profile_limitation_paths(um_base)
    if not profile_name:
        profile_name
    profile_targets = {
        str('').strip().lower()}
    if profile_id:
        profile_targets.add(str(profile_id).strip().lower())
    if not customer_name:
        customer_name
    customer_target = str('').strip().lower()
    if not profile_id:
        profile_id
    queries = [
        {
            'profile': profile_name },
        {
            'profile-name': profile_name },
        {
            'name': profile_name },
        None]
    preferred = []
    fallback = []
    seen_ids = set()
    seen_fallback_keys = set()
    for path in paths:
        for query in queries:
            (rows, ok) = _try_get_rows(session, path, query = query)
            if not ok:
                continue
            for row in rows:
                if not isinstance(row, dict):
                    continue
                if not row.get('profile'):
                    row.get('profile')
                    if not row.get('profile-id'):
                        row.get('profile-id')
                        if not row.get('profile-name'):
                            row.get('profile-name')
                            if not row.get('name'):
                                row.get('name')
                                if not row.get('limitation'):
                                    row.get('limitation')
                profile_ref = _as_str(row.get('limitation-name'))
                if profile_ref or profile_ref.strip().lower() not in profile_targets:
                    continue
                if not row.get('.id'):
                    row.get('.id')
                rid = _as_str(row.get('id'))
                if rid and rid in seen_ids:
                    continue
                if not row.get('owner'):
                    row.get('owner')
                    if not row.get('customer'):
                        row.get('customer')
                row_owner = _as_str(row.get('customer-name'))
                if customer_target and row_owner and row_owner.strip().lower() != customer_target:
                    if not rid:
                        rid
                    key = f'''{profile_ref.strip().lower()}::{row_owner.strip().lower()}'''
                    if key in seen_fallback_keys:
                        continue
                    seen_fallback_keys.add(key)
                    fallback.append(row)
                    continue
                if rid:
                    seen_ids.add(rid)
                preferred.append(row)
    if preferred:
        return preferred
    if None:
        _LOG.info('um_profile_settings: profile/limitation customer fallback profile=%s customer=%s rows=%s', profile_name, customer_name, len(fallback))
        return fallback


def _get_limitation_rows(*, session, um_base, limitation_id, limitation_name, customer_name):
    pass
# WARNING: Decompyle incomplete


def _limit_row_sample(row = None):
    if not isinstance(row, dict):
        return { }
    if not row.get('.id'):
        row.get('.id')
    if not row.get('name'):
        row.get('name')
        if not row.get('limitation'):
            row.get('limitation')
    if not row.get('profile'):
        row.get('profile')
    if not row.get('owner'):
        row.get('owner')
        if not row.get('customer'):
            row.get('customer')
    if not row.get('uptime-limit'):
        row.get('uptime-limit')
        if not row.get('uptime'):
            row.get('uptime')
    if not row.get('transfer-limit'):
        row.get('transfer-limit')
    if not row.get('download-limit'):
        row.get('download-limit')
        if not row.get('download_limit'):
            row.get('download_limit')
            if not row.get('download'):
                row.get('download')
    return {
        'id': None(row.get('id')),
        'name': _as_str(row.get('limitation-name')),
        'profile': _as_str(row.get('profile-name')),
        'owner': _as_str(row.get('customer-name')),
        'uptime-limit': _as_str(row.get('time-limit')),
        'transfer-limit': _as_str(row.get('transfer_limit')),
        'download-limit': _as_str(row.get('download-bytes')) }


def _observed_download_limit_field(*, rows, expected_download_bytes):
    transfer_match = False
    download_match = False
# WARNING: Decompyle incomplete


def _accepted_download_field_matches_attempt(accepted_field = None, attempted_field = None):
    if not accepted_field:
        return False
    if accepted_field == 'both':
        return attempted_field in frozenset({'download-limit', 'transfer-limit'})
    return None == attempted_field


def _observed_time_limit_field(*, rows, expected_time_seconds):
    uptime_limit_match = False
    uptime_match = False
    time_limit_match = False
    for row in rows:
        if not isinstance(row, dict):
            continue
        if _parse_um_interval(row.get('uptime-limit')) == expected_time_seconds:
            uptime_limit_match = True
        if _parse_um_interval(row.get('uptime')) == expected_time_seconds:
            uptime_match = True
        if not _parse_um_interval(row.get('time-limit')) == expected_time_seconds:
            continue
        time_limit_match = True
# WARNING: Decompyle incomplete


def _accepted_time_field_matches_attempt(accepted_field = None, attempted_field = None):
    if not accepted_field:
        return False
    if accepted_field == 'multiple':
        return attempted_field in frozenset({'uptime', 'time-limit', 'uptime-limit'})
    return None == attempted_field


def _profile_limitation_values_match(*, rows, expected_time_seconds, expected_download_bytes):
    pass
# WARNING: Decompyle incomplete


def _apply_verified_limitation_time_limit(*, session, resource, um_base, limitation_id, limitation_row, limitation_name, customer_name, profile_name, time_seconds, capability_profile):
    time_fields = prefer_observed_field(session, scope = 'limitation_time', fields = capability_profile.limitation_time_fields)
# WARNING: Decompyle incomplete


def _apply_verified_profile_limitation_time_limit(*, session, resource, um_base, row_id, row, profile_id, profile_name, customer_name, time_seconds, capability_profile):
    time_fields = prefer_observed_field(session, scope = 'profile_limitation_time', fields = capability_profile.profile_limitation_time_fields)
# WARNING: Decompyle incomplete


def _apply_verified_limitation_download_limit(*, session, resource, um_base, limitation_id, limitation_row, limitation_name, customer_name, profile_name, download_limit, capability_profile):
    pass
# WARNING: Decompyle incomplete


def _apply_verified_profile_limitation_download_limit(*, session, resource, um_base, row_id, row, profile_id, profile_name, customer_name, download_limit, capability_profile):
    pass
# WARNING: Decompyle incomplete


def _download_limit_expected_bytes(download_limit = None):
    text = _as_str(download_limit)
    if not text:
        return set()
    candidates = None()
    parsed = _parse_um_bytes(text)
# WARNING: Decompyle incomplete


def _download_limit_write_values(download_limit = None):
    pass
# WARNING: Decompyle incomplete


def _profile_display_price_attempts(plan = None, *, profile_name):
    attempts = []
    display_name = _as_str(getattr(plan, 'name', None))
    profile_ref = _as_str(profile_name)
    if display_name:
        if profile_ref or display_name.strip().lower() != profile_ref.strip().lower():
            attempts.extend([
                {
                    'name-for-users': display_name },
                {
                    'comment': display_name }])
    sale_raw = getattr(plan, 'sale_price', None)
    template_raw = getattr(plan, 'template_price', None)
# WARNING: Decompyle incomplete


def _profile_validity_attempts(validity_seconds = None, *, prefer_numeric):
    values = _validity_write_values(validity_seconds, prefer_numeric = prefer_numeric)
    attempts = []
    for value in values:
        attempts.extend([
            {
                'validity': value },
            {
                'validity-time': value },
            {
                'validity-period': value }])
    return _dedupe_payloads(attempts)


def _validity_write_values(seconds = None, *, prefer_numeric):
    if seconds <= 0:
        return []
    text_values = None(seconds)
    numeric_values = [
        seconds]
    ordered = []
    if prefer_numeric:
        ordered.extend(numeric_values)
        ordered.extend(text_values)
    else:
        ordered.extend(text_values)
        ordered.extend(numeric_values)
    values = []
    seen = set()
    for raw in ordered:
        key = str(raw).strip()
        if key or key in seen:
            continue
        seen.add(key)
        values.append(raw)
    return values


def _profile_validity_raw_value(row = None):
    if not isinstance(row, dict):
        return None
    if not row.get('validity'):
        row.get('validity')
        if not row.get('validity-time'):
            row.get('validity-time')
    return _as_str(row.get('validity-period'))


def _profile_validity_matches(row = None, expected_seconds = None):
    if not expected_seconds <= 0 or isinstance(row, dict):
        return False
    if not row.get('validity'):
        row.get('validity')
        if not row.get('validity-time'):
            row.get('validity-time')
    return _parse_um_interval(row.get('validity-period')) == expected_seconds


def _log_observed_profile_settings(*, session, um_base, profile_name):
    profile_row = _find_profile_row(session, profile_name, um_base = um_base)
    if not _get_usermanager_settings_row(session, um_base = um_base):
        _get_usermanager_settings_row(session, um_base = um_base)
    settings_row = { }
# WARNING: Decompyle incomplete


def _profile_starts_attempts():
    return _dedupe_payloads([
        {
            'starts-at': 'first-login' },
        {
            'starts-at': 'first-auth' },
        {
            'starts-at': 'first-logon' },
        {
            'starts-at': 'logon' },
        {
            'starts': 'first-login' },
        {
            'starts': 'first-auth' },
        {
            'starts': 'first-logon' },
        {
            'starts': 'logon' },
        {
            'starts-when': 'first-login' },
        {
            'starts-when': 'first-auth' }])


def _profile_shared_users_attempts(shared_users_raw = None):
    pass
# WARNING: Decompyle incomplete


def _dedupe_payloads(payloads = None):
    out = []
    seen = set()
    for payload in payloads:
        norm = sorted((lambda .0: pass# WARNING: Decompyle incomplete
)(payload.items()()))
        if norm in seen:
            continue
        seen.add(norm)
        out.append(payload)
    return out


def _plan_validity_seconds(plan = None):
    pass
# WARNING: Decompyle incomplete


def _plan_time_seconds(plan = None):
    pass
# WARNING: Decompyle incomplete


def _plan_download_limit(plan = None):
    pass
# WARNING: Decompyle incomplete


def _format_interval_seconds(seconds = None):
    if seconds <= 0:
        return '0'
    days = seconds // 86400
    rem = seconds % 86400
    hours = rem // 3600
    rem %= 3600
    minutes = rem // 60
    secs = rem % 60
    if days > 0:
        return f'''{days}d {hours:02d}:{minutes:02d}:{secs:02d}'''
    return f'''{None:02d}:{minutes:02d}:{secs:02d}'''


def _time_limit_values(seconds = None):
    if seconds <= 0:
        return []
    values = None
    if seconds % 3600 == 0:
        hours = seconds // 3600
        if hours > 0:
            values.append(f'''{hours}h''')
    if seconds % 86400 == 0:
        days = seconds // 86400
        if days > 0:
            values.append(f'''{days}d''')
    formatted = _format_interval_seconds(seconds)
    if formatted not in values:
        values.append(formatted)
    return values


def _fmt_number(value = None):
    if abs(value - round(value)) < 1e-06:
        return str(int(round(value)))
    return f'''{None:.2f}'''.rstrip('0').rstrip('.')


def _safe_name(text = None):
    cleaned = []
    if not text:
        text
    for ch in str('').strip():
        if ch.isalnum() or ch in ('-', '_'):
            cleaned.append(ch)
            continue
        cleaned.append('_')
    name = ''.join(cleaned)
    if '__' in name:
        name = name.replace('__', '_')
        if '__' in name:
            continue
    if not name.strip('_'):
        name.strip('_')
    return 'mkcards_limit'


def _as_str(value = None):
    pass
# WARNING: Decompyle incomplete

