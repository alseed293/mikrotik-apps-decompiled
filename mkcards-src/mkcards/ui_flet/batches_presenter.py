# Source Generated with Decompyle++
# File: batches_presenter.pyc (Python 3.12)

'''Snapshot/presenter helpers for the batches view.'''
from __future__ import annotations
from dataclasses import dataclass
from typing import TYPE_CHECKING
from mkcards.domain.enums import AuthMode
if TYPE_CHECKING:
    from mkcards.domain.entities import Batch, Plan, Router
    from mkcards.ui_flet.controller import AppController
BatchesRefsSnapshot = <NODE:12>()
BatchesViewPresenter = <NODE:12>()

def build_batches_refs_snapshot(ctrl = None, *, defer_initial_load, limit):
    refs_waiting = False
    routers_failed = bool(ctrl.is_ui_list_failed_recent('routers'))
    plans_failed = bool(ctrl.is_ui_list_failed_recent('plans'))
    selected_router_id = ctrl.state.selected_router_id
    if not limit:
        limit
    if not selected_router_id:
        selected_router_id
    batches_failed = bool(ctrl.is_ui_list_failed_recent(f'''batches:{int(200)}:{'all'}'''))
    if not routers_failed:
        routers_failed
        if not plans_failed:
            plans_failed
    refs_failed = bool(batches_failed)
    routers = ctrl.peek_cached_routers()
    all_plans = ctrl.peek_cached_plans()
    batches = ctrl.peek_cached_batches(limit = limit, router_id = selected_router_id)
# WARNING: Decompyle incomplete


def build_batches_view_presenter(ctrl = None, *, refs_snapshot, allowed_plan_modes, is_usermanager_view):
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'BatchesRefsSnapshot',
    'BatchesViewPresenter',
    'build_batches_refs_snapshot',
    'build_batches_view_presenter']
