# Source Generated with Decompyle++
# File: hotspot_reports.pyc (Python 3.12)

from __future__ import annotations
from contextlib import suppress
from typing import TYPE_CHECKING
import flet as ft
from mkcards.domain.enums import AuthMode
from mkcards.ui_flet.views.hotspot_add_cards.panel import _Panel
from mkcards.ui_flet.views.hotspot_add_cards.recent_batches_table import _RecentBatchesTable
from mkcards.ui_flet.views.pagination_controls import build_pagination_row
from mkcards.ui_flet.wallet_theme import BORDER_RADIUS_MD, SPACING_LG, SPACING_MD, SPACING_SM, wallet_accent_blue, wallet_card_border, wallet_color_tokens, wallet_empty_state, wallet_soft_shadow
if TYPE_CHECKING:
    from mkcards.domain.entities import Batch, Plan, Router
    from mkcards.ui_flet.controller import AppController

def _load_hotspot_references(ctrl = None):
    routers = ctrl.get_cached_routers(max_age_s = 60)
# WARNING: Decompyle incomplete


def _load_hotspot_batches(ctrl = None, *, router_id):
    batches = ctrl.get_cached_batches(limit = 200, max_age_s = 30, router_id = router_id)
# WARNING: Decompyle incomplete


def _use_page_scroll_for_recent_batches(content = None):
    '''Keep the report page as the sole vertical scroll owner.

    The shared recent-batches component still builds every row and callback. This
    adapter only moves those same row controls from its inner ``ListView`` into
    an intrinsic-height ``Column`` so the surrounding report ``ListView`` can
    scroll the page as one surface.
    '''
    if not isinstance(content, ft.Column):
        return content
    content.expand = None
    for index, child in enumerate(list(content.controls)):
        if not isinstance(child, ft.ListView):
            if getattr(child, 'expand', None) is True:
                child.expand = False
            continue
        row_controls = list(child.controls)
        child.controls = []
        content.controls[index] = ft.Column(controls = row_controls, spacing = child.spacing, tight = True, expand = False, horizontal_alignment = ft.CrossAxisAlignment.STRETCH)
    return content


class _ReportsRecentBatchesTable(_RecentBatchesTable):
    pass
# WARNING: Decompyle incomplete


def _stat_card(ctrl = None, *, label, value, icon, accent, compact):
    dark = bool(ctrl.state.theme == 'dark')
    tokens = wallet_color_tokens(is_dark = dark)
    return ft.Container(padding = SPACING_SM if compact else SPACING_MD, border_radius = BORDER_RADIUS_MD, bgcolor = tokens.surface, border = wallet_card_border(is_dark = dark), shadow = None if compact else [
        wallet_soft_shadow(strength = 0.025, blur = 14, y = 3)], content = ft.Row(spacing = SPACING_SM, vertical_alignment = ft.CrossAxisAlignment.CENTER, controls = [
        ft.Container(width = 34 if compact else 40, height = 34 if compact else 40, border_radius = BORDER_RADIUS_MD, bgcolor = ft.Colors.with_opacity(0.14, accent), alignment = ft.Alignment.CENTER, content = ft.Icon(icon, size = 17 if compact else 20, color = accent)),
        ft.Column(expand = True, tight = True, spacing = 1, controls = [
            ft.Text(label, size = 12, weight = ft.FontWeight.W_500, color = tokens.text_secondary, max_lines = 1, overflow = ft.TextOverflow.ELLIPSIS),
            ft.Text(str(int(value)), size = 15 if compact else 18, weight = ft.FontWeight.W_700, color = tokens.text_primary, max_lines = 1, overflow = ft.TextOverflow.ELLIPSIS, rtl = False)])]))


def _plans_panel(ctrl = None, *, plans, batches, accent, compact):
    pass
# WARNING: Decompyle incomplete


def build_voucher_reports_view(ctrl = None):
    '''تقارير دفعات وباقات Hotspot من مصادر Hotspot المحلية فقط.'''
    compact = bool(ctrl.is_compact_view(920))
    narrow = bool(ctrl.is_compact_view(620))
    dark = bool(ctrl.state.theme == 'dark')
    accent = wallet_accent_blue(dark)
    tokens = wallet_color_tokens(is_dark = dark)
    (routers, plans, selected_router_id) = _load_hotspot_references(ctrl)
    if (routers or ctrl.is_routers_loading() or routers) and plans and ctrl.is_plans_loading():
        return ft.Container(expand = True, bgcolor = tokens.background, padding = SPACING_LG, alignment = ft.Alignment.CENTER, content = ft.Container(padding = SPACING_LG, border_radius = BORDER_RADIUS_MD, bgcolor = tokens.surface, border = wallet_card_border(is_dark = dark), content = ft.Column(tight = True, spacing = SPACING_SM, horizontal_alignment = ft.CrossAxisAlignment.CENTER, controls = [
            ft.ProgressRing(width = 34, height = 34, stroke_width = 3.5, color = accent),
            ft.Text(ctrl.t('loading_data'), color = tokens.text_secondary)])))
    all_batches = None(ctrl, router_id = selected_router_id)
# WARNING: Decompyle incomplete


def build_hotspot_reports_view(ctrl = None):
    return build_voucher_reports_view(ctrl)

__all__ = [
    'build_hotspot_reports_view']
