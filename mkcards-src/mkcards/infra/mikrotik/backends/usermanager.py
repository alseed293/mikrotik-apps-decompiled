# Source Generated with Decompyle++
# File: usermanager.pyc (Python 3.12)

'''
Backend: تفعيل vouchers عبر User Manager (RADIUS).

الخطوات:
- التأكد من إعداد RADIUS للهوتسبوت على الراوتر.
- إضافة المستخدم إلى User Manager عبر المسار المناسب حسب الإصدار.
- تفعيل profile للمستخدم عبر الأمر/المسار المناسب حسب الإصدار.
'''
from __future__ import annotations
from contextlib import suppress
from dataclasses import dataclass
from datetime import datetime, timezone
import importlib.util as importlib
import inspect
import logging
import math
import os
from pathlib import Path
import re
import sys
import threading
import time
from typing import Callable
from routeros_api import exceptions as ros_exceptions
from mkcards.domain.entities import Plan, Router, Voucher
from mkcards.infra.mikrotik.routeros_api import RouterOsApiSession, RouterOsOptions, extract_routeros_add_result_id, is_routeros_connection_error
from mkcards.infra.mikrotik.radius_config import ensure_hotspot_radius
from mkcards.infra.mikrotik.user_manger_v7 import build_activate_profiles_script as build_v7_activate_profiles_script, build_add_users_script as build_v7_add_users_script, build_delete_users_script as build_v7_delete_users_script
from mkcards.infra.mikrotik.user_manager_v6 import build_activate_profiles_script as build_v6_activate_profiles_script, build_add_users_script as build_v6_add_users_script
from mkcards.infra.mikrotik.usermanager_strategies import ROUTEROS_6_48_STRATEGY, ROUTEROS_7_20_7_STRATEGY, UserManagerVersionStrategy, detect_usermanager_strategy, get_usermanager_strategy, run_backend_delete_route, run_backend_provision_route
from mkcards.infra.mikrotik.usermanager_profiles import _parse_bytes
from mkcards.infra.mikrotik.usermanager_profile_config import ensure_usermanager_profile_settings
from mkcards.infra.mikrotik.usermanager_compat import is_root_usermanager_base, preferred_um_base_candidates, resolve_usermanager_base, try_get_rows as _try_get_rows, um_path
from mkcards.ports.voucher_backend import DeletionError, DeletionReport, ProvisioningError, ProvisioningReport, VoucherBackend
_LOG = logging.getLogger('mkcards')
if not ROUTEROS_6_48_STRATEGY.provision_snapshot:
    ROUTEROS_6_48_STRATEGY.provision_snapshot
_LEGACY_V6_SPEED_STAGE_SNAPSHOT = str('')
if not ROUTEROS_6_48_STRATEGY.delete_snapshot:
    ROUTEROS_6_48_STRATEGY.delete_snapshot
_LEGACY_V6_DELETE_SPEED_STAGE_SNAPSHOT = str('')
_LEGACY_V6_SNAPSHOT_BACKEND_UNSET = object()
_LEGACY_V6_SNAPSHOT_BACKENDS: 'dict[str, object]' = { }
_LEGACY_V6_SNAPSHOT_BACKEND_STAMPS: 'dict[str, object]' = { }
_ALREADY_EXISTS_ERROR_TOKENS = ('already exists', 'already exist', 'already have', 'already in use', 'name exists', 'user exists', 'username exists', 'duplicate', 'has such user', 'already active')
_MISSING_ADD_RECEIPT_ERROR = 'add_script: missing_remote_id'

def _is_already_exists(exc_or_msg = None):
    pass
# WARNING: Decompyle incomplete


def _env_flag(name = None, default = None):
    raw = os.environ.get(name)
# WARNING: Decompyle incomplete


def _legacy_v6_snapshot_backend_stamp(snapshot_path = None):
    
    try:
        stat_result = snapshot_path.stat()
        return (int(getattr(stat_result, 'st_mtime_ns', int(stat_result.st_mtime * 1000000000))), int(stat_result.st_size))
    except Exception:
        return None



def _load_legacy_v6_snapshot_backend(snapshot_name = None):
    snapshot_path = Path(__file__).resolve().parents[5] / 'snapshots' / str(snapshot_name) / 'usermanager.py'
    current_stamp = _legacy_v6_snapshot_backend_stamp(snapshot_path) if snapshot_path.is_file() else None
    cached = _LEGACY_V6_SNAPSHOT_BACKENDS.get(snapshot_name, _LEGACY_V6_SNAPSHOT_BACKEND_UNSET)
    cached_stamp = _LEGACY_V6_SNAPSHOT_BACKEND_STAMPS.get(snapshot_name, _LEGACY_V6_SNAPSHOT_BACKEND_UNSET)
    if cached is not _LEGACY_V6_SNAPSHOT_BACKEND_UNSET and cached_stamp is not _LEGACY_V6_SNAPSHOT_BACKEND_UNSET and cached_stamp == current_stamp:
        if isinstance(cached, type):
            return cached
        return None
# WARNING: Decompyle incomplete


def _load_legacy_v6_speed_stage_backend():
    return _load_legacy_v6_snapshot_backend(_LEGACY_V6_SPEED_STAGE_SNAPSHOT)


def _load_legacy_v6_delete_speed_stage_backend():
    return _load_legacy_v6_snapshot_backend(_LEGACY_V6_DELETE_SPEED_STAGE_SNAPSHOT)

_ScriptActivationResult = <NODE:12>()
_ScriptAddResult = <NODE:12>()
_ScriptPacing = <NODE:12>()
_UserManagerStorageStatus = <NODE:12>()

class UserManagerStorageLowError(ValueError):
    pass
# WARNING: Decompyle incomplete


class UserManagerBackend(VoucherBackend):
    '''تنفيذ تفعيل مستخدمين عبر User Manager في MikroTik.'''
    _call_activation_command = (lambda call = None, params = None: command = 'create-and-activate-profile'# WARNING: Decompyle incomplete
)()
    _SCRIPT_RUNTIME_NAMESPACE = 'mkcards_'
    _SCRIPT_SUPPORT_CACHE_LOCK = threading.Lock()
    _SCRIPT_SUPPORT_CACHE: 'dict[tuple[str, int, str, str, str], tuple[float, bool]]' = { }
    _PROFILE_ASSIGNMENT_BATCH_CACHE_LOCK = threading.Lock()
    _PROFILE_ASSIGNMENT_BATCH_CACHE: 'dict[tuple[str, int, str, str, str], tuple[float, bool]]' = { }
    _LEGACY_V6_ROUTE_CACHE_LOCK = threading.Lock()
    _LEGACY_V6_ROUTE_CACHE: 'dict[tuple[str, int, str, str], tuple[float, str]]' = { }
    _LEGACY_V6_BASE_CACHE: 'dict[tuple[str, int, str, str], str]' = { }
    _script_support_cache_ttl_sec = (lambda : raw = str(os.environ.get('MKCARDS_UM_SCRIPT_SUPPORT_CACHE_TTL_SEC', '1800')).strip()try:
ttl = float(raw)max(30, ttl)except Exception:
ttl = 1800continue)()
    _legacy_v6_route_cache_ttl_sec = (lambda : raw = str(os.environ.get('MKCARDS_UM_V6_PROVISION_ROUTE_CACHE_TTL_SEC', '300')).strip()try:
ttl = float(raw)max(30, ttl)except Exception:
ttl = 1800continue)()
    _script_support_cache_key = (lambda session = None, *, feature: router = getattr(session, '_router', None)if not getattr(router, 'host', ''):
getattr(router, 'host', '')host = str('')if not getattr(router, 'username', ''):
getattr(router, 'username', '')username = str('')if not getattr(router, 'router_uid', ''):
getattr(router, 'router_uid', '')router_uid = str('')try:
if not getattr(router, 'port', 0):
getattr(router, 'port', 0)port = int(0)if not feature:
featureif not str('').strip().lower():
str('').strip().lower()feature_s = 'unknown'if feature_s == 'add':
feature_s = 'add_v2'(host, port, username, router_uid, feature_s)except Exception:
port = 0continue)()
    _legacy_v6_route_cache_key = (lambda router = None: if not getattr(router, 'host', ''):
getattr(router, 'host', '')host = str('')if not getattr(router, 'username', ''):
getattr(router, 'username', '')username = str('')if not getattr(router, 'router_uid', ''):
getattr(router, 'router_uid', '')router_uid = str('')try:
if not getattr(router, 'port', 0):
getattr(router, 'port', 0)port = int(0)(host, port, username, router_uid)except Exception:
port = 0continue)()
    _storage_guard_enabled = (lambda : raw = str(os.environ.get('MKCARDS_UM_STORAGE_GUARD_ENABLED', '1')).strip().lower()raw in frozenset({'1', 'on', 'yes', 'true'}))()
    _storage_guard_min_free_bytes = (lambda : raw = str(os.environ.get('MKCARDS_UM_STORAGE_GUARD_MIN_FREE_BYTES', str(8388608))).strip()try:
value = int(raw)max(0, value)except Exception:
value = 8388608continue)()
    _storage_guard_bytes_per_user = (lambda : raw = str(os.environ.get('MKCARDS_UM_STORAGE_GUARD_BYTES_PER_USER', '4096')).strip()try:
value = int(raw)max(0, value)except Exception:
value = 4096continue)()
    _read_database_file_size = (lambda session = None, *, um_base: if is_root_usermanager_base(um_base):
target_names = ('user-manager5/um5.sqlite', 'user-manager5/um5.sqlite-wal', 'user-manager5/um5.sqlite-shm')else:
target_names = ('user-manager/sqldb',)total_bytes = 0found = False# WARNING: Decompyle incomplete
)()
    _read_storage_status = (lambda session = None, *, um_base: if not um_base:
um_baseresolved_um_base = str('').strip()# WARNING: Decompyle incomplete
)()
    _ensure_storage_headroom = (lambda session = None, *, requested_count: if not requested_count <= 0 or UserManagerBackend._storage_guard_enabled():
Nonestatus = UserManagerBackend._read_storage_status(session, um_base = um_base)# WARNING: Decompyle incomplete
)()
    _get_script_support_cache = (lambda cls = None, key = None: cls._SCRIPT_SUPPORT_CACHE_LOCKentry = cls._SCRIPT_SUPPORT_CACHE.get(key)# WARNING: Decompyle incomplete
)()
    _set_script_support_cache = (lambda cls = None, key = None, *, supported, 