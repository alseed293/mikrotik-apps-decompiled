# Source Generated with Decompyle++
# File: dialogs_plan.pyc (Python 3.12)

'''Plan dialog extracted from the dialogs facade.'''
from __future__ import annotations
import asyncio
from contextlib import suppress
from typing import TYPE_CHECKING
import flet as ft
from mkcards.domain.entities import Plan
from mkcards.domain.enums import AuthMode
from mkcards.app_monitor import monitor
from mkcards.ui_flet.button_loading import run_with_button_loading
from mkcards.ui_flet.wallet_theme import BORDER_RADIUS_MD, readable_text_on, wallet_color_tokens, wallet_text_style
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController

def open_plan_dialog(ctrl = None, *, fixed_mode, plan):
    '''فتح نافذة إضافة/تعديل باقة (Plan) بتصميم حديث.'''
    pass
# WARNING: Decompyle incomplete

