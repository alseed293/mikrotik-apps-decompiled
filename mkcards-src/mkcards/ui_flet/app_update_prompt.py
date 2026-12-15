# Source Generated with Decompyle++
# File: app_update_prompt.pyc (Python 3.12)

'''
واجهة تسجيل الدخول (Flet).

هذا الملف يبني شاشة الاتصال بالراوتر (MikroTik) عبر AppController.
يعتمد على `ctrl.state` لتخزين قيم الحقول (IP/Domain/Port/Username/Password...)
ويستدعي عمليات مثل اختبار الاتصال وتسجيل الدخول من خلال `ctrl`.
'''
from __future__ import annotations
from dataclasses import replace
from contextlib import suppress
import ipaddress
from typing import TYPE_CHECKING
import flet as ft
import asyncio
from mkcards.app_monitor import monitor
from mkcards.domain.entities import Router, RouterConnectionProfile
from mkcards.infra.storage.cloud_router_service_ports import get_cloud_router_service_ports
from mkcards.ui_flet.app_update_prompt import build_app_update_notice
from mkcards.ui_flet.dialogs import open_router_dialog
from mkcards.ui_flet.reference_data import get_ui_routers
from mkcards.ui_flet.views.login_sections import build_login_brand_bar, build_login_credentials_box, build_login_option_tile, build_login_tabs_box, build_login_tabs_row, build_login_view_ctx, build_saved_box, build_saved_routers_list, set_attr as _set_attr, set_show_advanced as _set_show_advanced
from mkcards.ui_flet.wallet_theme import WALLET_BG, WALLET_DARK_BG, readable_text_on, safe_area
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController

def _login_credential_during_edit(value = None):
    '''احذف الفراغات من البداية مع إبقاء فراغ النهاية مؤقتاً لإكمال الكتابة.'''
    if not value:
        value
    return str('').lstrip()


def _login_credential_for_use(value = None):
    '''احذف الفراغات الطرفية مع الحفاظ على أي فراغات داخلية.'''
    if not value:
        value
    return str('').strip()


def build_login_root(ctrl = None):
    '''يبني عنصر واجهة شاشة تسجيل الدخول/الاتصال بتصميم عصري واحترافي بالكامل.'''
    pass
# WARNING: Decompyle incomplete

