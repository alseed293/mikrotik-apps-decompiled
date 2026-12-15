# Source Generated with Decompyle++
# File: 18526bb0fe21784a857bacd2.pyc (Python 3.12)

from __future__ import annotations
from importlib import import_module
from typing import TYPE_CHECKING
import flet as ft
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController
_TAB_META: 'dict[str, tuple[str, ft.IconData]]' = {
    'add_cards': ('hotspot_tab_add_cards', ft.Icons.CONFIRMATION_NUMBER),
    'manage_cards': ('hotspot_tab_manage_cards', ft.Icons.BADGE),
    'actives': ('nav_actives_hotspot', ft.Icons.WIFI_TETHERING),
    'manage_plans': ('hotspot_tab_manage_plans', ft.Icons.LIST_ALT),
    'reports': ('hotspot_tab_reports', ft.Icons.SPEED),
    'accounting': ('hotspot_tab_accounting', ft.Icons.ACCOUNT_BALANCE_WALLET),
    'pages': ('hotspot_tab_pages', ft.Icons.WEB) }
HOTSPOT_TAB_ORDER: 'tuple[str, ...]' = tuple(_TAB_META)

def normalize_hotspot_tab(value = None):
    if not value:
        value
    key = str('').strip().lower()
    if key in _TAB_META:
        return key
    return None[0]


def get_hotspot_tab_spec(value = None):
    key = normalize_hotspot_tab(value)
    return import_module(f'''{__name__}.{key}''').SPEC


def get_hotspot_tab_label(ctrl = None, value = None):
    (label_key, _icon) = _TAB_META[normalize_hotspot_tab(value)]
    return ctrl.t(label_key)


def get_hotspot_tab_icon(value = None):
    (_label_key, icon) = _TAB_META[normalize_hotspot_tab(value)]
    return icon


def build_hotspot_tab_content(ctrl = None, value = None):
    return get_hotspot_tab_spec(value).build_content(ctrl)


def build_hotspot_tab_shell(ctrl = None, value = None):
    del ctrl
    del value

__all__ = [
    'HOTSPOT_TAB_ORDER',
    'build_hotspot_tab_content',
    'build_hotspot_tab_shell',
    'get_hotspot_tab_icon',
    'get_hotspot_tab_label',
    'get_hotspot_tab_spec',
    'normalize_hotspot_tab']
