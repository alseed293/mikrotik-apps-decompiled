# Source Generated with Decompyle++
# File: router_panel.pyc (Python 3.12)

'''الواجهة الرئيسية المختصرة بأسلوب تطبيق محفظة.

تعتمد هذه النسخة على `DashboardSnapshot` جاهز يتم تحميله في الخلفية،
بحيث يبقى `build_dashboard_view()` خفيفاً ولا ينفذ استعلامات DB مباشرة.
'''
from __future__ import annotations
import asyncio
import logging
import time
from contextlib import suppress
from typing import TYPE_CHECKING, Callable
import flet as ft
from mkcards import __version__ as MKCARDS_VERSION
from mkcards.ui_flet.button_loading import button_loading_handler
from mkcards.ui_flet.business_feature_controls import business_feature_button_binding, ensure_business_feature_allowed_ui
from mkcards.ui_flet.netwatch_neighbor_entry import neighbor_display_identity
from mkcards.ui_flet.dashboard_announcement import dashboard_announcement_for_controller
from mkcards.ui_flet.views.dashboard_sections import DashboardThemeCtx, RouterPanelState, build_dashboard_announcement_banner, build_dashboard_hero, build_recent_activity_panel, build_router_info_panel, build_service_panels, build_winbox_panel
from mkcards.ui_flet.navigation import NAV_ITEMS
from mkcards.ui_flet.dialogs_netwatch_monitoring import build_netwatch_monitoring_page
from mkcards.ui_flet.netwatch_neighbor_entry import neighbor_monitoring_prefill
from mkcards.ui_flet.views.dashboard_sections.mikrotik_management import build_mikrotik_ip_bindings_page, build_mikrotik_management_hub, resolve_mikrotik_management_view
from mkcards.ui_flet.wallet_theme import WALLET_BG, WALLET_BLUE, WALLET_PRIMARY_DEEP, WALLET_BLUE_DARK, WALLET_DARK_BG, WALLET_DARK_BG_ALT, WALLET_DARK_SURFACE_HIGH, WALLET_ERROR_DARK, WALLET_ERROR_LIGHT, wallet_glow_shadow, wallet_soft_shadow, wallet_color_tokens, wallet_loading_state, readable_text_on, BORDER_RADIUS_MD, WALLET_READABLE_FONT_FAMILY
_LOG = logging.getLogger('mkcards')
_NEIGHBOR_PAGE_SIZE = 20
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController

def _preserve_dashboard_text_color(text = None):
    '''Keep explicit gradient-card text colors through theme normalization.'''
    text._mkcards_preserve_color = True
    return text


def _build_mobile_metric_value(value = None, *, text_align, split_pair):
    '''Render compact Latin-number values without RTL bidi reordering.'''
    if not value:
        value
    display_value = str('-')
    text_options = {
        'size': 11,
        'color': ft.Colors.WHITE,
        'weight': ft.FontWeight.W_800,
        'max_lines': 1,
        'overflow': ft.TextOverflow.ELLIPSIS,
        'rtl': False }
# WARNING: Decompyle incomplete


def _build_theme_ctx(ctrl = None):
    is_rtl = ctrl.page.rtl
    dark_theme = bool(ctrl.state.theme == 'dark')
    compact_view = ctrl.is_compact_view(920)
    narrow_view = ctrl.is_compact_view(560)
    desktop_lg_media = ctrl.is_large_desktop_view(1280)
    desktop_xl_media = ctrl.is_large_desktop_view(1540)
    tokens = wallet_color_tokens(is_dark = dark_theme)
    text_primary = tokens.text_primary
    text_secondary = tokens.text_secondary
    text_muted = tokens.text_secondary
    panel_bg = tokens.surface
    panel_bg_soft = tokens.surface_high
    router_panel_bg = tokens.background
    router_panel_card_bg = tokens.surface
    panel_border_color = tokens.border
    panel_shadow = wallet_soft_shadow(0.035 if dark_theme else 0.025, blur = 18, y = 5)
    panel_shadow_soft = wallet_soft_shadow(0.025 if dark_theme else 0.018, blur = 14, y = 3)
    tone_blue = WALLET_BLUE_DARK if dark_theme else WALLET_BLUE
    tone_primary = '#2DD4BF' if dark_theme else '#0F766E'
    tone_gold = '#FBBF24' if dark_theme else '#B7791F'
    tone_green = '#34D399' if dark_theme else '#047857'
    if narrow_view:
        pass
    elif compact_view:
        pass
    
    section_spacing = ctrl.adaptive_spacing(compact = 13, base = 15, large = 17, xlarge = 18)
    if narrow_view:
        pass
    elif compact_view:
        pass
    
    card_spacing = ctrl.adaptive_spacing(compact = 10, base = 12, large = 14)
    if narrow_view:
        pass
    elif compact_view:
        pass
    
    hero_padding = ctrl.adaptive_spacing(compact = 20, base = 22, large = 24, xlarge = 26)
    if narrow_view:
        pass
    elif compact_view:
        pass
    
    panel_padding = ctrl.adaptive_spacing(compact = 14, base = 16, large = 18, xlarge = 20)
# WARNING: Decompyle incomplete


def _hero_action_chip(ctx = None, *, label, icon, on_click, tone, emphasized, icon_color):
    pass
# WARNING: Decompyle incomplete


def _mobile_text(ctx = None, *, ar, en):
    if ctx.ctrl.state.lang == 'ar':
        return ar


def _dashboard_fmt_number(value = None):
    
    try:
        if not value:
            value
        return f'''{int(0):,}'''
    except Exception:
        if not value:
            value
        return 



def _dashboard_fmt_money(value = None):
    pass
# WARNING: Decompyle incomplete


def _dashboard_cached_accounting_summary(ctrl = None):
    if not ctrl.get_cached_accounting_snapshot(max_age_s = 60):
        ctrl.get_cached_accounting_snapshot(max_age_s = 60)
    snapshot = ctrl.peek_accounting_snapshot()
# WARNING: Decompyle incomplete


def _build_dashboard_stat_strip(ctx = None, *, snapshot, current_system_name):
    pass
# WARNING: Decompyle incomplete


def _build_mobile_wallet_card(ctx = None, *, router_state, on_refresh, on_neighbor_click, on_create_cloud, cloud_connected):
    pass
# WARNING: Decompyle incomplete


def _neighbor_column_keys(rows = None):
    pass
# WARNING: Decompyle incomplete


def _neighbor_column_label(ctx = None, key = None):
    english_labels = {
        'interface': 'Interface',
        'address': 'Address',
        'address4': 'IPv4 address',
        'address6': 'IPv6 address',
        'mac-address': 'MAC address',
        'identity': 'Identity',
        'platform': 'Platform',
        'version': 'Version',
        'board': 'Board',
        'uptime': 'Uptime',
        'age': 'Age',
        'discovered-by': 'Discovered by' }
    if ctx.ctrl.state.lang != 'ar':
        return english_labels.get(key, key.replace('-', ' ').title())
    arabic_labels = {
        'interface': None,
        'address': 'العنوان',
        'address4': 'عنوان IPv4',
        'address6': 'عنوان IPv6',
        'mac-address': 'عنوان MAC',
        'identity': 'الهوية',
        'platform': 'المنصة',
        'version': 'الإصدار',
        'board': 'اللوحة',
        'uptime': 'وقت التشغيل',
        'age': 'العمر',
        'discovered-by': 'اكتُشف بواسطة' }
    translated = arabic_labels.get(key)
    if translated:
        return f'''{translated}\n({key})'''


def _build_neighbor_pagination_footer(ctx = None, *, page_index, total_pages, total_count, on_page):
    '''Build the Neighbor table footer in the same style as card tables.'''
    pass
# WARNING: Decompyle incomplete


def _build_neighbor_panel(ctx = None, *, state, on_refresh, on_page, on_monitor, on_alias, aliases):
    pass
# WARNING: Decompyle incomplete


def _build_mobile_section_title(ctx = None, title = None):
    if ctx.is_rtl:
        return ft.Container(padding = ft.Padding.only(left = 2, right = 2, top = 1, bottom = 0), content = ft.Text(title, size = 17, color = ctx.text_primary, weight = ft.FontWeight.W_800, text_align = ft.TextAlign.RIGHT if ctx.is_rtl else ft.TextAlign.LEFT), alignment = ft.Alignment.CENTER_RIGHT)
    return None(padding = ft.Container, content = ft.Padding.only(left = 2, right = 2, top = 1, bottom = 0), alignment = ft.Text(title, size = 17, color = ctx.text_primary, weight = ft.FontWeight.W_800, text_align = ft.TextAlign.RIGHT if ctx.is_rtl else ft.TextAlign.LEFT).Alignment.CENTER_LEFT)


def _build_mobile_detail_header(ctx = None, *, title, on_back):
    pass
# WARNING: Decompyle incomplete


def _build_mobile_detail_loading_panel(ctx = None):
    """Small transition shell shared by the dashboard's mobile detail pages."""
    return ft.Container(height = 190, border_radius = 14, bgcolor = ctx.panel_bg, border = ft.Border.all(1, ctx.panel_border_color), alignment = ft.Alignment.CENTER, content = ft.Column(controls = [
        ft.ProgressRing(width = 30, height = 30, stroke_width = 3, color = ctx.tone_blue),
        ft.Text(ctx.ctrl.t('loading_data'), size = 12, weight = ft.FontWeight.W_700, color = ctx.text_secondary)], spacing = 10, tight = True, horizontal_alignment = ft.CrossAxisAlignment.CENTER))


def _build_monitoring_loading_panel(ctx = None):
    '''Render an animated full-page indicator before local card preparation.'''
    return ft.Container(key = 'netwatch_monitor_entry_loading', expand = True, bgcolor = wallet_color_tokens(is_dark = ctx.dark_theme).background, content = wallet_loading_state(title = ctx.ctrl.t('loading_data'), is_dark = ctx.dark_theme, icon = ft.Icons.NETWORK_CHECK, expand = True, outlined = False))


def _build_support_help_panel(ctx = None):
    pass
# WARNING: Decompyle incomplete


def _parse_purchase_copy_message(value = None):
    '''Split the server message into independently copyable labels and values.'''
    pass
# WARNING: Decompyle incomplete


def _build_purchase_copy_panel(ctx = None):
    pass
# WARNING: Decompyle incomplete


def _build_purchase_request_panel(ctx = None, *, mode):
    pass
# WARNING: Decompyle incomplete


def _build_purchase_invoices_panel(ctx = None):
    pass
# WARNING: Decompyle incomplete


def _build_about_app_panel(ctx = None):
    pass
# WARNING: Decompyle incomplete


def _build_dashboard_loading_view(ctx = None):
    hero = build_dashboard_hero(ctx, title = ctx.ctrl.t('app_title'), subtitle = '', selected_router_name = None, action_items = [], on_router_click = None)
    loading_card = ft.Container(padding = ctx.panel_padding, border_radius = 14 if ctx.compact_view else 16, bgcolor = ctx.panel_bg, border = ft.Border.all(1, ctx.panel_border_color), shadow = ctx.panel_shadow_soft, content = ft.Row(controls = [
        ft.ProgressRing(width = 24, height = 24, stroke_width = 3, color = ctx.tone_blue),
        ft.Text(ctx.ctrl.t('loading_data'), size = 12 if ctx.narrow_view else 13, color = ctx.text_secondary, weight = ft.FontWeight.W_600)], spacing = 10, vertical_alignment = ft.CrossAxisAlignment.CENTER))
    return ft.ListView(scroll = ft.ScrollMode.AUTO, expand = True, spacing = ctx.section_spacing, padding = ft.Padding.only(left = 0, right = 0, top = 2, bottom = 6), controls = [
        hero,
        loading_card])


def _build_dashboard_error_view(ctx = None, on_retry = None):
    pass
# WARNING: Decompyle incomplete


def _build_cloud_management_panel(ctx = None):
    pass
# WARNING: Decompyle incomplete


def _build_dashboard_loaded_view(ctrl = None):
    '''بناء لوحة المعلومات بملخص واضح وحالة راوتر ونشاط حديث.'''
    pass
# WARNING: Decompyle incomplete


def build_dashboard_view(ctrl = None):
    pass
# WARNING: Decompyle incomplete

