# Source Generated with Decompyle++
# File: 26f1452f0562c8f69cea660d.pyc (Python 3.12)

from __future__ import annotations
import asyncio
import json
import logging
import sqlite3
import time
from contextlib import suppress
from pathlib import Path
from sqlalchemy import delete, select
from sqlalchemy.dialects.sqlite import insert as sqlite_insert
from mkcards.domain.entities import Router
from mkcards.infra.mikrotik.usermanager_v7_snapshot import load_snapshot_sync_data_from_source
from mkcards.infra.storage.models import DeletedUmUserTombstoneORM, SyncedUmMetaORM, SyncedUmUserORM
from mkcards.infra.storage.uow import SqlAlchemyUnitOfWork
from usermanager_guard_storage import _utcnow_naive

class UserManagerFastIndexMixin:
    
    def _persist_um_users_fast_add_index(self = None, *, router, router_id, rows):
        '''تحديث جدول مستخدمي UM محلياً بسرعة لمنع تكرار الإضافة فقط.'''
        started = time.monotonic()
        router_id_int = int(router_id)
        sync_dt = _utcnow_naive()
        insert_chunk_size = 2000
        fast_rows = []
        seen = set()
        pick_str = self._pick_str
        as_int = self._as_int
        as_bool = self._as_bool
        if not rows:
            rows
    # WARNING: Decompyle incomplete

    
    def _persist_um_users_fast_add_index_from_snapshot_db(self = None, *, router, router_id, snapshot_db_path):
        '''Populate the add-card duplicate guard directly from the UM SQLite snapshot.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _prepare_um_username_guard_from_snapshot_db(self = None, *, router, router_id, snapshot_dir, db_path):
        '''Prepare the compact guard synchronously inside the active worker.

        Desktop Flet does not guarantee that a second coroutine submitted from
        an ``asyncio.to_thread`` worker starts immediately. Keeping this small
        SQLite copy in the already-running sync worker prevents the completed
        download from being followed by an indefinitely queued local task.
        '''
        rid = int(router_id)
        started = time.monotonic()
        if self._router_uses_cloud_connection(router):
            suppress(Exception)
            self._report_cloud_um_sync_event(router = router, event = 'local_username_guard_started')
            None(None, None)
    # WARNING: Decompyle incomplete

    
    def _schedule_um_fast_users_table_from_db(self = None, *, router, router_id, snapshot_dir, db_path):
        '''Build the add-card duplicate-check user table from the downloaded UM DB.'''
        pass
    # WARNING: Decompyle incomplete


