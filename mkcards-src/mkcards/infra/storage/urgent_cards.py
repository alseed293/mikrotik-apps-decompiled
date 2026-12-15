# Source Generated with Decompyle++
# File: urgent_cards.pyc (Python 3.12)

'''Local persistence and atomic inventory selection for urgent cards.

This module never contacts RouterOS or the customer API.  Urgent inventory is
derived from the current local batch/voucher rows, so Manage Cards mutations
remain the single source of truth for credentials, plans and availability.
'''
from __future__ import annotations
from collections.abc import Iterable
from dataclasses import dataclass, field
from datetime import datetime, timezone
from sqlalchemy import and_, case, func, or_, select, text
from sqlalchemy.exc import IntegrityError
from mkcards.domain.enums import AuthMode, VoucherStatus
from mkcards.infra.storage.db import Database
from mkcards.infra.storage.models import BatchORM, PlanORM, RouterORM, UrgentBatchORM, UrgentCardSaleORM, VoucherORM
from mkcards.security.crypto import is_sealed_value, open_sealed_text
_DISPENSABLE_STATUSES = (VoucherStatus.PROVISIONED.value, VoucherStatus.PRINTED.value)
_SUPPORTED_AUTH_MODES = (AuthMode.HOTSPOT_LOCAL.value, AuthMode.RADIUS_USERMANAGER.value)
_VOUCHER_PASSWORD_PURPOSE = 'db/voucher/password'
_VOUCHER_PASSWORD_AAD = 'vouchers.password'
_VOUCHER_PASSWORD_UNREADABLE = '[unreadable]'

class UrgentCardsError(RuntimeError):
    '''Base error for local urgent-card operations.'''
    pass


class UrgentBatchNotFoundError(UrgentCardsError):
    '''The requested batch is absent or outside the requested system.'''
    pass


class UrgentCardsOutOfStockError(UrgentCardsError):
    '''No unsold, dispensable voucher remains for the selected plan.'''
    pass

UrgentBatchInventory = <NODE:12>()
UrgentPlanInventory = <NODE:12>()
UrgentNetworkInventory = <NODE:12>()
DispensedUrgentCard = <NODE:12>()

def _utcnow_naive():
    return datetime.now(timezone.utc).replace(tzinfo = None)


def _auth_mode(value = None):
    
    try:
        if not value:
            value
        return AuthMode(str(''))
    except ValueError:
        exc = None
        raise UrgentBatchNotFoundError('urgent_cards_invalid_auth_mode'), exc
        exc = None
        del exc



def _system_auth_mode(system = None):
    if not system:
        system
    normalized = str('').strip().lower()
    if normalized == 'hotspot':
        return AuthMode.HOTSPOT_LOCAL
    if None == 'usermanager':
        return AuthMode.RADIUS_USERMANAGER
    raise None('urgent_cards_invalid_system')


def _system_auth_modes(system = None):
    pass
# WARNING: Decompyle incomplete


def _active_voucher_condition():
    return and_(VoucherORM.id.is_not(None), VoucherORM.archived.is_(False), VoucherORM.present.is_(True))


def _inventory_total_expr():
    return func.sum(case((or_(UrgentCardSaleORM.voucher_id.is_not(None), _active_voucher_condition()), 1), else_ = 0))


def _sold_count_expr():
    return func.sum(case((UrgentCardSaleORM.voucher_id.is_not(None), 1), else_ = 0))


def _available_count_expr():
    return func.sum(case((and_(_active_voucher_condition(), UrgentCardSaleORM.voucher_id.is_(None), VoucherORM.status.in_(_DISPENSABLE_STATUSES), func.trim(VoucherORM.username) != '', VoucherORM.password != _VOUCHER_PASSWORD_UNREADABLE), 1), else_ = 0))


def _decode_voucher_password(value = None):
    pass
# WARNING: Decompyle incomplete


def _readable_available_counts_by_batch(session = None, batch_ids = None):
    pass
# WARNING: Decompyle incomplete


def _counts(row = None, *, readable_available_cards):
    if not row.total_cards:
        row.total_cards
    total = max(0, int(0))
    if not row.sold_cards:
        row.sold_cards
    sold = min(total, max(0, int(0)))
# WARNING: Decompyle incomplete


def count_recent_batches(db = None, *, router_id, system):
    '''Count live batches without joining or aggregating their vouchers.'''
    auth_modes = _system_auth_modes(system)
    session = db.session_factory()
    value = session.scalar(select(func.count(BatchORM.id)).join(PlanORM, PlanORM.id == BatchORM.plan_id).where(BatchORM.router_id == int(router_id), BatchORM.archived.is_(False), PlanORM.auth_mode.in_(auth_modes)))
    None(None, None)
# WARNING: Decompyle incomplete


def list_recent_batches(db = None, *, router_id, system, limit, offset):
    '''List one recent-batch page and calculate counters only for that page.'''
    auth_modes = _system_auth_modes(system)
    normalized_limit = min(500, max(1, int(limit)))
    normalized_offset = max(0, int(offset))
    session = db.session_factory()
    page_stmt = select(BatchORM.id.label('batch_id'), BatchORM.batch_number, BatchORM.router_id, BatchORM.plan_id, BatchORM.created_at, BatchORM.count.label('configured_count'), PlanORM.name.label('plan_name'), PlanORM.auth_mode, UrgentBatchORM.batch_id.label('urgent_batch_id'), UrgentBatchORM.added_at.label('urgent_added_at')).join(PlanORM, PlanORM.id == BatchORM.plan_id).outerjoin(UrgentBatchORM, UrgentBatchORM.batch_id == BatchORM.id).where(BatchORM.router_id == int(router_id), BatchORM.archived.is_(False), PlanORM.auth_mode.in_(auth_modes)).order_by(BatchORM.created_at.desc(), BatchORM.id.desc()).limit(normalized_limit).offset(normalized_offset)
    rows = session.execute(page_stmt).all()
# WARNING: Decompyle incomplete


def list_urgent_batch_ids(db = None, *, batch_ids):
    '''Return urgent markers for a bounded set of visible batch IDs.'''
    normalized_ids = set()
    for batch_id in batch_ids:
        normalized = int(batch_id)
        if not normalized > 0:
            continue
        normalized_ids.add(normalized)
    if not normalized_ids:
        return set()
    session = None.session_factory()
    rows = session.scalars(select(UrgentBatchORM.batch_id).where(UrgentBatchORM.batch_id.in_(sorted(normalized_ids)))).all()
    None(None, None)
# WARNING: Decompyle incomplete


def add_urgent_batch(db = None, *, batch_id, router_id, system):
    '''Mark a live batch urgent, returning False when it was already marked.'''
    mode = _system_auth_mode(system)
    session = db.session_factory()
    session.execute(text('BEGIN IMMEDIATE'))
    row = session.get(BatchORM, int(batch_id))
# WARNING: Decompyle incomplete


def list_plan_inventory(db = None, *, router_id, system):
    '''Aggregate selected urgent batches by their current router and plan.'''
    filters = [
        BatchORM.archived.is_(False),
        PlanORM.auth_mode.in_(_SUPPORTED_AUTH_MODES)]
# WARNING: Decompyle incomplete


def list_network_inventory(db = None):
    '''Aggregate urgent inventory for the pre-login network picker.'''
    plan_rows = list_plan_inventory(db)
    grouped = { }
    for row in plan_rows:
        current = grouped.setdefault(row.router_id, {
            'router_name': row.router_name,
            'batch_count': 0,
            'total_cards': 0,
            'sold_cards': 0,
            'unsold_cards': 0,
            'available_cards': 0 })
        current['batch_count'] = int(current['batch_count']) + row.batch_count
        current['total_cards'] = int(current['total_cards']) + row.total_cards
        current['sold_cards'] = int(current['sold_cards']) + row.sold_cards
        current['unsold_cards'] = int(current['unsold_cards']) + row.unsold_cards
        current['available_cards'] = int(current['available_cards']) + row.available_cards
# WARNING: Decompyle incomplete


def _dispensed_card_from_row(row = None, *, password, marked_sold, sold_at):
    pass
# WARNING: Decompyle incomplete


def dispense_urgent_card(db = None, *, router_id, plan_id, mark_sold):
    '''Return the next unsold card and optionally claim it atomically as sold.

    The unique primary key on ``urgent_card_sales.voucher_id`` is the final
    concurrency guard.  If another request wins after our SELECT, this request
    rolls back and selects the next still-unsold voucher.
    '''
    for _attempt in range(8):
        session = db.session_factory()
        if mark_sold:
            session.execute(text('BEGIN IMMEDIATE'))
        stmt = select(VoucherORM.id.label('voucher_id'), VoucherORM.batch_id, VoucherORM.username, VoucherORM.password, VoucherORM.serial_number, BatchORM.batch_number, BatchORM.router_id, BatchORM.plan_id, RouterORM.name.label('router_name'), PlanORM.name.label('plan_name'), PlanORM.auth_mode, PlanORM.validity_value, PlanORM.validity_unit, PlanORM.time_value, PlanORM.download_value, PlanORM.download_unit, PlanORM.sale_price).join(BatchORM, BatchORM.id == VoucherORM.batch_id).join(UrgentBatchORM, UrgentBatchORM.batch_id == BatchORM.id).join(RouterORM, RouterORM.id == BatchORM.router_id).join(PlanORM, PlanORM.id == BatchORM.plan_id).outerjoin(UrgentCardSaleORM, UrgentCardSaleORM.voucher_id == VoucherORM.id).where(BatchORM.router_id == int(router_id), BatchORM.plan_id == int(plan_id), BatchORM.archived.is_(False), VoucherORM.archived.is_(False), VoucherORM.present.is_(True), VoucherORM.status.in_(_DISPENSABLE_STATUSES), PlanORM.auth_mode.in_(_SUPPORTED_AUTH_MODES), func.trim(VoucherORM.username) != '', VoucherORM.password != _VOUCHER_PASSWORD_UNREADABLE, UrgentCardSaleORM.voucher_id.is_(None)).order_by(BatchORM.created_at.asc(), BatchORM.id.asc(), VoucherORM.serial_number.asc().nulls_last(), VoucherORM.id.asc())
        result = session.execute(stmt).yield_per(128)
        row = None
        decoded_password = ''
        for candidate in result:
            candidate_password = _decode_voucher_password(candidate.password)
            if candidate_password == _VOUCHER_PASSWORD_UNREADABLE:
                continue
            row = candidate
            decoded_password = candidate_password
            result
    result.close()
# WARNING: Decompyle incomplete

__all__ = [
    'DispensedUrgentCard',
    'UrgentBatchInventory',
    'UrgentBatchNotFoundError',
    'UrgentCardsError',
    'UrgentCardsOutOfStockError',
    'UrgentNetworkInventory',
    'UrgentPlanInventory',
    'add_urgent_batch',
    'count_recent_batches',
    'dispense_urgent_card',
    'list_network_inventory',
    'list_plan_inventory',
    'list_recent_batches',
    'list_urgent_batch_ids']
