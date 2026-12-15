# Source Generated with Decompyle++
# File: usermanager_tabs.pyc (Python 3.12)

from __future__ import annotations
from importlib import import_module
from typing import TYPE_CHECKING
import flet as ft
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController
_TAB_META: 'dict[str, tuple[str, ft.IconData]]' = {
    'add_cards': ('usermanager_tab_add_cards', ft.Icons.CONFIRMATION_NUMBER),
    'manage_cards': ('usermanager_tab_manage_cards', ft.Icons.BADGE),
    'manage_plans': ('usermanager_tab_manage_plans', ft.Icons.LIST_ALT),
    'reports': ('usermanager_tab_reports', ft.Icons.INSIGHTS),
    'device_reports': ('usermanager_tab_device_reports', ft.Icons.ROUTER),
    'advanced': ('usermanager_tab_advanced', getattr(ft.Icons, 'TUNE', ft.Icons.SETTINGS)) }
USERMANAGER_TAB_ORDER: 'tuple[str, ...]' = tuple(_TAB_META)

def normalize_usermanager_tab(value = None):
    if not value:
        value
    key = str('').strip().lower()
    if key in _TAB_META:
        return key
    return None[0]


def get_usermanager_tab_spec(value = None):
    key = normalize_usermanager_tab(value)
    return import_module(f'''{__name__}.{key}''').SPEC


def get_usermanager_tab_label(ctrl = None, value = None):
    (label_key, _icon) = _TAB_META[normalize_usermanager_tab(value)]
    return ctrl.t(label_key)


def get_usermanager_tab_icon(value = None):
    (_label_key, icon) = _TAB_META[normalize_usermanager_tab(value)]
    return icon


def build_usermanager_tab_content(ctrl = None, value = None):
    return get_usermanager_tab_spec(value).build_content(ctrl)


def build_usermanager_tab_shell(ctrl = None, value = None):
    del ctrl
    del value

__all__ = [
    'USERMANAGER_TAB_ORDER',
    'build_usermanager_tab_content',
    'build_usermanager_tab_shell',
    'get_usermanager_tab_icon',
    'get_usermanager_tab_label',
    'get_usermanager_tab_spec',
    'normalize_usermanager_tab']
