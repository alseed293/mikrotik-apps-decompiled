# Source Generated with Decompyle++
# File: dce9d5e6280720c8ae59e46a.pyc (Python 3.12)

from __future__ import annotations
import logging
import math
import os
from typing import TYPE_CHECKING, Any, Callable
from base import UserManagerVersionStrategy
from ros6_48 import ROUTEROS_6_48_STRATEGY
if TYPE_CHECKING:
    from mkcards.domain.entities import Plan, Router, Voucher
    from mkcards.ports.voucher_backend import DeletionReport, ProvisioningReport
ROUTEROS_6_49_STRATEGY = UserManagerVersionStrategy(key = 'ros6_49', label = 'RouterOS 6.49+', major = 6, minor_floor = 49, minor_ceiling = None, use_root_um = False, provision_snapshot = 'um_speed_stage_20260327_0658', delete_snapshot = 'um_delete_speed_stage_20260327_073407', change_plan_snapshot = 'um_change_plan_speed_stage_20260327_081433')

def _is_trusted_delete_remote_id(value = None):
    if not value:
        value
    remote_id = str('').strip()
    if not remote_id:
        return False
    return remote_id.startswith('*')


def route_backend_provision(*, strategy, backend, router, plan, vouchers, progress, um_base, load_snapshot_backend, load_default_snapshot_backend):
    enabled = str(os.environ.get('MKCARDS_UM_V6_PROVISION_USE_ARCHIVE', '0')).strip().lower()
    if enabled not in frozenset({'1', 'on', 'yes', 'true'}):
        return None
    if not strategy.provision_snapshot:
        strategy.provision_snapshot
    snapshot_name = str('').strip()
    if not snapshot_name:
        return None
    if not ROUTEROS_6_48_STRATEGY.provision_snapshot:
        ROUTEROS_6_48_STRATEGY.provision_snapshot
    if snapshot_name == str(''):
        legacy_backend_cls = load_default_snapshot_backend()
    else:
        legacy_backend_cls = load_snapshot_backend(snapshot_name)
# WARNING: Decompyle incomplete


def route_backend_delete(*, strategy, backend, router, plan, vouchers, progress, um_base, load_snapshot_backend, load_default_snapshot_backend):
    enabled = str(os.environ.get('MKCARDS_UM_V6_DELETE_USE_ARCHIVE', '1')).strip().lower()
    if enabled not in frozenset({'1', 'on', 'yes', 'true'}):
        return None
    total = len(vouchers)
    resolved_remote_ids = (lambda .0: pass# WARNING: Decompyle incomplete
)(vouchers())
    trusted_remote_ids = (lambda .0: pass# WARNING: Decompyle incomplete
)(vouchers())
    if total > 0 and resolved_remote_ids < total:
        if not strategy.key:
            strategy.key
        logging.getLogger('mkcards').info('usermanager: %s delete snapshot bypassed remote_ids=%s/%s; using current backend', str('legacy_v6'), resolved_remote_ids, total)
        return None
    if total > 0 and trusted_remote_ids < total:
        if not strategy.key:
            strategy.key
        logging.getLogger('mkcards').info('usermanager: %s delete snapshot bypassed trusted_remote_ids=%s/%s um_base=%s; using current backend', str('legacy_v6'), trusted_remote_ids, total, um_base)
        return None
    if not strategy.delete_snapshot:
        strategy.delete_snapshot
    snapshot_name = str('').strip()
    if not snapshot_name:
        return None
    if not ROUTEROS_6_48_STRATEGY.delete_snapshot:
        ROUTEROS_6_48_STRATEGY.delete_snapshot
# WARNING: Decompyle incomplete


def route_change_plan(*, strategy, controller, router, router_id, plan_id, batch_id, progress, um_base, load_snapshot_controller, load_default_snapshot_controller):
    enabled = str(os.environ.get('MKCARDS_UM_V6_CHANGE_PROFILE_USE_ARCHIVE', '1')).strip().lower()
    if enabled not in frozenset({'1', 'on', 'yes', 'true'}):
        return None
    if not strategy.change_plan_snapshot:
        strategy.change_plan_snapshot
    snapshot_name = str('').strip()
    if not snapshot_name:
        return None
    if not ROUTEROS_6_48_STRATEGY.change_plan_snapshot:
        ROUTEROS_6_48_STRATEGY.change_plan_snapshot
    if snapshot_name == str(''):
        legacy_controller_cls = load_default_snapshot_controller()
    else:
        legacy_controller_cls = load_snapshot_controller(snapshot_name)
# WARNING: Decompyle incomplete


def _as_int(value = None, default = None):
    
    try:
        return int(str(value).strip())
    except Exception:
        return 



def _env_flag(name = None, default = None):
    raw = str(os.environ.get(name, '1' if default else '0')).strip().lower()
    return raw in frozenset({'1', 'on', 'yes', 'true'})


def _cap_current(overrides = None, key = None, cap = None, *, floor):
    current = _as_int(overrides.get(key), cap)
    overrides[key] = str(max(floor, min(current, cap)))


def _provision_strategy_chunk(total = None):
    count = max(1, int(total))
    if count <= 49:
        return count
    if None <= 400:
        return 32
    return min(max(100, int(math.ceil(count / 4))), 200)


def tune_cycle_env_overrides(overrides = None, *, cards_per_cycle, profile_change):
    pass
# WARNING: Decompyle incomplete


def tune_delete_env_overrides(overrides = None, *, requested_count, batch_delete):
    del batch_delete
    total = max(0, _as_int(requested_count, 0))
    small_direct_max = max(1, _as_int(os.environ.get('MKCARDS_UM_V6_DELETE_SMALL_DIRECT_MAX'), 49))
    large_script_chunk = max(5, _as_int(os.environ.get('MKCARDS_UM_V6_DELETE_LARGE_SCRIPT_CHUNK_SIZE'), 64))
    tuned = dict(overrides)
    if total <= 0:
        return tuned
    if  < None, total or None, total <= small_direct_max:
        pass
    
    tuned.update({
        'MKCARDS_UM_V6_DELETE_USE_ARCHIVE': '0',
        'MKCARDS_UM_SCRIPT_HARDEN_SOURCE': '1',
        'MKCARDS_UM_V6_DELETE_SMALL_DIRECT_MAX': str(small_direct_max),
        'MKCARDS_UM_DELETE_USE_SCRIPT': '0',
        'MKCARDS_UM_DELETE_DIRECT_BATCH': '1',
        'MKCARDS_UM_DELETE_DIRECT_BATCH_THRESHOLD': '2',
        'MKCARDS_UM_DELETE_DIRECT_BATCH_SIZE': str(max(1, total)),
        'MKCARDS_UM_DELETE_USE_ROUTER_IDMAP': '0',
        'MKCARDS_UM_DELETE_VERIFY_AFTER_REMOVE': '0',
        'MKCARDS_UM_DELETE_BATCH_VERIFY': '0' })
    return tuned
    tuned.update({
        'MKCARDS_UM_V6_DELETE_USE_ARCHIVE': '0',
        'MKCARDS_UM_V6_DELETE_SMALL_DIRECT_MAX': str(small_direct_max),
        'MKCARDS_UM_V6_DELETE_LARGE_SCRIPT_CHUNK_SIZE': str(large_script_chunk),
        'MKCARDS_UM_DELETE_USE_SCRIPT': '1',
        'MKCARDS_UM_DELETE_DIRECT_BATCH': '0',
        'MKCARDS_UM_DELETE_SCRIPT_THRESHOLD': '1',
        'MKCARDS_UM_DELETE_SCRIPT_CHUNK_SIZE': str(large_script_chunk),
        'MKCARDS_UM_DELETE_SCRIPT_IDS_ONLY': '1',
        'MKCARDS_UM_DELETE_SCRIPT_ASSUME_EXISTS': '1',
        'MKCARDS_UM_DELETE_SCRIPT_VERIFY': '0',
        'MKCARDS_UM_DELETE_CPU_TARGET_PERCENT': '68',
        'MKCARDS_UM_DELETE_USE_ROUTER_IDMAP': '0',
        'MKCARDS_UM_DELETE_VERIFY_AFTER_REMOVE': '0',
        'MKCARDS_UM_DELETE_BATCH_VERIFY': '0',
        'MKCARDS_UM_SCRIPT_HARDEN_SOURCE': '1' })
    return tuned


def tune_safe_activation_env_overrides(overrides = None, *, profile_change):
    tuned = dict(overrides)
# WARNING: Decompyle incomplete

__all__ = [
    'ROUTEROS_6_49_STRATEGY',
    'route_backend_delete',
    'route_backend_provision',
    'route_change_plan',
    'tune_cycle_env_overrides',
    'tune_delete_env_overrides',
    'tune_safe_activation_env_overrides']
