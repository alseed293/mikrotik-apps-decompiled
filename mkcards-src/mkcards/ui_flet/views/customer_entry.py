# Source Generated with Decompyle++
# File: customer_entry.pyc (Python 3.12)

'''Mode selection and customer-account entry for the optional v2 flow.'''
from __future__ import annotations
from contextlib import suppress
import re
from typing import TYPE_CHECKING, Callable
import flet as ft
from mkcards.ui_flet.wallet_theme import WALLET_BG, WALLET_DARK_BG, readable_text_on, safe_area, wallet_card_border, wallet_color_tokens, wallet_soft_shadow
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController

def _entry_content_width(ctrl = None, preferred = None):
    horizontal_padding = 16 if ctrl.is_compact_view(920) else 32
    return min(preferred, ctrl.bounded_width(preferred, horizontal_margin = horizontal_padding * 2))


def _root_shell(ctrl = None, content = None):
    dark = ctrl.state.theme == 'dark'
    return ft.Container(expand = True, bgcolor = WALLET_DARK_BG if dark else WALLET_BG, content = safe_area(ft.Container(expand = True, alignment = ft.Alignment.CENTER, padding = ft.Padding.symmetric(horizontal = 16 if ctrl.is_compact_view(920) else 32, vertical = 10 if ctrl.is_compact_view(920) else 18), content = content)))


def _brand_header(ctrl = None, *, title, subtitle):
    dark = ctrl.state.theme == 'dark'
    tokens = wallet_color_tokens(is_dark = dark)
    return ft.Column(tight = True, spacing = 8, horizontal_alignment = ft.CrossAxisAlignment.CENTER, controls = [
        ft.Container(width = 68, height = 68, border_radius = 22, alignment = ft.Alignment.CENTER, bgcolor = ft.Colors.with_opacity(0.14, tokens.primary), border = ft.Border.all(1, ft.Colors.with_opacity(0.28, tokens.primary)), content = ft.Icon(ft.Icons.ROUTER, size = 34, color = tokens.primary)),
        ft.Text(title, size = 25 if ctrl.is_compact_view(420) else 29, weight = ft.FontWeight.W_800, color = tokens.text_primary, text_align = ft.TextAlign.CENTER),
        ft.Text(subtitle, size = 13, color = tokens.text_secondary, text_align = ft.TextAlign.CENTER)])


def _mode_card(ctrl = None, *, icon, title, subtitle, accent, on_click, expand, notice):
    dark = ctrl.state.theme == 'dark'
    tokens = wallet_color_tokens(is_dark = dark)
    narrow = ctrl.is_compact_view(420)
    foreground = readable_text_on(accent)
    return ft.Container(expand = expand, padding = 18 if narrow else 22, border_radius = 18, bgcolor = tokens.surface, border = ft.Border.all(1, tokens.border), shadow = wallet_soft_shadow(0.025, blur = 16, y = 3), content = ft.Column(tight = True, spacing = 11 if narrow else 13, horizontal_alignment = ft.CrossAxisAlignment.CENTER, controls = ft.CrossAxisAlignment.CENTER[ft.FilledButton(content = ft.Text(ctrl.t('customer_mode_continue'), weight = ft.FontWeight.W_700, color = foreground), icon = ft.Icons.ARROW_FORWARD_ROUNDED, on_click = on_click, style = ft.ButtonStyle(bgcolor = accent, color = foreground), height = 48)]))


def build_customer_mode_root(ctrl = None):
    pass
# WARNING: Decompyle incomplete


def _field(ctrl = None, label_key = None, attr = None, *, icon, on_suggestion_selected, **kwargs):
    pass
# WARNING: Decompyle incomplete


def _show_customer_account_identifier(ctrl = None, device_identifier = None):
    pass
# WARNING: Decompyle incomplete


def _friendly_customer_error(ctrl = None, error = None):
    pass
# WARNING: Decompyle incomplete


def build_customer_auth_root(ctrl = None):
    pass
# WARNING: Decompyle incomplete


def build_customer_entry_root(ctrl = None):
    if ctrl.state.customer_entry_stage == 'customer':
        return build_customer_auth_root(ctrl)
    return None(ctrl)


def build_active_customer_banner(ctrl = None):
    pass
# WARNING: Decompyle incomplete

