# Source Generated with Decompyle++
# File: a248e3ab3af9e2f1e8eb0d7a.pyc (Python 3.12)

from __future__ import annotations
import asyncio
from contextlib import suppress
from typing import TYPE_CHECKING
import flet as ft
from mkcards.infra.android_background_operation import ANDROID_OPERATION_NOTIFICATIONS_SETTING_KEY, configure_android_operation_notifications, request_android_operation_notification_permission
from mkcards.infra.rendering.pdf_output_preferences import PDF_FONT_CATALOG, PDF_IMAGE_DPI_OPTIONS, delete_downloaded_pdf_font, download_pdf_font, downloaded_pdf_font_path, is_pdf_font_available
from base import SettingsTabSpec, build_settings_panel_card, build_settings_section_header
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController

def build_settings_management_tab(ctrl = None, *, is_admin, panel_bg, surface_low, outline_color, text_primary, text_secondary, accent, compact_view, narrow_view, dark_theme):
    del is_admin
    section_gap = 8 if compact_view else 10
    background_operations_card = _build_background_operations_settings_card(ctrl, panel_bg = panel_bg, surface_low = surface_low, outline_color = outline_color, text_primary = text_primary, text_secondary = text_secondary, accent = accent, compact_view = compact_view, narrow_view = narrow_view, dark_theme = dark_theme) if ctrl.is_android_platform() else None
    pdf_settings_card = _build_pdf_output_settings_card(ctrl, panel_bg = panel_bg, surface_low = surface_low, outline_color = outline_color, text_primary = text_primary, text_secondary = text_secondary, accent = accent, compact_view = compact_view, narrow_view = narrow_view, dark_theme = dark_theme)
# WARNING: Decompyle incomplete


def _build_background_operations_settings_card(ctrl = None, *, panel_bg, surface_low, outline_color, text_primary, text_secondary, accent, compact_view, narrow_view, dark_theme):
    pass
# WARNING: Decompyle incomplete


def _build_pdf_output_settings_card(ctrl = None, *, panel_bg, surface_low, outline_color, text_primary, text_secondary, accent, compact_view, narrow_view, dark_theme):
    pass
# WARNING: Decompyle incomplete


def _build_settings_section_shell(*, title, subtitle, icon, tone, panel_bg, outline_color, text_primary, text_secondary, dark_theme, narrow_view, rtl, content):
    return build_settings_panel_card(panel_bg = panel_bg, outline_color = outline_color, dark_theme = dark_theme, narrow_view = narrow_view, compact_view = False, padding_x = 10, padding_y = 10, radius = 16, content = ft.Column(spacing = 8, controls = [
        build_settings_section_header(title = title, subtitle = subtitle, icon = icon, tone = tone, text_primary = text_primary, text_secondary = text_secondary, narrow_view = narrow_view, rtl = rtl),
        content]))


def _build_usermanager_cycle_settings_card(ctrl = None, *, panel_bg, surface_low, outline_color, text_primary, text_secondary, accent, compact_view, narrow_view, dark_theme):
    pass
# WARNING: Decompyle incomplete


def _wrap_settings_section(content = None, *, height):
    return ft.Container(height = height, clip_behavior = ft.ClipBehavior.ANTI_ALIAS, content = content)

SPEC = SettingsTabSpec(key = 'settings', label_key = 'settings_tab_settings', build_content = build_settings_management_tab)
