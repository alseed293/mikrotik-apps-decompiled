# Source Generated with Decompyle++
# File: 3a7b439dda8bf43c8997161d.pyc (Python 3.12)

from __future__ import annotations
import math
from typing import TYPE_CHECKING, Any, Callable
from base import UserManagerVersionStrategy
from ros7 import route_backend_delete as route_backend_delete_7, route_backend_provision as route_backend_provision_7, route_change_plan as route_change_plan_7, tune_cycle_env_overrides as tune_cycle_env_overrides_7, tune_delete_env_overrides as tune_delete_env_overrides_7, tune_safe_activation_env_overrides as tune_safe_activation_env_overrides_7
if TYPE_CHECKING:
    from mkcards.domain.entities import Plan, Router, Voucher
    from mkcards.ports.voucher_backend import DeletionReport, ProvisioningReport
ROUTEROS_7_20_7_STRATEGY = UserManagerVersionStrategy(key = 'ros7_20_7', label = 'RouterOS 7.20.7', major = 7, minor_floor = 20, minor_ceiling = 20, use_root_um = True, plan_capability_key = 'ros7.20.7-root', confirmed_operations = ('cards_add', 'cards_activate', 'plans_add', 'plans_update'))

def route_backend_provision(*, strategy, backend, router, plan, vouchers, progress, um_base, load_snapshot_backend, load_default_snapshot_backend):
    return route_backend_provision_7(strategy = strategy, backend = backend, router = router, plan = plan, vouchers = vouchers, progress = progress, um_base = um_base, load_snapshot_backend = load_snapshot_backend, load_default_snapshot_backend = load_default_snapshot_backend)


def route_backend_delete(*, strategy, backend, router, plan, vouchers, progress, um_base, load_snapshot_backend, load_default_snapshot_backend):
    return route_backend_delete_7(strategy = strategy, backend = backend, router = router, plan = plan, vouchers = vouchers, progress = progress, um_base = um_base, load_snapshot_backend = load_snapshot_backend, load_default_snapshot_backend = load_default_snapshot_backend)


def route_change_plan(*, strategy, controller, router, router_id, plan_id, batch_id, progress, um_base, load_snapshot_controller, load_default_snapshot_controller):
    return route_change_plan_7(strategy = strategy, controller = controller, router = router, router_id = router_id, plan_id = plan_id, batch_id = batch_id, progress = progress, um_base = um_base, load_snapshot_controller = load_snapshot_controller, load_default_snapshot_controller = load_default_snapshot_controller)


def tune_cycle_env_overrides(overrides = None, *, cards_per_cycle, profile_change):
    tuned = dict(overrides)
    cycle_size = max(1, int(cards_per_cycle))
    if cycle_size <= 49:
        strategy_chunk = cycle_size
    elif cycle_size <= 400:
        strategy_chunk = 32
    else:
        strategy_chunk = min(max(100, int(math.ceil(cycle_size / 4))), 256)
    add_threshold = 0 if cycle_size <= 49 else 32
    activate_threshold = 0 if cycle_size <= 49 else 1
# WARNING: Decompyle incomplete


def tune_delete_env_overrides(overrides = None, *, requested_count, batch_delete):
    return tune_delete_env_overrides_7(overrides, requested_count = requested_count, batch_delete = batch_delete)


def tune_safe_activation_env_overrides(overrides = None, *, profile_change):
    tuned = dict(overrides)
# WARNING: Decompyle incomplete

__all__ = [
    'ROUTEROS_7_20_7_STRATEGY',
    'route_backend_delete',
    'route_backend_provision',
    'route_change_plan',
    'tune_cycle_env_overrides',
    'tune_delete_env_overrides',
    'tune_safe_activation_env_overrides']
