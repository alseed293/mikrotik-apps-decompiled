# Source Generated with Decompyle++
# File: 7ade100aaff4e636a0cbc3da.pyc (Python 3.12)

'''
شاشة عرض الباقات (Plans).

تعرض قائمة الباقات الموجودة وتتيح إضافة باقة جديدة.
'''
from __future__ import annotations
import asyncio
from contextlib import suppress
from typing import TYPE_CHECKING, Callable
import flet as ft
from mkcards.domain.enums import AuthMode
from mkcards.ui_flet.business_feature_controls import business_feature_button_binding
from mkcards.ui_flet.dialogs import open_plan_dialog
from mkcards.ui_flet.reference_data import get_ui_plans, get_ui_routers
from mkcards.ui_flet.views.pagination_controls import build_pagination_row
from mkcards.ui_flet.wallet_theme import WALLET_BG, WALLET_BG_ALT, WALLET_GREEN, WALLET_NAVY, WALLET_DARK_BG, WALLET_DARK_SURFACE, WALLET_DARK_SURFACE_HIGH, readable_text_on, wallet_accent_blue, wallet_color_tokens, BORDER_RADIUS_MD, BORDER_RADIUS_LG
if TYPE_CHECKING:
    from mkcards.domain.entities import Plan
    from mkcards.ui_flet.controller import AppController

def _resolve_plans_refresh_attr(ctrl = None):
    if not getattr(ctrl.state, 'screen', ''):
        getattr(ctrl.state, 'screen', '')
    if str('').strip().lower() != 'main':
        return None
    if not getattr(ctrl.state, 'nav_index', 0):
        getattr(ctrl.state, 'nav_index', 0)
    nav_index = int(0)
    if nav_index == 1:
        if not getattr(ctrl.state, 'usermanager_tab', ''):
            getattr(ctrl.state, 'usermanager_tab', '')
        if str('').strip().lower() == 'manage_plans':
            return '_um_manage_plans_refresh'
    if nav_index == 2:
        if not getattr(ctrl.state, 'hotspot_tab', ''):
            getattr(ctrl.state, 'hotspot_tab', '')
        if str('').strip().lower() == 'manage_plans':
            return '_hotspot_manage_plans_refresh'


def _build_plans_loaded_view(ctrl = None, *, title, allowed_plan_modes, refresh_view):
    '''بناء شاشة الباقات.

    Args:
        ctrl: المتحكم الرئيسي للتطبيق.
        title: عنوان اختياري أعلى الشاشة.
        allowed_plan_modes: فلترة اختيارية لعرض الباقات المتوافقة فقط مع أنماط المصادقة المحددة.
    '''
    pass
# WARNING: Decompyle incomplete


def build_plans_view(ctrl = None, *, title, allowed_plan_modes):
    pass
# WARNING: Decompyle incomplete

