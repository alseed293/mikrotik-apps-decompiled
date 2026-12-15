# Source Generated with Decompyle++
# File: 6205c00e6427479daf41c9d4.pyc (Python 3.12)

from __future__ import annotations
import asyncio
import logging
from contextlib import suppress
from typing import TYPE_CHECKING
import flet as ft
from mkcards.domain.enums import AuthMode
from mkcards.ui_flet.views.pagination_controls import build_pagination_row
from mkcards.ui_flet.wallet_theme import wallet_color_tokens, wallet_empty_state
if TYPE_CHECKING:
    from mkcards.domain.entities import Plan
    from mkcards.ui_flet.controller import AppController

class _RecentBatchesTable:
    '''جدول آخر الدفعات الخاصة بباقات الهوتسبوت (يسار أعلى الشاشة).'''
    
    def __init__(self = None, ctrl = None, *, plans, header_bg, limit, router_id, source):
        self.ctrl = ctrl
        self.plans = plans
        self.header_bg = header_bg
        self.limit = max(1, int(limit)) if isinstance(limit, int) else 25
    # WARNING: Decompyle incomplete

    
    def build(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def _build_content(self = None, *, refresh_table):
        pass
    # WARNING: Decompyle incomplete

    _contains_batch_id = (lambda batches = None, batch_id = None: pass# WARNING: Decompyle incomplete
)()
    
    def schedule_refresh_until_batch_visible(self = None, *, batch_id, reason):
        pass
    # WARNING: Decompyle incomplete

    
    def _schedule_loading_settle(self = None, *, fetch_limit, refresh_table):
        pass
    # WARNING: Decompyle incomplete

    
    def _pagination(self = None, *, page_attr, page_index, total_pages, refresh_table):
        pass
    # WARNING: Decompyle incomplete

    
    def _table_cells(self = None, *, plan_text, date_text, count_text, batch_text, header, status_text):
        if self.ctrl.page.rtl:
            ordered = [
                ('plan', plan_text),
                ('date', date_text),
                ('count', count_text),
                ('batch', batch_text)]
        else:
            ordered = [
                ('batch', batch_text),
                ('count', count_text),
                ('date', date_text),
                ('plan', plan_text)]
    # WARNING: Decompyle incomplete

    
    def _select_batch(self = None, batch = None):
        self.ctrl.state.selected_batch_id = batch.id
        self.ctrl.state.selected_router_id = batch.router_id
        self.ctrl.state.selected_plan_id = batch.plan_id
        self.ctrl.state.batches_tab = 'card_batches'
        self.ctrl.state.batches_page_index = 1
        self.ctrl.state.hotspot_tab = 'manage_cards'
        self.ctrl.state.nav_index = 2
        suppress(Exception)
        if not getattr(self.ctrl, '_batches_nav_token', 0):
            getattr(self.ctrl, '_batches_nav_token', 0)
        self.ctrl._batches_nav_token = int(0) + 1
        None(None, None)
        self.ctrl.rebuild()
        return None
        with None:
            if not None:
                pass
        continue


