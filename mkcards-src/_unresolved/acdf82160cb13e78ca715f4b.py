# Source Generated with Decompyle++
# File: acdf82160cb13e78ca715f4b.pyc (Python 3.12)

from __future__ import annotations
from typing import Any
from base import UserManagerVersionStrategy
from ros6_48 import ROUTEROS_6_48_STRATEGY, route_backend_delete as route_backend_delete_648, route_backend_provision as route_backend_provision_648, route_change_plan as route_change_plan_648, tune_cycle_env_overrides as tune_cycle_env_overrides_648, tune_delete_env_overrides as tune_delete_env_overrides_648, tune_safe_activation_env_overrides as tune_safe_activation_env_overrides_648
from ros6_49 import ROUTEROS_6_49_STRATEGY, route_backend_delete as route_backend_delete_649, route_backend_provision as route_backend_provision_649, route_change_plan as route_change_plan_649, tune_cycle_env_overrides as tune_cycle_env_overrides_649, tune_delete_env_overrides as tune_delete_env_overrides_649, tune_safe_activation_env_overrides as tune_safe_activation_env_overrides_649
from ros7 import ROUTEROS_7_STRATEGY, route_backend_delete as route_backend_delete_7, route_backend_provision as route_backend_provision_7, route_change_plan as route_change_plan_7, tune_cycle_env_overrides as tune_cycle_env_overrides_7, tune_delete_env_overrides as tune_delete_env_overrides_7, tune_safe_activation_env_overrides as tune_safe_activation_env_overrides_7
from ros7_20_7 import ROUTEROS_7_20_7_STRATEGY, route_backend_delete as route_backend_delete_7207, route_backend_provision as route_backend_provision_7207, route_change_plan as route_change_plan_7207, tune_cycle_env_overrides as tune_cycle_env_overrides_7207, tune_delete_env_overrides as tune_delete_env_overrides_7207, tune_safe_activation_env_overrides as tune_safe_activation_env_overrides_7207
_BACKEND_PROVISION_ROUTERS = {
    ROUTEROS_7_20_7_STRATEGY.key: route_backend_provision_7207,
    ROUTEROS_7_STRATEGY.key: route_backend_provision_7,
    ROUTEROS_6_49_STRATEGY.key: route_backend_provision_649,
    ROUTEROS_6_48_STRATEGY.key: route_backend_provision_648 }
_BACKEND_DELETE_ROUTERS = {
    ROUTEROS_7_20_7_STRATEGY.key: route_backend_delete_7207,
    ROUTEROS_7_STRATEGY.key: route_backend_delete_7,
    ROUTEROS_6_49_STRATEGY.key: route_backend_delete_649,
    ROUTEROS_6_48_STRATEGY.key: route_backend_delete_648 }
_CHANGE_PLAN_ROUTERS = {
    ROUTEROS_7_20_7_STRATEGY.key: route_change_plan_7207,
    ROUTEROS_7_STRATEGY.key: route_change_plan_7,
    ROUTEROS_6_49_STRATEGY.key: route_change_plan_649,
    ROUTEROS_6_48_STRATEGY.key: route_change_plan_648 }
_CYCLE_TUNERS = {
    ROUTEROS_7_20_7_STRATEGY.key: tune_cycle_env_overrides_7207,
    ROUTEROS_7_STRATEGY.key: tune_cycle_env_overrides_7,
    ROUTEROS_6_49_STRATEGY.key: tune_cycle_env_overrides_649,
    ROUTEROS_6_48_STRATEGY.key: tune_cycle_env_overrides_648 }
_DELETE_TUNERS = {
    ROUTEROS_7_20_7_STRATEGY.key: tune_delete_env_overrides_7207,
    ROUTEROS_7_STRATEGY.key: tune_delete_env_overrides_7,
    ROUTEROS_6_49_STRATEGY.key: tune_delete_env_overrides_649,
    ROUTEROS_6_48_STRATEGY.key: tune_delete_env_overrides_648 }
_SAFE_ACTIVATION_TUNERS = {
    ROUTEROS_7_20_7_STRATEGY.key: tune_safe_activation_env_overrides_7207,
    ROUTEROS_7_STRATEGY.key: tune_safe_activation_env_overrides_7,
    ROUTEROS_6_49_STRATEGY.key: tune_safe_activation_env_overrides_649,
    ROUTEROS_6_48_STRATEGY.key: tune_safe_activation_env_overrides_648 }

def run_backend_provision_route(strategy = None, **kwargs):
    if not strategy.key:
        strategy.key
    router = _BACKEND_PROVISION_ROUTERS.get(str(''), route_backend_provision_7)
# WARNING: Decompyle incomplete


def run_backend_delete_route(strategy = None, **kwargs):
    if not strategy.key:
        strategy.key
    router = _BACKEND_DELETE_ROUTERS.get(str(''), route_backend_delete_7)
# WARNING: Decompyle incomplete


def run_change_plan_route(strategy = None, **kwargs):
    if not strategy.key:
        strategy.key
    router = _CHANGE_PLAN_ROUTERS.get(str(''), route_change_plan_7)
# WARNING: Decompyle incomplete


def tune_cycle_env(strategy = None, overrides = None, **kwargs):
    if not strategy.key:
        strategy.key
    tuner = _CYCLE_TUNERS.get(str(''), tune_cycle_env_overrides_7)
# WARNING: Decompyle incomplete


def tune_delete_env(strategy = None, overrides = None, **kwargs):
    if not strategy.key:
        strategy.key
    tuner = _DELETE_TUNERS.get(str(''), tune_delete_env_overrides_7)
# WARNING: Decompyle incomplete


def tune_safe_activation_env(strategy = None, overrides = None, **kwargs):
    if not strategy.key:
        strategy.key
    tuner = _SAFE_ACTIVATION_TUNERS.get(str(''), tune_safe_activation_env_overrides_7)
# WARNING: Decompyle incomplete

__all__ = [
    'run_backend_delete_route',
    'run_backend_provision_route',
    'run_change_plan_route',
    'tune_cycle_env',
    'tune_delete_env',
    'tune_safe_activation_env']
