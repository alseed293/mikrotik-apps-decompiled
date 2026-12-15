# Source Generated with Decompyle++
# File: dialogs_selected_um_repairs.pyc (Python 3.12)

'''Dialog for replacing digits at the beginning or end of batch usernames.'''
from __future__ import annotations
import asyncio
from contextlib import suppress
from typing import TYPE_CHECKING, Callable
import flet as ft
from mkcards.application.change_batch_username_edges import BatchUsernameEdge, build_batch_username_edge_values
from mkcards.domain.enums import AuthMode
from mkcards.ui_flet.dialogs_selected_um_repairs import confirm_selected_um_repair, ensure_selected_um_router_connection
from mkcards.ui_flet.wallet_theme import BORDER_RADIUS_MD, readable_text_on, wallet_color_tokens
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController

def open_change_batch_username_edges_dialog(ctrl = None, *, batch_id, auth_mode, router_id, usernames, on_changed):
    '''Open the username edge editor for a batch or exact router selection.'''
    pass
# WARNING: Decompyle incomplete


def _show_batch_username_sync_required_dialog(ctrl = None, *, batch_id, router_id, auth_mode, on_changed):
    '''Offer the same Sync now flow used by other batch mutations.'''
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'open_change_batch_username_edges_dialog']
