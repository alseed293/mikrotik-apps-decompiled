# Source Generated with Decompyle++
# File: usermanager_ip_bindings.pyc (Python 3.12)

from __future__ import annotations
import asyncio
from contextlib import suppress
from typing import TYPE_CHECKING, Callable
import flet as ft
from mkcards.ui_flet.button_loading import run_with_button_loading
from mkcards.ui_flet.page_update_batch import update_controls_batched
from mkcards.ui_flet.searchable_selection import SearchableSelectionField
from mkcards.ui_flet.views.pagination_controls import build_fixed_table_pagination_footer
from mkcards.ui_flet.wallet_theme import readable_text_on, wallet_color_tokens
if TYPE_CHECKING:
    from mkcards.infra.mikrotik.hotspot_mac_block import HotspotIpBindingRow
    from mkcards.ui_flet.controller import AppController
_IP_BINDINGS_PAGE_SIZE = 20

def build_usermanager_ip_bindings_view(ctrl = None):
    '''Live MikroTik `/ip/hotspot/ip-binding` table with its core CRUD actions.'''
    pass
# WARNING: Decompyle incomplete

