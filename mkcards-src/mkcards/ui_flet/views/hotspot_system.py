# Source Generated with Decompyle++
# File: hotspot_system.pyc (Python 3.12)

'''واجهة نظام الهوتسبوت مع تنقل داخلي بين خدماته.'''
from __future__ import annotations
import asyncio
import logging
from contextlib import suppress
from typing import TYPE_CHECKING
import flet as ft
from mkcards.ui_flet.dialogs_single_card_service import show_single_card_service_dialog
from mkcards.ui_flet.wallet_theme import WALLET_BORDER, WALLET_DARK_SURFACE, WALLET_DARK_SURFACE_HIGH, WALLET_NAVY, wallet_color_tokens, wallet_empty_state, wallet_soft_shadow
from mkcards.ui_flet.views.hotspot_tabs import HOTSPOT_TAB_ORDER, build_hotspot_tab_content, build_hotspot_tab_shell, get_hotspot_tab_icon, get_hotspot_tab_label, normalize_hotspot_tab
from mkcards.ui_flet.views.urgent_cards import build_urgent_cards_management_page, build_urgent_cards_service_card
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController
_LOG = logging.getLogger('mkcards')
_MOBILE_SERVICE_CARD_TARGET = 10
_MOBILE_SERVICE_CARD_ORDER = ('add_cards', 'manage_cards', 'manage_plans', 'reports', 'accounting', 'actives', 'pages')

def build_hotspot_system_view(ctrl = None):
    '''بناء نظام الهوتسبوت وربط تبويباته الفعلية بالواجهة.'''
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'build_hotspot_system_view']
