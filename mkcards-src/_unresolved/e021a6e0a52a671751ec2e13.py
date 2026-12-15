# Source Generated with Decompyle++
# File: e021a6e0a52a671751ec2e13.pyc (Python 3.12)

from __future__ import annotations
import math
from typing import TYPE_CHECKING, Any, Callable
from base import UserManagerVersionStrategy
if TYPE_CHECKING:
    from mkcards.domain.entities import Plan, Router, Voucher
    from mkcards.ports.voucher_backend import DeletionReport, ProvisioningReport
ROUTEROS_7_STRATEGY = UserManagerVersionStrategy(key = 'ros7', label = 'RouterOS 7.x', major = 7, minor_floor = 0, minor_ceiling = None, use_root_um = True)

def route_backend_provision(*, strategy, backend, router, plan, vouchers, progress, um_base, load_snapshot_backend, load_default_snapshot_backend):
    del strategy
    del backend
    del router
    del plan
    del vouchers
    del progress
    del um_base
    del load_snapshot_backend
    del load_default_snapshot_backend


def route_backend_delete(*, strategy, backend, router, plan, vouchers, progress, um_base, load_snapshot_backend, load_default_snapshot_backend):
    del strategy
    del backend
    del router
    del plan
    del vouchers
    del progress
    del um_base
    del load_snapshot_backend
    del load_default_snapshot_backend


def route_change_plan(*, strategy, controller, router, router_id, plan_id, batch_id, progress, um_base, load_snapshot_controller, load_default_snapshot_controller):
    del strategy
    del controller
    del router
    del router_id
    del plan_id
    del batch_id
    del progress
    del um_base
    del load_snapshot_controller
    del load_default_snapshot_controller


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
    del requested_count
    del batch_delete
    tuned = dict(overrides)
    _cap_current(tuned, 'MKCARDS_UM_V7_DELETE_DIRECT_BATCH_THRESHOLD', 12, floor = 4)
    _cap_current(tuned, 'MKCARDS_UM_V7_DELETE_DIRECT_BATCH_SIZE', 8, floor = 4)
    tuned.update({
        'MKCARDS_UM_DELETE_MAX_RPS': '6',
        'MKCARDS_UM_SCRIPT_HARDEN_SOURCE': '1',
        'MKCARDS_UM_DELETE_BURST_EVERY': '8',
        'MKCARDS_UM_DELETE_BURST_PAUSE_S': '0.35',
        'MKCARDS_UM_DELETE_USE_ROUTER_IDMAP': '0',
        'MKCARDS_UM_V7_DELETE_PROBE_BEFORE_REMOVE': '0',
        'MKCARDS_UM_DELETE_PRECLOSE_RESOURCES': '0',
        'MKCARDS_UM_DELETE_VERIFY_AFTER_REMOVE': '0',
        'MKCARDS_UM_DELETE_BATCH_VERIFY': '0' })
    return tuned


def tune_safe_activation_env_overrides(overrides = None, *, profile_change):
    tuned = dict(overrides)
# WARNING: Decompyle incomplete

__all__ = [
    'ROUTEROS_7_STRATEGY',
    'route_backend_delete',
    'route_backend_provision',
    'route_change_plan',
    'tune_cycle_env_overrides',
    'tune_delete_env_overrides',
    'tune_safe_activation_env_overrides']
