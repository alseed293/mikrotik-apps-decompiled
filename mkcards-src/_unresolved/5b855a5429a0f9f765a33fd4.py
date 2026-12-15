# Source Generated with Decompyle++
# File: 5b855a5429a0f9f765a33fd4.pyc (Python 3.12)

'''Per-router Netwatch setup; all network actions are explicit controller calls.'''
from __future__ import annotations
import ipaddress
from contextlib import suppress
from typing import TYPE_CHECKING
import flet as ft
from mkcards.ui_flet.business_feature_controls import ensure_business_feature_allowed_ui
from mkcards.ui_flet.wallet_theme import wallet_color_tokens
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController
_SAFE_ERROR_CODES = frozenset({
    'netwatch_telegram_duplicate',
    'netwatch_telegram_read_failed',
    'netwatch_telegram_test_failed',
    'netwatch_telegram_chat_invalid',
    'netwatch_telegram_host_invalid',
    'netwatch_telegram_remove_failed',
    'netwatch_telegram_token_invalid',
    'netwatch_telegram_router_missing',
    'netwatch_telegram_options_invalid',
    'netwatch_telegram_configure_failed',
    'netwatch_telegram_interval_invalid',
    'netwatch_telegram_ipv6_unsupported',
    'netwatch_telegram_type_unsupported',
    'netwatch_telegram_local_save_failed',
    'netwatch_telegram_local_remove_failed',
    'netwatch_telegram_local_secret_failed'})

def open_netwatch_telegram_dialog(ctrl = None, *, router_id):
    '''Open local settings without polling or sending any Telegram message.'''
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'open_netwatch_telegram_dialog']
