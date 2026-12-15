# Source Generated with Decompyle++
# File: 82452123a9fdb6e38e43361b.pyc (Python 3.12)

'''Sales report snapshot builder for synced User Manager data.'''
from __future__ import annotations
import json
import re
from collections import defaultdict
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from typing import TYPE_CHECKING
from sqlalchemy import func, or_, select
from mkcards.domain.entities import Plan, Router
from mkcards.domain.enums import AuthMode
from mkcards.infra.storage.models import SyncedUmSessionORM, UmCardLedgerORM
from mkcards.infra.storage.uow import SqlAlchemyUnitOfWork
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController
_DATE_TYPES = {
    'end',
    'sale',
    'payment',
    'activation'}
_GROUPS = {
    'day',
    'week',
    'year',
    'month',
    'router',
    'profile'}
_PERIODS = {
    'all',
    'today',
    'custom',
    'this_week',
    'this_year',
    'yesterday',
    'this_month'}
_STATUSES = {
    'all',
    'paid',
    'active',
    'unpaid',
    'unused',
    'expired'}
_CARD_PARSED_CACHE: 'dict[int, tuple[datetime, date | None, float | None, float | None]]' = { }
SalesReportFilters = <NODE:12>()
SalesReportRow = <NODE:12>()
SalesReportTotals = <NODE:12>()
UserManagerSalesSnapshot = <NODE:12>()
_PlanPrice = <NODE:12>()

def _normalize_key(value = dataclass(frozen = True)):
    if not value:
        value
    return str('').strip().lower()


def _money_or_none(value = None):
    pass
# WARNING: Decompyle incomplete


def _parse_json(raw_json = None):
    if not raw_json:
        return { }
    
    try:
        parsed = json.loads(str(raw_json))
        if isinstance(parsed, dict):
            return parsed
        return None
    except Exception:
        return 



def _raw_money(raw = None, keys = None):
    pass
# WARNING: Decompyle incomplete


def _raw_cents_money(raw = None, keys = None):
    pass
# WARNING: Decompyle incomplete


def _raw_epoch_date(raw = None, keys = None):
    pass
# WARNING: Decompyle incomplete


def _parse_date(value = None):
    if not value:
        value
    text = str('').strip()
    if not text:
        return None
    
    try:
        return datetime.strptime(text, '%Y-%m-%d').date()
    except Exception:
        return None



def _period_bounds(period = None, custom_from = None, custom_to = None):
    today = datetime.now().date()
    key = period if period in _PERIODS else 'this_month'
    if key == 'all':
        return (None, None)
    if key == 'custom':
        return (_parse_date(custom_from), _parse_date(custom_to))
    if None == 'today':
        return (today, today)
    if None == 'yesterday':
        yesterday = today - timedelta(days = 1)
        return (yesterday, yesterday)
    if None == 'this_week':
        return (today - timedelta(days = today.weekday()), today)
    if None == 'this_year':
        return (date(today.year, 1, 1), today)
    return (None(today.year, today.month, 1), today)


def _coerce_filters(ctrl = None):
    period = _normalize_key(getattr(ctrl.state, 'usermanager_reports_period', 'this_month'))
    if period not in _PERIODS:
        period = 'this_month'
        ctrl.state.usermanager_reports_period = period
    date_type = _normalize_key(getattr(ctrl.state, 'usermanager_reports_date_type', 'sale'))
    if date_type not in _DATE_TYPES:
        date_type = 'sale'
        ctrl.state.usermanager_reports_date_type = date_type
    group_by = _normalize_key(getattr(ctrl.state, 'usermanager_reports_group_by', 'day'))
    if group_by not in _GROUPS:
        group_by = 'day'
        ctrl.state.usermanager_reports_group_by = group_by
    status_filter = _normalize_key(getattr(ctrl.state, 'usermanager_reports_status_filter', 'all'))
    if status_filter not in _STATUSES:
        status_filter = 'all'
        ctrl.state.usermanager_reports_status_filter = status_filter
    if not _normalize_key(getattr(ctrl.state, 'usermanager_reports_profile_filter', 'all')):
        _normalize_key(getattr(ctrl.state, 'usermanager_reports_profile_filter', 'all'))
    profile_filter = 'all'
    (date_from, date_to) = _period_bounds(period, getattr(ctrl.state, 'usermanager_reports_date_from', ''), getattr(ctrl.state, 'usermanager_reports_date_to', ''))
# WARNING: Decompyle incomplete


def _select_router(ctrl = None):
    pass
# WARNING: Decompyle incomplete


def _plans_index(ctrl = None, *, router_id):
    pass
# WARNING: Decompyle incomplete


def _resolve_plan_price(exact = None, unique_profile = None, *, customer, profile):
    profile_key = profile.strip().lower()
    if not profile_key:
        return None
    strict = exact.get((customer.strip().lower(), profile_key))
# WARNING: Decompyle incomplete


def _status_matches(status_filter = None, *, present, expired, used_bytes, uptime_seconds, price, paid):
    if status_filter == 'all':
        return True
    if status_filter == 'active':
        if present:
            present
        return not expired
    if None == 'expired':
        return expired
    if None == 'unused':
        if not expired:
            not expired
            if used_bytes <= 0:
                used_bytes <= 0
        return uptime_seconds <= 0
    if None == 'paid':
        if price > 0:
            price > 0
        return paid >= price
    if None == 'unpaid':
        if price > 0:
            price > 0
        return paid < price


def _group_label(group_by = None, value_date = None, *, profile, router_name):
    if group_by == 'profile':
        if not profile:
            profile
        label = '-'
        return (label, label.lower())
    if None == 'router':
        if not router_name:
            router_name
        label = '-'
        return (label, label.lower())
    if None == 'week':
        iso = value_date.isocalendar()
        label = f'''{iso.year}-W{iso.week:02d}'''
        return (label, (iso.year, iso.week))
    if None == 'month':
        label = value_date.strftime('%Y-%m')
        return (label, (value_date.year, value_date.month))
    if None == 'year':
        label = str(value_date.year)
        return (label, value_date.year)
    label = None.strftime('%Y-%m-%d')
    return (label, value_date)


def _date_in_range(value = None, *, from_date, to_date):
    pass
# WARNING: Decompyle incomplete


def _days_for_average(group_by = None, dates = None, *, from_date, to_date):
    if group_by == 'month' and dates:
        first = min(dates)
        last = max(dates)
        return max(1, (last - first).days + 1)
# WARNING: Decompyle incomplete


def build_usermanager_sales_snapshot(ctrl = None):
    pass
# WARNING: Decompyle incomplete

