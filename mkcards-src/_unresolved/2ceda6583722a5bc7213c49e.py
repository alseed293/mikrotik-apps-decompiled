# Source Generated with Decompyle++
# File: 2ceda6583722a5bc7213c49e.pyc (Python 3.12)

from __future__ import annotations
import asyncio
import logging
from contextlib import suppress
from typing import TYPE_CHECKING
import flet as ft
from mkcards.domain.enums import AuthMode
from mkcards.ui_flet.views.excel_voucher_import import build_add_cards_batch_tabs
from mkcards.ui_flet.wallet_theme import WALLET_BG, WALLET_BORDER, WALLET_DARK_BG, WALLET_DARK_BORDER, WALLET_DARK_SURFACE, WALLET_DARK_SURFACE_HIGH, WALLET_GREEN, WALLET_NAVY, WALLET_SURFACE, wallet_accent_blue
from panel import _Panel
from plan_options_form import _PlanOptionsForm
from print_box import _PrintBox
from recent_batches_table import _RecentBatchesTable
from template_preview import _TemplatePreview
if TYPE_CHECKING:
    from mkcards.domain.entities import Plan, Router
    from mkcards.ui_flet.controller import AppController
_LOG = logging.getLogger('mkcards')

class _HotspotAddCardsView:
    '''تجميع شاشة إضافة كروت الهوتسبوت مع غلاف بصري موحّد.'''
    
    def __init__(self = None, ctrl = None):
        self.ctrl = ctrl
        dark_theme = bool(ctrl.state.theme == 'dark')
        self.dark_theme = dark_theme
        self.accent = wallet_accent_blue(dark_theme)
        self.brand = ft.Colors.TEAL_300 if dark_theme else WALLET_GREEN
        self.text_primary = ft.Colors.WHITE if dark_theme else WALLET_NAVY
        self.text_secondary = ft.Colors.with_opacity(0.86, ft.Colors.WHITE) if dark_theme else ft.Colors.with_opacity(0.72, WALLET_NAVY)
        self.header_bg = self.accent

    
    def build(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def _loading_view(self = None, *, content_padding, message):
        tokens = self._theme_tokens()
        if not self.ctrl.is_mobile_platform():
            self.ctrl.is_mobile_platform()
            if not self.ctrl.is_android_platform():
                self.ctrl.is_android_platform()
        phone_view = bool(self.ctrl.is_compact_view(560))
        if not message:
            message
        root = ft.Container(expand = True, gradient = tokens['page_gradient'], content = ft.Column(expand = True, scroll = ft.ScrollMode.AUTO if phone_view else ft.ScrollMode.ALWAYS, spacing = 0, controls = [
            ft.Container(padding = ft.Padding.symmetric(horizontal = content_padding, vertical = 6), content = ft.Column(spacing = 10, tight = True, horizontal_alignment = ft.CrossAxisAlignment.CENTER, controls = [
                ft.ProgressRing(width = 36, height = 36, stroke_width = 3.5, color = self.accent),
                ft.Text(str(self.ctrl.t('loading_data')), size = 13, color = self.text_secondary, text_align = ft.TextAlign.CENTER)]))]))
        return root

    
    def _schedule_loading_settle(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def _theme_tokens(self = None):
        dark = self.dark_theme
        outline = ft.Colors.with_opacity(0.54, WALLET_DARK_BORDER) if dark else WALLET_BORDER
        surface_low = WALLET_DARK_BG if dark else WALLET_BG
        surface_high = WALLET_DARK_SURFACE_HIGH if dark else WALLET_SURFACE
        panel_bg = WALLET_DARK_SURFACE if dark else WALLET_SURFACE
        accent_soft = ft.Colors.with_opacity(0.14, self.accent)
        page_gradient = ft.LinearGradient(begin = ft.Alignment.TOP_LEFT, end = ft.Alignment.BOTTOM_RIGHT, colors = [
            WALLET_DARK_BG if dark else WALLET_BG,
            WALLET_DARK_BG if dark else WALLET_BG])
        shell_gradient = ft.LinearGradient(begin = ft.Alignment.TOP_LEFT, end = ft.Alignment.BOTTOM_RIGHT, colors = [
            panel_bg,
            surface_high])
        hero_gradient = ft.LinearGradient(begin = ft.Alignment.TOP_LEFT, end = ft.Alignment.BOTTOM_RIGHT, colors = [
            self.accent,
            self.brand])
        hero_title_color = ft.Colors.WHITE if self.dark_theme else self.text_primary
        hero_subtitle_color = ft.Colors.with_opacity(0.86, ft.Colors.WHITE) if self.dark_theme else ft.Colors.with_opacity(0.84, self.text_primary)
        hero_icon_color = ft.Colors.WHITE if self.dark_theme else self.accent
        shadow_soft = ft.BoxShadow(blur_radius = 18, spread_radius = 0, color = ft.Colors.with_opacity(0.07 if dark else 0.04, ft.Colors.BLACK), offset = ft.Offset(0, 4))
        shadow_glow = ft.BoxShadow(blur_radius = 18, spread_radius = 0, color = ft.Colors.with_opacity(0.08, self.accent), offset = ft.Offset(0, 4))
        return {
            'outline': outline,
            'panel_bg': panel_bg,
            'accent_soft': accent_soft,
            'page_gradient': page_gradient,
            'shell_gradient': shell_gradient,
            'hero_gradient': hero_gradient,
            'hero_title_color': hero_title_color,
            'hero_subtitle_color': hero_subtitle_color,
            'hero_icon_color': hero_icon_color,
            'shadow_soft': shadow_soft,
            'shadow_glow': shadow_glow,
            'text_primary': self.text_primary,
            'text_secondary': self.text_secondary }

    
    def _ensure_default_selection(self = None, *, routers, hotspot_plans, hotspot_plan_ids):
        pass
    # WARNING: Decompyle incomplete



def build_hotspot_add_cards_view(ctrl = None):
    '''نقطة الدخول لبناء شاشة إضافة كروت الهوتسبوت.'''
    return _HotspotAddCardsView(ctrl).build()

