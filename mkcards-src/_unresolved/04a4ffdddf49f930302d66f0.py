# Source Generated with Decompyle++
# File: 04a4ffdddf49f930302d66f0.pyc (Python 3.12)

from __future__ import annotations
import logging
import math
import os
from typing import TYPE_CHECKING, Any, Callable
from base import UserManagerVersionStrategy
if TYPE_CHECKING:
    from mkcards.domain.entities import Plan, Router, Voucher
    from mkcards.ports.voucher_backend import DeletionReport, ProvisioningReport
ROUTEROS_6_48_STRATEGY = UserManagerVersionStrategy(key = 'ros6_48', label = 'RouterOS 6.48', major = 6, minor_floor = 0, minor_ceiling = 48, use_root_um = False, provision_snapshot = 'um_speed_stage_20260327_0658', delete_snapshot = 'um_delete_speed_stage_20260327_073407', change_plan_snapshot = 'um_change_plan_speed_stage_20260327_081433')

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
    tuned = dict(overrides)
    cycle_size = max(1, int(cards_per_cycle))
    strategy_chunk = _provision_strategy_chunk(cycle_size)
    add_threshold = 0 if cycle_size <= 49 else 32
    activate_threshold = 0 if cycle_size <= 49 else 1
# WARNING: Decompyle incomplete


def tune_delete_env_overrides(overrides = None, *, requested_count, batch_delete):
    tuned = dict(overrides)
    requested = max(0, _as_int(requested_count, 0))
    if batch_delete and requested >= 200:
        threshold_cap = 6
        batch_size_cap = 8
        max_rps = '4'
        burst_every = '6'
        burst_pause = '0.45'
        cpu_target = '42'
        cpu_wait = '3.0'
        cpu_poll = '0.40'
        high_cpu_pause = '0.60'
    elif requested >= 80:
        threshold_cap = 8
        batch_size_cap = 12
        max_rps = '5'
        burst_every = '8'
        burst_pause = '0.40'
        cpu_target = '45'
        cpu_wait = '2.8'
        cpu_poll = '0.35'
        high_cpu_pause = '0.50'
    else:
        threshold_cap = 12
        batch_size_cap = 16
        max_rps = '6'
        burst_every = '8'
        burst_pause = '0.35'
        cpu_target = '48'
        cpu_wait = '2.5'
        cpu_poll = '0.35'
        high_cpu_pause = '0.45'
    _cap_current(tuned, 'MKCARDS_UM_DELETE_DIRECT_BATCH_THRESHOLD', threshold_cap, floor = 4)
    _cap_current(tuned, 'MKCARDS_UM_DELETE_DIRECT_BATCH_SIZE', batch_size_cap, floor = 4)
    tuned.update({
        'MKCARDS_UM_DELETE_MAX_RPS': max_rps,
        'MKCARDS_UM_SCRIPT_HARDEN_SOURCE': '1',
        'MKCARDS_UM_DELETE_BURST_EVERY': burst_every,
        'MKCARDS_UM_DELETE_BURST_PAUSE_S': burst_pause,
        'MKCARDS_UM_DELETE_USE_ROUTER_IDMAP': '0',
        'MKCARDS_UM_DELETE_CPU_TARGET_PERCENT': cpu_target,
        'MKCARDS_UM_DELETE_CPU_WAIT_SEC': cpu_wait,
        'MKCARDS_UM_DELETE_CPU_POLL_SEC': cpu_poll,
        'MKCARDS_UM_DELETE_HIGH_CPU_PAUSE_S': high_cpu_pause })
    return tuned


def tune_safe_activation_env_overrides(overrides = None, *, profile_change):
    tuned = dict(overrides)
# WARNING: Decompyle incomplete

__all__ = [
    'ROUTEROS_6_48_STRATEGY',
    'route_backend_delete',
    'route_backend_provision',
    'route_change_plan',
    'tune_cycle_env_overrides',
    'tune_delete_env_overrides',
    'tune_safe_activation_env_overrides']
