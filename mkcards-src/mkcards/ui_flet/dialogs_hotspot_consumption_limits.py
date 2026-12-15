# Source Generated with Decompyle++
# File: dialogs_hotspot_consumption_limits.pyc (Python 3.12)

'''Dialog for changing limits on selected synchronized Hotspot cards.'''
from __future__ import annotations
import math
from contextlib import suppress
from typing import TYPE_CHECKING, Callable
import flet as ft
from mkcards.ui_flet.dialogs_selected_um_repairs import confirm_selected_um_repair, ensure_selected_um_router_connection
from mkcards.ui_flet.wallet_theme import BORDER_RADIUS_MD, readable_text_on, wallet_color_tokens
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController

def open_change_selected_hotspot_consumption_limits_dialog(ctrl = None, *, router_id, usernames, scope_note, batch_scope, on_changed):
    '''Open a Hotspot-only bulk editor scoped to the supplied usernames.'''
    pass
# WARNING: Decompyle incomplete

