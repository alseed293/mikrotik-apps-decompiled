# Source Generated with Decompyle++
# File: 12c9e1ab6f8fc9e3a700fbed.pyc (Python 3.12)

'''
حالة استخدام: إنشاء ملف PDF لدفعة معينة.

- يتأكد من وجود الراوتر/الباقة/الدفعة.
- يجلب الـ vouchers الخاصة بالدفعة.
- يستدعي `Renderer` لإنشاء ملف PDF وإرجاع مساره.
'''
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
from mkcards.domain.entities import Batch, Plan, Router
from mkcards.ports.renderer import Renderer
from mkcards.ports.repositories import BatchRepository, PlanRepository, RouterRepository, VoucherRepository
RenderBatchPdfRequest = <NODE:12>()

def _normalize_router_uid(value = None):
    if not value:
        value
    text = str('').strip().lower()
    if not text:
        text


def _plan_matches_router(plan = None, router = None):
    plan_router_uid = _normalize_router_uid(getattr(plan, 'router_uid', None))
    router_uid = _normalize_router_uid(getattr(router, 'router_uid', None))
    if plan_router_uid and router_uid:
        return plan_router_uid == router_uid
# WARNING: Decompyle incomplete


def _batch_matches_router(batch = None, router = None):
    batch_router_uid = _normalize_router_uid(getattr(batch, 'router_uid', None))
    router_uid = _normalize_router_uid(getattr(router, 'router_uid', None))
    if batch_router_uid and router_uid:
        return batch_router_uid == router_uid
# WARNING: Decompyle incomplete


class RenderBatchPdf:
    '''منسّق توليد PDF باستخدام Renderer + مخازن البيانات.'''
    
    def __init__(self = None, *, routers, plans, batches, vouchers, renderer):
        self._routers = routers
        self._plans = plans
        self._batches = batches
        self._vouchers = vouchers
        self._renderer = renderer

    
    def handle(self = None, req = None):
        '''تنفيذ عملية توليد PDF وإرجاع المسار النهائي.'''
        router = self._require_router(req.router_id)
        plan = self._require_plan(req.plan_id)
        batch = self._require_batch(req.batch_id)
        if not _plan_matches_router(plan, router):
            raise ValueError('err_plan_router_mismatch')
        if _batch_matches_router(batch, router) or int(batch.plan_id) != int(req.plan_id):
            raise ValueError('err_batch_context_mismatch')
        vouchers = self._vouchers.list_by_batch(req.batch_id)
        return self._renderer.render_batch_pdf(router = router, plan = plan, batch = batch, vouchers = vouchers, output_path = req.output_path)

    
    def _require_router(self = None, router_id = None):
        '''جلب الراوتر أو رفع خطأ إذا لم يوجد.'''
        router = self._routers.get(router_id)
        if not router:
            raise ValueError('Router not found')
        return router

    
    def _require_plan(self = None, plan_id = None):
        '''جلب الباقة أو رفع خطأ إذا لم توجد.'''
        plan = self._plans.get(plan_id)
        if not plan:
            raise ValueError('Plan not found')
        return plan

    
    def _require_batch(self = None, batch_id = None):
        '''جلب الدفعة أو رفع خطأ إذا لم توجد.'''
        batch = self._batches.get(batch_id)
        if not batch:
            raise ValueError('Batch not found')
        return batch


