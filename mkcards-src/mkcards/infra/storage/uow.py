# Source Generated with Decompyle++
# File: uow.pyc (Python 3.12)

from __future__ import annotations
import json
import logging
import re
import sqlite3
import time
from contextlib import suppress
from datetime import datetime, timezone
from pathlib import Path
from typing import Mapping
from sqlalchemy import Integer, String, case, cast, delete, func, or_, select, true, update
from sqlalchemy.dialects.sqlite import insert as sqlite_insert
from sqlalchemy.orm import load_only
from mkcards.domain.entities import Router
from mkcards.infra.mikrotik.usermanager_api_expiry import UM_API_EXPIRY_FIELDS, UM_API_EXPIRY_MARKERS, UM_API_LIMIT_FIELD_GROUPS, api_user_limit_fields, api_user_uptime_seconds, classify_api_user_expiry
from mkcards.infra.mikrotik.usermanager_incremental import UM_API_USAGE_FIELDS, normalize_api_counter_fields, normalize_user_remote_id, user_remote_id, validated_user_ids
from mkcards.infra.mikrotik.usermanager_profiles import _parse_bytes
from mkcards.infra.storage.models import DeletedUmUserTombstoneORM, PendingUmApiSnapshotORM, SyncedUmAddUsernameORM, SyncedUmMetaORM, SyncedUmUserORM
from mkcards.infra.storage.um_accounting_ledger import UmAccountingNormalizationContext, build_synced_um_user_row, build_um_session_activity_index, make_um_json_safe_value, normalize_um_accounting_user_row
from mkcards.infra.storage.uow import SqlAlchemyUnitOfWork

def _utcnow_naive():
    return datetime.now(timezone.utc).replace(tzinfo = None)


def _parse_api_usage_bytes(value = None):
    '''Usage counters can be zero; the shared limit parser treats zero as unlimited.'''
    value = make_um_json_safe_value(value)
    parsed = _parse_bytes(value)
# WARNING: Decompyle incomplete


def _um_remote_id_sql(value):
    '''Match the decimal and hexadecimal identities accepted by API sync.'''
    text = func.trim(cast(func.coalesce(value, ''), String))
    digits = func.substr(text, 2)
    return case(((text != '') & text.op('NOT GLOB')('*[^0-9]*'), func.printf('*%X', cast(text, Integer))), ((func.substr(text, 1, 1) == '*') & (digits != '') & digits.op('NOT GLOB')('*[^0-9a-fA-F]*'), '*' + func.coalesce(func.nullif(func.ltrim(func.upper(digits), '0'), ''), '0')), else_ = text)


def _um_sql_values(values):
    '''Keep small IN lookups indexed and large batches below SQLite limits.'''
    values = list(values)
    if len(values) <= 300:
        return values
    items = None.json_each(json.dumps(values)).table_valued('value')
    return select(items.c.value)


class UserManagerGuardStorageMixin:
    
    def ensure_um_api_users_details(self = None, *, router_id, usernames):
        '''Prepare deferred API details in the Manage Cards loading worker.'''
        rid = int(router_id)
    # WARNING: Decompyle incomplete

    
    def _has_synced_um_users_for_add_guard(self = None, *, router_id):
        '''فحص سريع لوجود بيانات مستخدمين محلية بدون لمس الجلسات أو الحسابات.'''
        pass
    # WARNING: Decompyle incomplete

    
    def has_synced_um_users_for_add(self = None, *, router_id):
        '''جاهزية خفيفة للإضافة: Snapshot مستخدمين فقط، بدون جلسات أو حسابات مالية.'''
        
        try:
            rid = int(router_id)
            return self._has_synced_um_users_for_add_guard(router_id = rid)
        except Exception:
            return False


    
    def is_um_users_add_index_loading(self = None, *, router_id):
        '''True while the users table needed for add-card duplicate checks is being built.'''
        
        try:
            rid = int(router_id)
            return rid in self._um_users_add_index_running
        except Exception:
            return False


    
    def lookup_synced_um_usernames_for_add(self = None, *, router_id, usernames):
        '''فحص تكرار خفيف للإضافة يعتمد على أسماء المستخدمين فقط.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _local_um_api_user_ids(self = None, *, router, router_id):
        '''Compare against rich user rows for this router, never the name index.'''
        uow = SqlAlchemyUnitOfWork(db = self.db)
    # WARNING: Decompyle incomplete

    
    def _persist_um_api_new_users(self = None, *, router, router_id, rows, remote_ids, consume_pending, usernames):
        '''Atomically refresh verified user rows.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _persist_um_username_guard(self = None, *, router, router_id, rows, defer_api_details):
        '''Replace the compact duplicate guard without rebuilding rich rows.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _persist_um_username_guard_from_snapshot_db(self = None, *, router, router_id, snapshot_db_path):
        '''Copy usernames directly from the downloaded UM DB into the guard.'''
        started = time.monotonic()
        rid = int(router_id)
        snapshot_path = Path(snapshot_db_path)
        if not snapshot_path.is_file():
            return None
        local_db_path = Path(getattr(self.db, 'db_path', self.config.data_dir / 'mkcards.sqlite3'))
        sync_dt_text = _utcnow_naive().isoformat(sep = ' ', timespec = 'microseconds')
        router_uid = self._normalize_router_uid_for_storage(getattr(router, 'router_uid', None))
        conn = None
        attached = False
    # WARNING: Decompyle incomplete

    
    def _add_um_usernames_to_guard(self = None, *, router_id, usernames):
        '''Mirror successfully added cards into the compact guard.'''
        rid = int(router_id)
        if not usernames:
            usernames
        cleaned = dict.fromkeys((lambda .0: pass# WARNING: Decompyle incomplete
)([]()))
        if not cleaned:
            return None
        uow = SqlAlchemyUnitOfWork(db = self.db)
    # WARNING: Decompyle incomplete

    
    def _remove_um_usernames_from_guard(self = None, *, router_id, usernames):
        '''Remove cards that were physically removed from current local data.'''
        rid = int(router_id)
        if not usernames:
            usernames
        cleaned = dict.fromkeys((lambda .0: pass# WARNING: Decompyle incomplete
)([]()))
        if not cleaned:
            return None
        uow = SqlAlchemyUnitOfWork(db = self.db)
    # WARNING: Decompyle incomplete

    
    def _rename_um_usernames_in_guard(self = None, *, router_id, changes):
        '''Apply successful RouterOS username changes to the compact guard.'''
        if not changes:
            changes
    # WARNING: Decompyle incomplete


