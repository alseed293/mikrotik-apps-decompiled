# Source Generated with Decompyle++
# File: hotspot_accounting.pyc (Python 3.12)

'''Independent local financial overview for Hotspot cards.'''
from __future__ import annotations
import asyncio
import csv
import shutil
from contextlib import suppress
from dataclasses import dataclass, replace
from datetime import datetime
from pathlib import Path
from typing import TYPE_CHECKING
import flet as ft
from sqlalchemy import select
from mkcards.domain.enums import AuthMode
from mkcards.infra.storage.models import BatchORM, PlanORM, SyncedHotspotMetaORM, SyncedHotspotUserORM, VoucherORM
from mkcards.infra.storage.uow import SqlAlchemyUnitOfWork
from mkcards.ui_flet.page_update_batch import update_controls_batched
from mkcards.ui_flet.views.accounting import _require_accounting_feature, _stat_card, _theme_ctx
from mkcards.ui_flet.wallet_theme import BORDER_RADIUS_MD, WALLET_READABLE_FONT_FAMILY, WALLET_BG, WALLET_BG_ALT, WALLET_SURFACE, readable_text_on, wallet_color_tokens, wallet_dark_page_gradient, wallet_empty_state
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController
_STRATEGY_GENERATION = 'generation'
_STRATEGY_FIRST_USE = 'first_use'
HotspotAccountingRow = <NODE:12>()
HotspotAccountingLine = <NODE:12>()
HotspotAccountingSnapshot = <NODE:12>()

def _money(value = dataclass(frozen = True)):
    pass
# WARNING: Decompyle incomplete


def _commission_total(plan = None, *, cards, sales):
    pass
# WARNING: Decompyle incomplete


def _empty_snapshot(*, router_id, strategy):
    return HotspotAccountingSnapshot(router_id = router_id, strategy = strategy, lines = (), rows = (), plan_options = { }, last_sync_at = None, total_cards = 0, used_cards = 0, unused_cards = 0, expired_cards = 0, estimated_sales = 0, inventory_value = 0, estimated_profit = 0, unpriced_plans = 0)


def load_hotspot_accounting_snapshot(ctrl = None, *, strategy):
    '''Read Hotspot plans/cards only; no User Manager table or snapshot is used.'''
    if not strategy:
        strategy
    normalized_strategy = str(getattr(ctrl.state, 'hotspot_accounting_strategy', _STRATEGY_FIRST_USE)).strip().lower()
    if normalized_strategy not in {
        _STRATEGY_GENERATION,
        _STRATEGY_FIRST_USE}:
        normalized_strategy = _STRATEGY_FIRST_USE
# WARNING: Decompyle incomplete


def _group_hotspot_accounting_lines(lines = None):
    grouped = { }
    for line in lines:
        grouped.setdefault(int(line.plan_id), []).append(line)
    rows = []
    for plan_id, plan_lines in grouped.items():
        cards = len(plan_lines)
        used = (lambda .0: pass# WARNING: Decompyle incomplete
)(plan_lines())
        expired = (lambda .0: pass# WARNING: Decompyle incomplete
)(plan_lines())
        estimated_sales = (lambda .0: pass# WARNING: Decompyle incomplete
)(plan_lines())
        sum((lambda .0: pass# WARNING: Decompyle incomplete
)(plan_lines())(plan_id = plan_lines[0].sale_price, plan_name = estimated_sales, cards = None, used = sum, unused = (lambda .0: pass# WARNING: Decompyle incomplete
)(plan_lines()), expired = None, recognized = sum, used_bytes = (lambda .0: pass# WARNING: Decompyle incomplete
)(plan_lines()), sale_price = None, estimated_sales = sum, inventory_value = (lambda .0: pass# WARNING: Decompyle incomplete
)(plan_lines()), commission_total = None, estimated_profit = all, priced = (lambda .0: pass# WARNING: Decompyle incomplete
)(plan_lines())))
    rows.sort(key = (lambda row: (-(row.estimated_profit), row.plan_name.casefold())))
    return rows


def _parse_filter_datetime(value = None, *, end):
    if not value:
        value
    text = str('').strip()
    if not text:
        return None
# WARNING: Decompyle incomplete


def _filtered_hotspot_accounting_lines(snapshot = None, *, plan_filter, date_from, date_to, status):
    if not plan_filter:
        plan_filter
    plan_key = str('all').strip()
    start = _parse_filter_datetime(date_from)
    end = _parse_filter_datetime(date_to, end = True)
    if not status:
        status
    status_key = str('').strip().lower()
    lines = []
# WARNING: Decompyle incomplete


def _sort_hotspot_accounting_rows(rows = None, *, field, descending):
    pass
# WARNING: Decompyle incomplete


def _fmt_money(value = None):
    return f'''{float(value):,.2f}'''


def _metric_card(ctrl = None, *, label, value, icon, tone, value_color):
    card = _stat_card(_theme_ctx(ctrl), label, value, icon, tone = tone, value_color = value_color)
    card.col = {
        'xs': 6,
        'sm': 6,
        'md': 4,
        'xl': 2 }
    card.tooltip = label
    return card


def build_hotspot_accounting_view(ctrl = None, *, snapshot):
    '''Build a Hotspot-only financial overview using local Hotspot data.'''
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'HotspotAccountingRow',
    'HotspotAccountingLine',
    'HotspotAccountingSnapshot',
    'build_hotspot_accounting_view',
    'load_hotspot_accounting_snapshot']
