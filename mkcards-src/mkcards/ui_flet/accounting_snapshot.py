# Source Generated with Decompyle++
# File: accounting_snapshot.pyc (Python 3.12)

'''Background snapshot builder for the accounting view.'''
from __future__ import annotations
import json
import os
import re
import sqlite3
from contextlib import suppress
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import TYPE_CHECKING
from sqlalchemy import case, func, or_, select
from mkcards.domain.entities import Plan, Router
from mkcards.domain.enums import AuthMode
from mkcards.infra.mikrotik.usermanager_v7_snapshot import _decode_sqlite_text, load_local_snapshot_source
from mkcards.infra.storage.models import BatchORM, SyncedUmSessionORM, UmCardLedgerORM, VoucherORM
from mkcards.infra.storage.uow import SqlAlchemyUnitOfWork
from mkcards.infra.text_encoding import decode_legacy_text
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AccountingGroup, AppController
_ACCOUNTING_DB_NAMES = {
    'sqldb',
    'um5.sqlite',
    'user-manager.db',
    'user-manager.sqlite'}
_REQUIRED_ACCOUNTING_TABLES = ('userprofile', 'profile', 'purchase', 'payment', 'user')
_DEVICE_ID_KEYS = ('nasPortId', 'nasportid', 'nas-port-id', 'nas_port_id', 'nasPort', 'nasport', 'nas-port', 'nas_port', 'mkc_nas_port_id', 'mkc_device_prefix')
_LEDGER_PARSED_CACHE: 'dict[int, tuple[datetime | None, int | None, int | None, int | None, int | None, float, str, str]]' = { }

def _parse_date_yyyy_mm_dd(value = None):
    if not value:
        value
    text = str('').strip()
    if not text:
        return None
    
    try:
        return datetime.strptime(text, '%Y-%m-%d')
    except Exception:
        return None



def accounting_snapshot_key(*, selected_router_id, date_from, date_to):
    payload = {
        'selected_router_id': int(selected_router_id) if selected_router_id else None }
    return json.dumps(payload, sort_keys = True, ensure_ascii = False)

AccountingRouterContext = <NODE:12>()
AccountingLine = <NODE:12>()
AccountingSnapshot = <NODE:12>()
_PlansIndex = <NODE:12>()

def _money_or_none(value = dataclass(frozen = True)):
    pass
# WARNING: Decompyle incomplete


def _raw_money_or_none(value = None):
    pass
# WARNING: Decompyle incomplete


def _payment_amount_from_raw_json(raw_json = None):
    if not raw_json:
        return 0
# WARNING: Decompyle incomplete


def _decode_db_text(value = None):
    if not decode_legacy_text(value):
        decode_legacy_text(value)
    return ''


def _um_money(value = None):
    
    try:
        if not value:
            value
        return float(0) / 100
    except Exception:
        return 0



def _table_exists(conn = None, name = None):
    
    try:
        row = conn.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=? LIMIT 1", (name,)).fetchone()
        return row is not None
    except Exception:
        return False



def _table_columns(conn = None, name = None):
    pass
# WARNING: Decompyle incomplete


def _locate_db_in_dir(base_dir = None):
    candidates = [
        base_dir / 'sqldb',
        base_dir / 'user-manager' / 'sqldb',
        base_dir / 'user-manager' / 'database' / 'sqldb',
        base_dir / 'disk1' / 'user-manager' / 'sqldb',
        base_dir / 'disk1' / 'user-manager' / 'database' / 'sqldb',
        base_dir / 'um5.sqlite']
    for candidate in candidates:
        if not candidate.is_file():
            continue
        
        return candidates, candidate
    suppress(Exception)
# WARNING: Decompyle incomplete


def _backup_sqldb_candidates(data_dir = None, *, router_id, router_uid):
    root = data_dir / 'um_db_backups'
# WARNING: Decompyle incomplete


def _snapshot_sqldb_candidates(data_dir = None, *, router_id):
    root = data_dir / 'um_snapshots'
    if not root.is_dir():
        return []
    out = None
    suppress(Exception)
# WARNING: Decompyle incomplete


def _is_accounting_sqldb(db_path = None):
    pass
# WARNING: Decompyle incomplete


def _ensure_accounting_sqldb_indexes(conn = None):
    index_statements = ('CREATE INDEX IF NOT EXISTS idx_mkc_acc_userprofile_user ON userprofile(userId)', 'CREATE INDEX IF NOT EXISTS idx_mkc_acc_userprofile_purchase ON userprofile(purchaseId)', 'CREATE INDEX IF NOT EXISTS idx_mkc_acc_userprofile_profile ON userprofile(profileId)', 'CREATE INDEX IF NOT EXISTS idx_mkc_acc_userprofile_added ON userprofile(added)', 'CREATE INDEX IF NOT EXISTS idx_mkc_acc_userprofile_activated ON userprofile(activated)', 'CREATE INDEX IF NOT EXISTS idx_mkc_acc_purchase_id_timestamp ON purchase(id, timestamp)', 'CREATE INDEX IF NOT EXISTS idx_mkc_acc_payment_purchase_status ON payment(purchaseId, transStatus)', 'CREATE INDEX IF NOT EXISTS idx_mkc_acc_user_id_profile_start ON user(id, actualProfileStart)', 'CREATE INDEX IF NOT EXISTS idx_mkc_acc_session_user_time ON session(userId, fromTime)', 'CREATE INDEX IF NOT EXISTS idx_mkc_acc_user_customer ON user(custId)', 'CREATE INDEX IF NOT EXISTS idx_mkc_acc_profile_id_customer ON profile(id, custId)', 'CREATE INDEX IF NOT EXISTS idx_mkc_acc_customer_id ON customer(id)')
    for stmt in index_statements:
        suppress(sqlite3.DatabaseError, sqlite3.OperationalError)
        conn.execute(stmt)
        None(None, None)
    suppress(sqlite3.DatabaseError, sqlite3.OperationalError)
    conn.commit()
    None(None, None)
    return None
    with None:
        if not None:
            pass
    continue
    with None:
        if not None:
            pass


def _dedupe_paths(paths = None):
    out = []
    seen = set()
    for path in paths:
        suppress(Exception)
        path = path.expanduser()
        None(None, None)
        key = str(path).lower()
        suppress(Exception)
        key = str(path.resolve()).lower()
        None(None, None)
        if key in seen:
            continue
        seen.add(key)
        out.append(path)
    return out
    with None:
        if not None:
            pass
    continue
    with None:
        if not None:
            pass
    continue


def _newest_valid_sqldb(paths = None):
    pass
# WARNING: Decompyle incomplete


def _locate_accounting_sqldb(ctrl = None, router_ctx = None):
    selected_router_id = router_ctx.selected_router_id
    has_login_binding = getattr(ctrl, 'has_post_login_accounting_snapshot_binding', None)
    login_source_getter = getattr(ctrl, 'post_login_accounting_snapshot_source', None)
# WARNING: Decompyle incomplete


def _router_ctx(ctrl = None):
    pass
# WARNING: Decompyle incomplete


def _build_plans_index(ctrl = None, *, router_id):
    pass
# WARNING: Decompyle incomplete


def _resolve_plan(plans_index = None, *, customer, profile):
    if not customer:
        customer
    customer_key = str('').strip().lower()
    if not profile:
        profile
    profile_key = str('').strip().lower()
    if not profile_key:
        return None
    strict = plans_index.plans_by_key.get((customer_key, profile_key))
# WARNING: Decompyle incomplete


def _compute_commission_total(plan = None, *, cards, sale_total):
    pass
# WARNING: Decompyle incomplete


def _json_dict(raw_json = None):
    if not raw_json:
        return { }
    
    try:
        parsed = json.loads(str(raw_json))
        if isinstance(parsed, dict):
            return parsed
        return None
    except Exception:
        return 



def _normalized_raw_map(raw_json = None):
    raw = _json_dict(raw_json)
    out = { }
    for key, value in raw.items():
        if not key:
            key
        text = str('').strip().lower().replace('-', '_')
        if not text:
            continue
        out[text] = value
    return out


def _raw_first(raw = None, *keys):
    for key in keys:
        if not key:
            key
        norm = str('').strip().lower().replace('-', '_')
        if not norm in raw:
            continue
        if not raw[norm] not in (None, ''):
            continue
        
        return keys, raw[norm]


def _raw_int_or_none(value = None):
    pass
# WARNING: Decompyle incomplete


def _raw_epoch_or_none(value = None):
    num = _raw_int_or_none(value)
# WARNING: Decompyle incomplete


def _raw_datetime_epoch_or_none(value = None):
    epoch = _raw_epoch_or_none(value)
# WARNING: Decompyle incomplete


def _device_id(value = None):
    if not value:
        value
    text = str('').strip()
    return text


def _raw_device_prefix(raw = None):
    for key in _DEVICE_ID_KEYS:
        value = _device_id(_raw_first(raw, key))
        if not value:
            continue
        
        return _DEVICE_ID_KEYS, value
    return ''


def _raw_sale_point(raw = None):
    return _decode_db_text(_raw_first(raw, 'mkc_sale_point', 'location', 'user_location', 'user-location'))


def _resolve_ledger_sale_point(raw_sale_point = None, *, username, local_sale_points_by_username):
    sale_point = _decode_db_text(raw_sale_point)
    if sale_point:
        return sale_point
    if not username:
        username
    username_key = None('').strip().casefold()
    return _decode_db_text(local_sale_points_by_username.get(username_key, ''))


def _date_from_epoch(epoch = None):
    if not epoch:
        return '-'
    
    try:
        return datetime.fromtimestamp(int(epoch)).strftime('%Y-%m-%d %H:%M:%S')
    except Exception:
        return '-'



def _line_sale_price_from_plan(plan = None):
    pass
# WARNING: Decompyle incomplete


def _raw_sale_money(raw = None, plan = None):
    raw_cents = _raw_int_or_none(_raw_first(raw, 'mkc_sale_price_raw', 'mkc_sale_raw', 'userprofile_price', 'sale_price_raw'))
# WARNING: Decompyle incomplete


def _raw_paid_money(raw = None):
    raw_cents = _raw_int_or_none(_raw_first(raw, 'mkc_paid_raw', 'payment_price2_raw', 'paid_raw'))
# WARNING: Decompyle incomplete


def _raw_first_use_epoch(raw = None):
    return _raw_datetime_epoch_or_none(_raw_first(raw, 'mkc_first_session_at', 'first_logged_in', 'first_login', 'actual_profile_start', 'first_seen'))


def _raw_sale_epoch(raw = None, fallback_dt = None):
    first_use_epoch = _raw_first_use_epoch(raw)
# WARNING: Decompyle incomplete


def _raw_expiry_epoch(raw = None):
    '''Best local timestamp for when an already-expired card finished.

    RouterOS clears ``actualProfileStart``/the active profile on consumed
    cards.  Their last activity survives in ``actualProfileEnd``, the derived
    expiry timestamp, or ``lastSeenAt``.  UINT32_MAX is a RouterOS sentinel,
    not a real expiry date.
    '''
    pass
# WARNING: Decompyle incomplete


def _accounting_date_epoch(raw = None, *, expired, fallback_dt):
    """Return the displayed/filter date and the card's first-use timestamp."""
    first_use_epoch = _raw_first_use_epoch(raw)
    start_epoch = _raw_sale_epoch(raw, fallback_dt)
    if expired:
        if not _raw_expiry_epoch(raw):
            _raw_expiry_epoch(raw)
        return (start_epoch, first_use_epoch)
    return (None, first_use_epoch)

_LedgerAccumulator = <NODE:12>()

def _accounting_statuses_for_card(*, expired, started):
    if expired:
        return ('expired',)
    if started:
        return ('started',)
    return ('unused',)


def _zero_unused_money(status = None, *, sale_total, paid_total, balance_total, commission_total, profit_total):
    if not status:
        status
    if str('').strip().lower() == 'unused':
        return (0, 0, 0, 0, 0)
    return (sale_total, paid_total, balance_total, commission_total, profit_total)


def _latest_snapshot_device_by_username(ctrl = None, *, router_ctx):
    """Read latest per-user nasPortId from this router's downloaded UM DB."""
    pass
# WARNING: Decompyle incomplete


def _latest_session_device_by_username(ctrl = None, *, router_ctx):
    pass
# WARNING: Decompyle incomplete


def _lines_from_ledger(ctrl = None, *, router_ctx, plans_index, date_from, date_to_exclusive):
    pass
# WARNING: Decompyle incomplete


def _load_groups_all_routers(ctrl = None, *, router_ids, status, search_term, search_field, date_from, date_to_exclusive):
    out = []
    last_sync_dt = None
# WARNING: Decompyle incomplete


def _lines_from_sqldb(ctrl = None, *, router_ctx, plans_index, date_from, date_to_exclusive):
    pass
# WARNING: Decompyle incomplete


def _load_paid_totals_by_group(ctrl = None, *, router_ids, date_from, date_to_exclusive):
    totals = { }
    uow = SqlAlchemyUnitOfWork(db = ctrl.db)
# WARNING: Decompyle incomplete


def _lines_from_groups(groups = None, *, plans_index, paid_totals_by_group):
    pass
# WARNING: Decompyle incomplete


def _plan_options_map(lines = None):
    out = { }
    for line in lines:
        if not line.plan_name:
            line.plan_name
        label = str('').strip()
        if label or label == '-':
            continue
        key = label.lower()
        if not key not in out:
            continue
        out[key] = label
    return out


def _device_label(prefix = None):
    if not prefix:
        prefix
    text = str('').strip()
    return text


def _device_options_map(lines = None):
    '''Return only device keys that can match at least one accounting line.'''
    out = { }
    for line in lines:
        if not getattr(line, 'device_prefix', ''):
            getattr(line, 'device_prefix', '')
        prefix = str('').strip()
        if not prefix:
            continue
        if not prefix not in out:
            continue
        out[prefix] = _device_label(prefix)
    return out


def _sale_point_options_map(lines = None):
    out = { }
    for line in lines:
        sale_point = _decode_db_text(getattr(line, 'sale_point', ''))
        if not sale_point:
            continue
        if not sale_point not in out:
            continue
        out[sale_point] = sale_point
    return out


def build_accounting_snapshot(ctrl = None):
    loaded_at = datetime.now()
    key = accounting_snapshot_key(selected_router_id = ctrl.state.selected_router_id, date_from = ctrl.state.accounting_date_from, date_to = ctrl.state.accounting_date_to)
    router_ctx = _router_ctx(ctrl)
# WARNING: Decompyle incomplete

__all__ = [
    'AccountingLine',
    'AccountingRouterContext',
    'AccountingSnapshot',
    'accounting_snapshot_key',
    'build_accounting_snapshot']
