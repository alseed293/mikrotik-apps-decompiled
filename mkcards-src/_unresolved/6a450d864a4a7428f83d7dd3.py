# Source Generated with Decompyle++
# File: 6a450d864a4a7428f83d7dd3.pyc (Python 3.12)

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
    '''جدول آخر الدفعات الخاصة بباقات اليوزرمنجر (يسار أعلى الشاشة).'''
    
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
    
    def _current_plans(self = None, router_id = None):
        plans = dict(self.plans)
        if not self.ctrl.peek_cached_plans():
            self.ctrl.peek_cached_plans()
        cached_plans = []
    # WARNING: Decompyle incomplete

    
    def schedule_refresh_until_batch_visible(self = None, *, batch_id, reason):
        '''Refresh the table after a just-created batch lands in the async batches cache.'''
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
        logging.getLogger('mkcards').info('um_recent_batches select batch_id=%s router_id=%s plan_id=%s source=%s nav=%s tab=%s', getattr(batch, 'id', None), getattr(batch, 'router_id', None), getattr(batch, 'plan_id', None), self.source, getattr(self.ctrl.state, 'nav_index', None), getattr(self.ctrl.state, 'usermanager_tab', None))
        self.ctrl.state.selected_batch_id = batch.id
        self.ctrl.state.selected_router_id = batch.router_id
        self.ctrl.state.usermanager_selected_plan_id = batch.plan_id
        self.ctrl.state.selected_plan_id = batch.plan_id
        plan = self.plans.get(batch.plan_id)
    # WARNING: Decompyle incomplete


