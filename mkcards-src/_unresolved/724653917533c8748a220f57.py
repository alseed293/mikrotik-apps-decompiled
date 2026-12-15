# Source Generated with Decompyle++
# File: 724653917533c8748a220f57.pyc (Python 3.12)

from __future__ import annotations
from contextlib import suppress
from pathlib import Path
from typing import TYPE_CHECKING
import flet as ft
from mkcards.ui_flet.business_feature_controls import business_feature_button_binding
from mkcards.ui_flet.wallet_theme import WALLET_BG_ALT, WALLET_NAVY, wallet_accent_blue, wallet_color_tokens, wallet_soft_shadow
from mkcards.ui_flet.views.pagination_controls import build_fixed_table_pagination_footer
from base import SettingsTabSpec, build_settings_panel_card, build_settings_section_header
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController

async def _share_backup_file_with_sheet(ctrl = None, target = None, *, error_context):
    pass
# WARNING: Decompyle incomplete


def _show_backup_folder_dialog(ctrl = None, folder = None):
    pass
# WARNING: Decompyle incomplete


def _open_backup_dir_with_mobile_fallback(ctrl = None, folder = None, *, error_context):
    if bool(getattr(ctrl, 'is_mobile_platform', (lambda : False))()):
        _show_backup_folder_dialog(ctrl, folder)
        return True
    
    try:
        return bool(ctrl.open_file(folder))
    except Exception:
        exc = None
        ctrl.log_exception(exc, context = error_context)
        exc = None
        del exc
        return False
        exc = None
        del exc



def _share_backup_file(ctrl = None, target = None, *, error_context):
    pass
# WARNING: Decompyle incomplete


def _build_um_backup_card(ctrl = None, *, panel_bg, surface_low, outline_color, text_primary, text_secondary, accent, compact_view, narrow_view, dark_theme, backup_info):
    pass
# WARNING: Decompyle incomplete


def _build_fixed_backup_table(*, header, rows, row_count, outline_color, narrow_view, compact_view):
    '''Keep a backup table footer outside a bounded, independently scrolling body.'''
    estimated_row_height = 142 if narrow_view else 86
    minimum_height = 230 if narrow_view else 180
    if narrow_view:
        pass
    elif compact_view:
        pass
    
    maximum_height = 520
    rows_height = max(minimum_height, min(maximum_height, max(1, int(row_count)) * estimated_row_height))
    rows_view = ft.ListView(height = rows_height, controls = rows, spacing = 0, padding = 0, scroll = ft.ScrollMode.ALWAYS, build_controls_on_demand = True)
    return ft.Container(border_radius = 14, border = ft.Border.all(1, outline_color), clip_behavior = ft.ClipBehavior.HARD_EDGE, content = ft.Column(spacing = 0, controls = [
        header,
        rows_view]))


def _build_usermanager_umb_backups_card(ctrl = None, *, panel_bg, surface_low, outline_color, text_primary, text_secondary, accent, compact_view, narrow_view, dark_theme):
    '''نسخ UMB الأصلية؛ وهي وحدها التي تعرض الاسترجاع إلى الراوتر.'''
    pass
# WARNING: Decompyle incomplete


def _build_local_backup_card(ctrl = None, *, panel_bg, surface_low, outline_color, text_primary, text_secondary, accent, compact_view, narrow_view, dark_theme):
    pass
# WARNING: Decompyle incomplete


def build_settings_backups_tab(ctrl = None, *, is_admin, panel_bg, surface_low, outline_color, text_primary, text_secondary, accent, compact_view, narrow_view, dark_theme):
    pass
# WARNING: Decompyle incomplete


def _build_backup_stat_tile(*, title, value, bg, text_primary, text_secondary, col):
    return ft.Container(col = col, padding = ft.Padding.symmetric(horizontal = 12, vertical = 12), border_radius = 14, bgcolor = bg, content = ft.Column(spacing = 4, controls = [
        ft.Text(title, size = 11, color = text_secondary),
        ft.Text(value, size = 14, weight = ft.FontWeight.W_700, color = text_primary, max_lines = 2, overflow = ft.TextOverflow.ELLIPSIS)]))


def _build_backup_info_tile(*, title, value, bg, text_primary, text_secondary):
    return ft.Container(padding = ft.Padding.symmetric(horizontal = 12, vertical = 11), border_radius = 12, bgcolor = bg, content = ft.Column(spacing = 4, controls = [
        ft.Text(title, size = 11, color = text_secondary),
        ft.Text(value, size = 12.5, weight = ft.FontWeight.W_700, color = text_primary, max_lines = 3, overflow = ft.TextOverflow.ELLIPSIS, selectable = True)]))


def _build_bidi_backup_info_tile(*, title, value, bg, text_primary, text_secondary, rtl, value_ltr):
    tile = _build_backup_info_tile(title = title, value = value, bg = bg, text_primary = text_primary, text_secondary = text_secondary)
    column = tile.content
    if isinstance(column, ft.Column) and len(column.controls) >= 2:
        column.horizontal_alignment = ft.CrossAxisAlignment.STRETCH
        title_text = column.controls[0]
        value_text = column.controls[1]
        if isinstance(title_text, ft.Text):
            title_text.rtl = rtl
            title_text.text_align = ft.TextAlign.RIGHT if rtl else ft.TextAlign.LEFT
        if isinstance(value_text, ft.Text):
            value_text.rtl = False if value_ltr else rtl
            value_text.text_align = ft.TextAlign.LEFT if not value_ltr or rtl else ft.TextAlign.RIGHT
    return tile

SPEC = SettingsTabSpec(key = 'backups', label_key = 'settings_tab_backups', build_content = build_settings_backups_tab)
