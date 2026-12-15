# Source Generated with Decompyle++
# File: usermanager_reports.pyc (Python 3.12)

from __future__ import annotations
from contextlib import suppress
from collections.abc import Callable
from typing import TYPE_CHECKING
import flet as ft
from mkcards.domain.enums import AuthMode
from mkcards.ui_flet.views.hotspot_add_cards.panel import _Panel
from mkcards.ui_flet.views.pagination_controls import build_pagination_row
from mkcards.ui_flet.views.usermanager_add_cards.recent_batches_table import _RecentBatchesTable
from mkcards.ui_flet.wallet_theme import BORDER_RADIUS_MD, WALLET_BG, WALLET_BG_ALT, wallet_accent_blue
if TYPE_CHECKING:
    from mkcards.domain.entities import Batch, Plan, Router
    from mkcards.ui_flet.controller import AppController

def _selected_router_id(ctrl = None, routers = None):
    pass
# WARNING: Decompyle incomplete


def _load_references(ctrl = None, *, auth_mode):
    routers = ctrl.get_cached_routers(max_age_s = 60)
# WARNING: Decompyle incomplete


def _load_batches(ctrl = None, *, router_id, limit):
    batches = ctrl.get_cached_batches(limit = limit, max_age_s = 30, router_id = router_id)
# WARNING: Decompyle incomplete


def _plan_row(ctrl = None, *, plan, batch_count, card_count, accent, is_rtl, on_plan_open):
    pass
# WARNING: Decompyle incomplete


def _build_plans_panel(ctrl = None, *, plans, batches, accent, compact, page_attr, on_plan_open):
    pass
# WARNING: Decompyle incomplete


def _loading_view(ctrl = None, *, accent):
    return ft.Container(expand = True, alignment = ft.Alignment.CENTER, content = ft.Column(tight = True, spacing = 10, horizontal_alignment = ft.CrossAxisAlignment.CENTER, controls = [
        ft.ProgressRing(width = 34, height = 34, stroke_width = 3.5, color = accent),
        ft.Text(ctrl.t('loading_data'), color = ft.Colors.ON_SURFACE_VARIANT)]))


def build_voucher_reports_view(ctrl = None, *, auth_mode, plans_page_attr, recent_batches_table_type, open_manage_plans):
    '''Shared Hotspot/User Manager report layout with mode-specific data.'''
    pass
# WARNING: Decompyle incomplete


def build_usermanager_reports_view(ctrl = None):
    '''User Manager batch reports: recent batches and plan totals.'''
    pass
# WARNING: Decompyle incomplete

