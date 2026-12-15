# Source Generated with Decompyle++
# File: accounting.pyc (Python 3.12)

'''mkcards.ui_flet.views.accounting

صفحة الحسابات المالية (Accounting).

هذه الصفحة مبنية على سجل محلي دائم (Ledger) يتم تحديثه عند المزامنة:
- um_cards_ledger (لحفظ المبيعات/الكروت المنتهية بدون تكرار)
- synced_um_sessions (يُستخدم لعرض وقت آخر مزامنة فقط)

الفكرة:
- تجميع كروت User Manager حسب (Customer + Profile) من الـ Ledger
- ربط كل مجموعة بباقات البرنامج (Plans) لقراءة الأسعار/العمولة
- إظهار ملخص مالي + جدول + تصدير CSV + زر مزامنة

ملاحظات تصميم:
- عرض البيانات يكون حسب الراوتر المحدد لتجنب خلط الحسابات بين الراوترات.
- أضيفت فلترة بالتاريخ (حسب first_synced_at) وبالباقة.
'''
from __future__ import annotations
import asyncio
import csv
from contextlib import suppress
from dataclasses import dataclass
from datetime import datetime
import logging
from pathlib import Path
from typing import TYPE_CHECKING, Awaitable, Callable
import flet as ft
from mkcards.infra.access_policy import PolicyDenied, PolicyUnavailable, QuotaExceeded
from mkcards.infra.text_encoding import decode_legacy_text
from mkcards.ui_flet.button_loading import run_with_button_loading
from mkcards.ui_flet.page_update_batch import update_controls_batched
from mkcards.ui_flet.wallet_theme import WALLET_BG, WALLET_BG_ALT, WALLET_BLUE, WALLET_BLUE_DARK, WALLET_DARK_BG, WALLET_DARK_BG_ALT, WALLET_DARK_BORDER, WALLET_DARK_SURFACE, WALLET_DARK_SURFACE_HIGH, WALLET_DARK_SURFACE_SOFT, WALLET_DARK_TEXT_PRIMARY, WALLET_DARK_TEXT_SECONDARY, WALLET_SURFACE, WALLET_SURFACE_SOFT, readable_text_on, wallet_accent_blue, wallet_dark_page_gradient, wallet_empty_state, wallet_glow_shadow, wallet_soft_shadow, wallet_color_tokens, BORDER_RADIUS_MD
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController
    from mkcards.ui_flet.accounting_snapshot import AccountingLine
_LOGGED_ONCE = False
_LOG = logging.getLogger('mkcards')
_ACCOUNTING_FEATURE = 'accounting.manage'

def _require_accounting_feature(ctrl = None, *, present):
    '''Admit accounting, optionally presenting an ordinary policy denial.'''
    authorize = getattr(ctrl, '_require_business_feature_authorization', None)
    if not callable(authorize):
        raise RuntimeError('business feature authorization helper is unavailable')
    
    try:
        authorize(feature = _ACCOUNTING_FEATURE)
        return True
    except (PolicyDenied, QuotaExceeded, PolicyUnavailable):
        ex = None
        if not present:
            raise 
        presenter = getattr(ctrl, 'present_business_policy_error', None)
        if not callable(presenter):
            raise RuntimeError('business policy presenter is unavailable'), ex
        presenter(ex)
        ex = None
        del ex
        return False
        ex = None
        del ex



def _decode_sale_point_text(value = None):
    decoded = decode_legacy_text(value)
# WARNING: Decompyle incomplete


def _refresh_accounting_view_host(ctrl = None):
    '''Refresh only the mounted accounting host, with a safe legacy fallback.'''
    refresh_cb = getattr(ctrl, '_accounting_refresh', None)
    if callable(refresh_cb):
        
        try:
            if refresh_cb() is not False:
                return None
            ctrl.rebuild()
            return None
        except Exception:
            continue


_ThemeCtx = <NODE:12>()
_DisplayRow = <NODE:12>()
_DeviceReportRow = <NODE:12>()
_Totals = <NODE:12>()
_CardInventoryTotals = <NODE:12>()

def _parse_date_yyyy_mm_dd(value = dataclass(frozen = True), *, default_end):
    '''Parse current date-time filters while accepting legacy date-only state.'''
    if not value:
        value
    text = str('').strip()
    if not text:
        return None
    suppress(Exception)
    parsed = datetime.fromisoformat(text.replace('T', ' '))
    if len(text) <= 10 and default_end:
        None(None, None)
        return 
    None(None, None)
    return 
    with None:
        if not None, None.replace(microsecond = 0):
            pass


def _format_accounting_datetime(value = None):
    pass
# WARNING: Decompyle incomplete


def _format_accounting_datetime_display(value = None):
    pass
# WARNING: Decompyle incomplete


def _accounting_filter_datetime_range(date_from_value = None, date_to_value = None):
    '''Resolve a same-day zero/reversed range as the complete calendar day.'''
    if not date_from_value:
        date_from_value
    date_from = _parse_date_yyyy_mm_dd(str('').strip())
    if not date_to_value:
        date_to_value
    date_to = _parse_date_yyyy_mm_dd(str('').strip(), default_end = True)
# WARNING: Decompyle incomplete


def _fmt_money(v = None):
    pass
# WARNING: Decompyle incomplete


def _fmt_accounting_bytes(ctrl = None, value = None):
    if not getattr(ctrl.state, 'lang', ''):
        getattr(ctrl.state, 'lang', '')
# WARNING: Decompyle incomplete


def _theme_ctx(ctrl = None):
    is_rtl = bool(ctrl.page.rtl)
    dark_theme = bool(ctrl.state.theme == 'dark')
    compact_view = bool(ctrl.is_compact_view(920))
    narrow_view = bool(ctrl.is_compact_view(620))
    tokens = wallet_color_tokens(is_dark = dark_theme)
    accent = tokens.primary
    accent_soft = ft.Colors.with_opacity(0.18 if dark_theme else 0.12, accent)
    outline_color = tokens.border
    text_primary = tokens.text_primary
    text_secondary = tokens.text_secondary
    text_muted = tokens.text_secondary
    page_bg = tokens.background
    surface_low = tokens.surface
    surface_high = tokens.surface_high
    surface_soft = tokens.background
    card_shadow = wallet_soft_shadow(0.025, blur = 16, y = 4)
    return _ThemeCtx(is_rtl = is_rtl, dark_theme = dark_theme, accent = accent, accent_soft = accent_soft, outline_color = outline_color, text_primary = text_primary, text_secondary = text_secondary, text_muted = text_muted, page_bg = page_bg, surface_low = surface_low, surface_high = surface_high, surface_soft = surface_soft, card_shadow = card_shadow, compact_view = compact_view, narrow_view = narrow_view)


def _no_routers_view(theme = None, ctrl = None):
    return ft.Column(expand = True, spacing = 10, controls = [
        ft.Text(ctrl.t('nav_accounting'), size = 18, weight = ft.FontWeight.W_800, color = theme.text_primary),
        ft.Container(padding = 14, border_radius = 8, bgcolor = theme.surface_low, border = ft.Border.all(1, theme.outline_color), shadow = theme.card_shadow, content = ft.Text(ctrl.t('routers_empty'), color = theme.text_muted))])


def _loading_view(theme = None, ctrl = None):
    pass
# WARNING: Decompyle incomplete


def _load_failed_view(theme = None, ctrl = None):
    pass
# WARNING: Decompyle incomplete


def _apply_plan_filter(ctrl = None, lines = None, *, plan_options):
    options_map = dict(plan_options)
    if not ctrl.state.accounting_plan_filter:
        ctrl.state.accounting_plan_filter
    selected_key = str('all').strip().lower()
    if selected_key != 'all' and selected_key not in options_map:
        selected_key = 'all'
        ctrl.state.accounting_plan_filter = 'all'
    if selected_key == 'all':
        return (list(lines), options_map, 'all')
# WARNING: Decompyle incomplete


def _apply_device_filter(ctrl = None, lines = None, *, device_options):
    options_map = dict(device_options)
    if not getattr(ctrl.state, 'accounting_device_filter', 'all'):
        getattr(ctrl.state, 'accounting_device_filter', 'all')
    selected_key = str('all').strip()
    if selected_key != 'all' and selected_key not in options_map:
        selected_key = 'all'
        ctrl.state.accounting_device_filter = 'all'
        ctrl.state.accounting_device_filter_draft = 'all'
    if selected_key == 'all':
        return (list(lines), options_map, 'all')
# WARNING: Decompyle incomplete


def _apply_sale_point_filter(ctrl = None, lines = None, *, sale_point_options):
    options_map = { }
    for key, label in sale_point_options.items():
        decoded_key = _decode_sale_point_text(key)
        if not _decode_sale_point_text(label):
            _decode_sale_point_text(label)
        decoded_label = decoded_key
        if not decoded_key:
            continue
        if not decoded_key not in options_map:
            continue
        options_map[decoded_key] = decoded_label
    if not getattr(ctrl.state, 'accounting_sale_point_filter', 'all'):
        getattr(ctrl.state, 'accounting_sale_point_filter', 'all')
    selected_key = _decode_sale_point_text('all')
    if selected_key != 'all' and selected_key not in options_map:
        selected_key = 'all'
        ctrl.state.accounting_sale_point_filter = 'all'
    elif not getattr(ctrl.state, 'accounting_sale_point_filter', 'all'):
        getattr(ctrl.state, 'accounting_sale_point_filter', 'all')
    if selected_key != str('all').strip():
        ctrl.state.accounting_sale_point_filter = selected_key
    if selected_key == 'all':
        return (list(lines), options_map, 'all')
# WARNING: Decompyle incomplete


def _sale_point_options_with_saved_points(ctrl = None, sale_point_options = None):
    '''Include saved User Manager points even before they have accounting rows.'''
    pass
# WARNING: Decompyle incomplete


def _filter_lines_by_date(ctrl = None, lines = None):
    if not ctrl.state.accounting_date_from:
        ctrl.state.accounting_date_from
    if not ctrl.state.accounting_date_to:
        ctrl.state.accounting_date_to
    (date_from, date_to) = _accounting_filter_datetime_range(str('').strip(), str('').strip())
# WARNING: Decompyle incomplete


def _filter_lines_by_status(ctrl = None, lines = None):
    if not getattr(ctrl.state, 'accounting_status', 'started'):
        getattr(ctrl.state, 'accounting_status', 'started')
    status = str('started').strip().lower()
    if status not in frozenset({'unused', 'expired', 'started'}):
        status = 'started'
        ctrl.state.accounting_status = 'started'
# WARNING: Decompyle incomplete


def _group_rows(ctrl = None, lines = None, *, group_by):
    pass
# WARNING: Decompyle incomplete


def _sort_rows(ctrl = None, rows = None):
    pass
# WARNING: Decompyle incomplete


def _totals(rows = None):
    return None(total_cards = sum, total_active = (lambda .0: pass# WARNING: Decompyle incomplete
)(rows()), total_expired = None, total_used_bytes = sum, total_sale = (lambda .0: pass# WARNING: Decompyle incomplete
)(rows()), total_paid = None, total_balance = sum, total_template = (lambda .0: pass# WARNING: Decompyle incomplete
)(rows()), total_commission = None, total_profit = sum, priced_groups = (lambda .0: pass# WARNING: Decompyle incomplete
)(rows()))


def _device_report_rows(ctrl = None, lines = None, *, device_options):
    pass
# WARNING: Decompyle incomplete


def _sort_device_report_rows_by_profit(rows = None, *, descending):
    '''Sort PDF device rows by profit with a deterministic device tie-breaker.'''
    return sorted(rows, key = (lambda row: if not row.profit_total:
row.profit_totalif not row.device:
row.device(float(0), str('').lower())), reverse = bool(descending))


def _card_inventory_totals(lines = None):
    '''Count unique UM cards across status-expanded accounting lines.'''
    total_active = 0
    total_expired = 0
    for line in lines:
        if not getattr(line, 'status', ''):
            getattr(line, 'status', '')
        status = str('').strip().lower()
        if status == 'expired':
            if not line.expired:
                line.expired
                if not line.cards:
                    line.cards
            total_expired += max(0, int(0))
            continue
        if not status in frozenset({'unused', 'started'}):
            continue
        if not line.active:
            line.active
        total_active += max(0, int(0))
    return _CardInventoryTotals(total_cards = total_active + total_expired, total_active = total_active, total_expired = total_expired)


def _table_width(ctrl = None, *, min_w, max_w, padding):
    adaptive = getattr(ctrl, 'adaptive_table_width', None)
    if callable(adaptive):
        compact_min = min(int(min_w), 1120)
        base_min = max(compact_min, min(int(min_w), 1280))
        large_min = max(base_min, int(min_w))
        return int(adaptive(compact_min = compact_min, base_min = base_min, large_min = large_min, max_width = int(max_w), margin = int(padding)))
    if not getattr(ctrl, 'viewport_width', (lambda : 0))():
        getattr(ctrl, 'viewport_width', (lambda : 0))()
    page_w = None(0)
    if page_w <= 0:
        if not getattr(ctrl.page, 'window_width', None):
            getattr(ctrl.page, 'window_width', None)
            if not getattr(ctrl.page, 'width', 0):
                getattr(ctrl.page, 'width', 0)
        page_w = int(0)
    if page_w <= 0:
        return max_w
    return None(min_w, min(max_w, page_w - padding))


def _stat_card(theme = None, label = None, value = None, icon = None, *, tone, value_color):
    if not tone:
        tone
    accent = theme.accent
    compact = bool(theme.compact_view)
    narrow = bool(theme.narrow_view)
    icon_chip = ft.Container(width = 30 if compact else 34, height = 30 if compact else 34, border_radius = 9 if compact else 10, bgcolor = ft.Colors.with_opacity(0.1, accent), alignment = ft.Alignment.CENTER, content = ft.Icon(icon, size = 15 if compact else 16, color = accent))
    if not value_color:
        value_color
    value_text = ft.Text(value, size = 15 if compact else 17, weight = ft.FontWeight.W_700, color = theme.text_primary, max_lines = 2, overflow = ft.TextOverflow.ELLIPSIS)
    value_text.rtl = False
    if value_color:
        value_text.color = value_color
    if narrow:
        pass
    elif compact:
        pass
    
    return theme.surface_low(padding = ft.Border.all(1, theme.outline_color), border_radius = None if theme.narrow_view else theme.card_shadow, bgcolor = None, border = ft.Row, shadow = [
        icon_chip,
        ft.Column(controls = [
            ft.Text(label, size = 12, color = theme.text_muted, max_lines = 2, overflow = ft.TextOverflow.ELLIPSIS),
            value_text], tight = True, spacing = 2, expand = True)], content = 8(controls = 9, spacing = 10, vertical_alignment = ft.CrossAxisAlignment.CENTER))


def _render_accounting_devices_pdf(ctrl = None, theme = None, *, path, rows, router_name, generated_at, filter_summary, profit_sort_desc):
    pass
# WARNING: Decompyle incomplete


def _filters_panel(ctrl = None, theme = None, *, plan_options, selected_plan_key, device_options, selected_device_key, sale_point_options, selected_sale_point_key, on_export_devices_pdf):
    pass
# WARNING: Decompyle incomplete


def _table(ctrl = None, theme = None, *, rows, totals, on_sync):
    pass
# WARNING: Decompyle incomplete


def _build_accounting_loaded_view(ctrl = None):
    pass
# WARNING: Decompyle incomplete


def build_accounting_view(ctrl = None):
    pass
# WARNING: Decompyle incomplete

