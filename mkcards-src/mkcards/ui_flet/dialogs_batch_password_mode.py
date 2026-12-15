# Source Generated with Decompyle++
# File: dialogs_batch_password_mode.pyc (Python 3.12)

'''Dialog for changing the password category of one existing batch.'''
from __future__ import annotations
import asyncio
from contextlib import suppress
from typing import TYPE_CHECKING, Callable
import flet as ft
from mkcards.application.change_batch_passwords import BatchPasswordMode, DEFAULT_PASSWORD_ALPHABET, DIGITS_PASSWORD_ALPHABET
from mkcards.domain.enums import AuthMode
from mkcards.ui_flet.dialogs_selected_um_repairs import confirm_selected_um_repair, ensure_selected_um_router_connection
from mkcards.ui_flet.wallet_theme import BORDER_RADIUS_MD, readable_text_on, wallet_color_tokens
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController

def open_change_batch_password_mode_dialog(ctrl = None, *, batch_id, auth_mode, router_id, usernames, on_changed):
    '''Open the password editor for a batch or exact router-card selection.'''
    pass
# WARNING: Decompyle incomplete


def _show_batch_password_sync_required_dialog(ctrl = None, *, batch_id, router_id, auth_mode, on_changed):
    '''Use the same Sync now guard used by the Add cards flow.'''
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'open_change_batch_password_mode_dialog']
