# Source Generated with Decompyle++
# File: 948c3c81548c55fb1f010041.pyc (Python 3.12)

from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass
from typing import TYPE_CHECKING
import flet as ft
from mkcards.ui_flet.wallet_theme import BORDER_RADIUS_MD, SPACING_MD, SPACING_LG
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController
TabBuilder = Callable[(..., ft.Control)]
SettingsTabSpec = <NODE:12>()

def build_settings_panel_card(*, panel_bg, outline_color, dark_theme, narrow_view, compact_view, content, padding_x, padding_y, radius):
    pass
# WARNING: Decompyle incomplete


def build_settings_section_header(*, title, subtitle, icon, tone, text_primary, text_secondary, narrow_view, rtl, trailing):
    if not subtitle:
        subtitle
    title_col = ft.Column(expand = True, spacing = 2, tight = True, horizontal_alignment = ft.CrossAxisAlignment.END if rtl else ft.CrossAxisAlignment.START, controls = [
        ft.Text(title, size = 15 if narrow_view else 16, weight = ft.FontWeight.W_700, color = text_primary, text_align = ft.TextAlign.RIGHT if rtl else ft.TextAlign.LEFT),
        ft.Text('—', size = 11 if narrow_view else 12, color = text_secondary, max_lines = 2, overflow = ft.TextOverflow.ELLIPSIS, text_align = ft.TextAlign.RIGHT if rtl else ft.TextAlign.LEFT)])
    header_controls = [
        ft.Container(width = 32 if narrow_view else 36, height = 32 if narrow_view else 36, border_radius = 10, bgcolor = ft.Colors.with_opacity(0.08, tone), alignment = ft.Alignment.CENTER, content = ft.Icon(icon, color = tone, size = 19 if narrow_view else 20)),
        title_col]
# WARNING: Decompyle incomplete


def build_settings_status_badge(*, label, tone, narrow_view):
    return ft.Container(padding = ft.Padding.symmetric(horizontal = 9 if narrow_view else 10, vertical = 5), border_radius = 999, bgcolor = ft.Colors.with_opacity(0.08, tone), border = None, content = ft.Text(label, size = 10 if narrow_view else 11, weight = ft.FontWeight.W_700, color = tone, max_lines = 1, overflow = ft.TextOverflow.ELLIPSIS))

