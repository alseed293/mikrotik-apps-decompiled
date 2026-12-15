# Source Generated with Decompyle++
# File: 6d1596c75dfefc20f554b94e.pyc (Python 3.12)

from __future__ import annotations
from mkcards.infra.mikrotik.routeros_version import RouterOsVersionInfo, detect_routeros_version
from mkcards.infra.mikrotik.usermanager_compat import is_root_usermanager_base, resolve_usermanager_base
from base import UserManagerVersionStrategy
from ros6_48 import ROUTEROS_6_48_STRATEGY
from ros6_49 import ROUTEROS_6_49_STRATEGY
from ros7 import ROUTEROS_7_STRATEGY
from ros7_20_7 import ROUTEROS_7_20_7_STRATEGY
_STRATEGIES_BY_KEY: 'dict[str, UserManagerVersionStrategy]' = {
    ROUTEROS_7_20_7_STRATEGY.key: ROUTEROS_7_20_7_STRATEGY,
    ROUTEROS_7_STRATEGY.key: ROUTEROS_7_STRATEGY,
    ROUTEROS_6_49_STRATEGY.key: ROUTEROS_6_49_STRATEGY,
    ROUTEROS_6_48_STRATEGY.key: ROUTEROS_6_48_STRATEGY }

def get_usermanager_strategy(strategy_key = None):
    if not strategy_key:
        strategy_key
    key = str('').strip()
    return _STRATEGIES_BY_KEY.get(key, ROUTEROS_7_STRATEGY)


def select_usermanager_strategy(*, version_info, um_base):
    if not um_base:
        um_base
    resolved_um_base = str('').strip()
# WARNING: Decompyle incomplete


def detect_usermanager_strategy(session = None, *, um_base):
    if not um_base:
        um_base
    if not str('').strip():
        str('').strip()
    resolved_um_base = resolve_usermanager_base(session)
    version_info = detect_routeros_version(session)
    return (select_usermanager_strategy(version_info = version_info, um_base = resolved_um_base), resolved_um_base)

__all__ = [
    'detect_usermanager_strategy',
    'get_usermanager_strategy',
    'select_usermanager_strategy']
