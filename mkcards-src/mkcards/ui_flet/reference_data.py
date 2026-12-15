# Source Generated with Decompyle++
# File: reference_data.pyc (Python 3.12)

'''مساعدات موحّدة لجلب قوائم الواجهة من الكاش أو الخلفية.'''
from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from mkcards.domain.entities import Batch, Plan, Router
    from mkcards.ui_flet.controller import AppController

def get_ui_routers(ctrl = None, *, max_age_s, prefer_live_on_miss):
    cached = ctrl.get_cached_routers(max_age_s = max_age_s)
# WARNING: Decompyle incomplete


def get_ui_batches(ctrl = None, *, limit, router_id, max_age_s, prefer_live_on_miss):
    cached = ctrl.get_cached_batches(limit = limit, max_age_s = max_age_s, router_id = router_id)
# WARNING: Decompyle incomplete


def get_ui_plans(ctrl = None, *, router_id, max_age_s, prefer_live_on_miss):
    cached = ctrl.get_cached_plans(max_age_s = max_age_s)
# WARNING: Decompyle incomplete

