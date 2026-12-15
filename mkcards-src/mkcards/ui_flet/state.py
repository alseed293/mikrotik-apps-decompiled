# Source Generated with Decompyle++
# File: state.pyc (Python 3.12)

from __future__ import annotations
import asyncio
import hashlib
import ipaddress
import json
import logging
import shutil
import time
from contextlib import suppress
from dataclasses import replace
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable
import flet as ft
from mkcards import __version__ as MKCARDS_VERSION
from mkcards.domain.entities import Router
from mkcards.infra.android_background_operation import ANDROID_OPERATION_NOTIFICATIONS_SETTING_KEY, configure_android_operation_notifications
from mkcards.infra.client_api_access import ClientApiAccessGate
from mkcards.infra.mikrotik.routeros_api import RouterOsApiSession, RouterOsOptions, is_routeros_connection_error
from mkcards.infra.mikrotik.usermanager_compat import resolve_usermanager_base, um_path
from mkcards.infra.mikrotik.usermanager_v7_snapshot import _close_ftp_connection, _connect_ftp, _download_file, _ftp_remote_size, _prepare_ftp_access, _restore_ftp_access
from mkcards.infra.storage.db import Database
from mkcards.infra.storage.local_backup import BACKUP_EXTENSION, CreatedLocalBackup, IncompatibleBackupRestore, InvalidBackupFile, InvalidBackupPassword, LocalBackupCompatibility, RestoredLocalBackup, create_encrypted_local_backup, describe_local_backup_compatibility, inspect_local_backup, restore_encrypted_local_backup
from mkcards.ui_flet.settings_store import load_settings
from mkcards.ui_flet.state import AppState
from mkcards.ui_flet.wallet_theme import WALLET_BLUE, WALLET_NAVY

class LocalBackupReloadError(RuntimeError):
    '''Backup files were restored, but the running app could not reload them.'''
    pass


class BackupsControllerMixin:
    _UM_UMB_BACKUP_KEEP_PER_ROUTER = 10
    _UM_SNAPSHOT_BACKUP_METADATA_FILE = 'mkcards-backup.json'
    
    def _resolve_backup_router_scope(self = None, *, router_id, router_uid):
        '''Resolve backup reads to the selected router unless a scope is explicit.'''
        rid = None
        raw_router_id = router_id
    # WARNING: Decompyle incomplete

    
    def _backup_metadata_matches_router(self = None, payload = None, *, router_id, router_uid):
        '''Match by immutable Router UID first and use the local ID as fallback.'''
        pass
    # WARNING: Decompyle incomplete

    _backup_router_scope_key = (lambda *: if router_uid:
uid_hash = hashlib.sha256(str(router_uid).encode('utf-8')).hexdigest()[:20]f'''router-{uid_hash}'''# WARNING: Decompyle incomplete
)()
    
    def _local_backup_root(self = None):
        root = self.config.data_dir / 'local_backups'
        root.mkdir(parents = True, exist_ok = True)
        self._prune_directory_files(root, pattern = f'''*{BACKUP_EXTENSION}''', keep_latest = 5)
        return root

    
    def _prune_directory_files(self = None, directory = None, *, pattern, keep_latest):
        '''Best-effort retention for app-generated cache/output files.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _next_local_backup_path(self = None, *, root):
        pass
    # WARNING: Decompyle incomplete

    
    def _record_local_backup_info(self = None, *, backup_path, created_at, archive_size, exported_path):
        backup_path = Path(backup_path).expanduser()
        if not created_at:
            created_at
        if not archive_size:
            archive_size
        if not exported_path:
            exported_path
        payload = {
            'file_path': str(backup_path),
            'dir_path': str(backup_path.parent),
            'file_name': backup_path.name,
            'saved_at': str('').strip(),
            'archive_size': int(0),
            'exported_path': str('').strip() }
        self.settings['maintenance_last_local_backup'] = payload
        self.save_settings()

    
    def get_last_local_backup_info(self = None):
        raw = self.settings.get('maintenance_last_local_backup')
        payload = raw if isinstance(raw, dict) else { }
        if not payload.get('file_path'):
            payload.get('file_path')
        file_path = str('').strip()
        if not payload.get('dir_path'):
            payload.get('dir_path')
        dir_path = str('').strip()
        if not payload.get('file_name'):
            payload.get('file_name')
        file_name = str('').strip()
        if not payload.get('saved_at'):
            payload.get('saved_at')
        saved_at = str('').strip()
        if not payload.get('exported_path'):
            payload.get('exported_path')
        exported_path = str('').strip()
        if not payload.get('archive_size'):
            payload.get('archive_size')
        archive_size = int(0)
        file_exists = False
        dir_exists = False
        exported_exists = False
        if file_path:
            suppress(Exception)
            file_exists = Path(file_path).is_file()
            None(None, None)
        if dir_path:
            suppress(Exception)
            dir_exists = Path(dir_path).is_dir()
            None(None, None)
            if not file_name:
                suppress(Exception)
                file_name = Path(file_path).name
                None(None, None)
        if exported_path:
            suppress(Exception)
            exported_exists = Path(exported_path).exists()
            None(None, None)
        return {
            'file_path': file_path,
            'dir_path': dir_path,
            'file_name': file_name,
            'saved_at': saved_at,
            'archive_size': archive_size,
            'exported_path': exported_path,
            'file_exists': file_exists,
            'dir_exists': dir_exists,
            'exported_exists': exported_exists }
        with None:
            if not None:
                pass
        continue
        with None:
            if not None:
                pass
        continue
        with None:
            if not None:
                pass
        continue
        with None:
            if not None:
                pass
        continue

    
    async def create_local_backup_async(self = None, password = None, *, output_dir, progress):
        pass
    # WARNING: Decompyle incomplete

    
    async def inspect_local_backup_async(self = None, *, backup_path, password):
        pass
    # WARNING: Decompyle incomplete

    
    def _reset_runtime_caches_after_restore(self = None):
        self._router_overview_cache.clear()
        self._router_overview_error.clear()
        self._batches_current_key = None
        self._batches_page_cache.clear()
        self._batches_page_loading.clear()
        self._batches_page_loading_started.clear()
        self._batches_page_cache_order.clear()
        self._batches_page_failures.clear()
        for key in list(self._ui_lists_loading):
            if not str(key).startswith('batches:'):
                continue
            self._ui_lists_loading.discard(key)
            self._ui_lists_loading_started.pop(key, None)
        self._ui_list_failures.clear()
        self._ui_routers_cache = None
        self._ui_plans_cache = None
        self._ui_batches_cache.clear()
        self._ui_batches_cache_order.clear()
        self._ui_lists_loading.clear()
        self._ui_lists_loading_started.clear()
        self._um_sessions_bytes_cache.clear()
        self._um_sessions_bytes_loading.clear()
        self._um_sessions_bytes_cache_order.clear()

    
    def _reload_local_state_after_restore(self = None):
        self.db = Database(db_path = self.config.db_path)
        self.db.create_all()
        self._normalize_router_uid_records()
        self.settings = load_settings(self.settings_path)
        configure_android_operation_notifications(bool(self.settings.get(ANDROID_OPERATION_NOTIFICATIONS_SETTING_KEY, False)))
        self._migrate_legacy_login_secrets()
        self._card_designs_store = { }
        self._ensure_card_designs()
        self.apply_selected_card_design()
        self._stop_client_api_session(logout_remote = False)
        self._client_api_gate = ClientApiAccessGate(self._load_client_api_settings())
        self._client_api_session = None
        self._client_api_session_settings = None
        self._client_api_session_started_monotonic = None
        self._client_api_admin_contact = self._load_cached_client_api_admin_contact()
        self._clear_client_api_profile_state()
        self._clear_client_api_feedback_state()
        self._client_api_service_available = None
        self._client_api_service_error = None
        self._reset_runtime_caches_after_restore()
        restored_state = AppState.from_settings(self.settings)
        restored_state.screen = 'login'
        self.state = restored_state
        self._hydrate_login_secrets_from_store()

    
    def _local_backup_client_session_required(self = None):
        '''النسخ المحلي يجب أن يبقى متاحاً بعد إعادة التثبيت وقبل تسجيل الدخول.'''
        if self.is_client_api_enabled():
            self.is_client_api_enabled()
        return bool(self._client_api_session is not None)

    
    def _local_backup_error_report_context(self = None):
        '''Keep the reporting destination/identity before restore replaces state.'''
        settings = getattr(getattr(self, '_client_api_gate', None), 'settings', None)
    # WARNING: Decompyle incomplete

    
    def _local_backup_failure_message(self = None, exc = None, *, files_restored):
        pass
    # WARNING: Decompyle incomplete

    
    async def restore_local_backup_async(self = None, *, backup_path, password):
        pass
    # WARNING: Decompyle incomplete

    
    def open_local_backup_create_dialog(self = None, *, on_success):
        pass
    # WARNING: Decompyle incomplete

    
    def open_local_backup_restore_dialog(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def _um_umb_backup_root(self = None):
        '''مجلد نسخ User Manager الأصلية القابلة للاسترجاع إلى RouterOS.'''
        root = self.config.data_dir / 'um_umb_backups'
        root.mkdir(parents = True, exist_ok = True)
        return root

    
    def _um_umb_is_ip_router(self = None, router = None):
        uses_domain_mode = getattr(self, '_router_uses_domain_mode', None)
        if callable(uses_domain_mode) and uses_domain_mode(router):
            return False
        if not getattr(router, 'host', ''):
            getattr(router, 'host', '')
        host = str('').strip().strip('[]')
        
        try:
            ipaddress.ip_address(host)
            return True
        except ValueError:
            return False


    _um_umb_sha256 = (lambda path = None: digest = hashlib.sha256()handle = Path(path).open('rb')chunk = handle.read(1048576)if not chunk:
passelse:
digest.update(chunk)None(None, None)digest.hexdigest()with None:
if not None:
passdigest.hexdigest())()
    _um_umb_first_row = (lambda rows = None: if isinstance(rows, dict):
dict(rows)try:
(lambda .0: pass# WARNING: Decompyle incomplete
)(rows(), { })
        except TypeError:
            return 

)()
    
    def _um_umb_router_dir(self = None, router_uid = None):
        uid_key = hashlib.sha256(str(router_uid).encode('utf-8')).hexdigest()[:20]
        target = self._um_umb_backup_root() / uid_key
        target.mkdir(parents = True, exist_ok = True)
        return target

    _um_umb_write_metadata = (lambda path = None, payload = None: temp_path = path.with_name(f'''.{path.name}.tmp''')temp_path.write_text(json.dumps(payload, ensure_ascii = False, indent = 2, sort_keys = True), encoding = 'utf-8')temp_path.replace(path))()
    
    def _prune_um_umb_backups(self = None, router_dir = None):
        
        try:
            sidecars = (lambda .0: pass# WARNING: Decompyle incomplete
)(router_dir.glob('*.json')(), key = (lambda path: path.stat().st_mtime), reverse = True)
            for stale_sidecar in sidecars[self._UM_UMB_BACKUP_KEEP_PER_ROUTER:]:
                raw = json.loads(stale_sidecar.read_text(encoding = 'utf-8'))
                
                try:
                    file_name = str('').strip() if isinstance(raw, dict) else ''
                    if file_name and Path(file_name).name == file_name and file_name.lower().endswith('.umb'):
                        suppress(Exception)
                        (router_dir / file_name).unlink()
                        
                        try:
                            None(None, None)
                            suppress(Exception)
                            stale_sidecar.unlink()
                            
                            try:
                                None(None, None)
                                continue
                                return None
                                except Exception:
                                    raw = { }
                                    
                                    try:
                                        continue
                                        
                                        try:
                                            with None:
                                                if not None:
                                                    pass
                                            
                                            try:
                                                continue
                                                with None:
                                                    if not None:
                                                        pass
                                                
                                                try:
                                                    continue
                                                except Exception:
                                                    exc = None
                                                    self.log_exception(exc, context = 'prune_usermanager_umb_backups')
                                                    exc = None
                                                    del exc
                                                    return None
                                                    exc = None
                                                    del exc









    
    def list_usermanager_umb_backups(self = None, *, limit, router_id, router_uid, include_all_routers):
        '''قراءة نسخ UMB الموثقة، مع إبقاء نطاق الراوتر النشط هو الافتراضي.'''
        (scoped_router_id, scoped_router_uid) = self._resolve_backup_router_scope(router_id = router_id, router_uid = router_uid)
    # WARNING: Decompyle incomplete

    
    def _resolve_usermanager_umb_entry(self = None, backup_info = None):
        if not backup_info.get('file_path'):
            backup_info.get('file_path')
        backup_path = Path(str('')).expanduser().resolve()
        root = self._um_umb_backup_root().resolve()
        
        try:
            backup_path.relative_to(root)
            if backup_path.is_file() or backup_path.suffix.lower() != '.umb':
                raise ValueError('err_um_umb_backup_invalid')
            metadata_path = backup_path.with_suffix('.json')
            
            try:
                metadata = json.loads(metadata_path.read_text(encoding = 'utf-8'))
                if isinstance(metadata, dict):
                    if not metadata.get('file_name'):
                        metadata.get('file_name')
                    if str('') != backup_path.name:
                        raise ValueError('err_um_umb_backup_invalid')
                    if not metadata.get('size'):
                        metadata.get('size')
                expected_size = int(0)
                if expected_size <= 0 or backup_path.stat().st_size != expected_size:
                    raise ValueError('err_um_umb_backup_integrity')
                if not metadata.get('sha256'):
                    metadata.get('sha256')
                expected_hash = str('').strip().lower()
                if expected_hash or self._um_umb_sha256(backup_path) != expected_hash:
                    raise ValueError('err_um_umb_backup_integrity')
                return (backup_path, metadata)
                except ValueError:
                    exc = None
                    raise ValueError('err_um_umb_backup_invalid'), exc
                    exc = None
                    del exc
            except Exception:
                exc = None
                raise ValueError('err_um_umb_backup_invalid'), exc
                exc = None
                del exc



    
    def _record_successful_usermanager_umb_restore(self = None, *, backup_path, metadata, router_id, router_uid, users_count):
        '''تسجيل الاسترجاع محلياً في ملف النسخة وإعدادات التطبيق.'''
        restored_at = datetime.now(timezone.utc).astimezone().isoformat(timespec = 'seconds')
    # WARNING: Decompyle incomplete

    _um_umb_find_remote_file = (lambda session = None, names = None: files = session.resource('/file')for expected_name in names:
rows = files.get(name = expected_name)for row in candidates:
if not isinstance(row, dict):
continueif not row.get('name'):
row.get('name')if not str('').strip() == expected_name:
continueNone if isinstance(rows, dict) else names, candidates, expected_name''except TypeError:
continue)()
    _um_umb_wait_for_remote_file = (lambda cls = None, session = None, *, names, timeout_seconds: deadline = time.monotonic() + max(5, float(timeout_seconds))if time.monotonic() < deadline:
found = cls._um_umb_find_remote_file(session, names)if found:
foundNone.sleep(0.5)if time.monotonic() < deadline:
continue'')()
    _um_umb_remove_remote_file = (lambda router = None, remote_name = None: if not remote_name:
Nonesession = RouterOsApiSession(router = router, options = RouterOsOptions(socket_timeout = 15))files = session.resource('/file')rows = files.get(name = remote_name)if isinstance(rows, dict):
candidates = [
rows]else:
candidates = list(rows)for row in candidates:
if isinstance(row, dict):
if not row.get('name'):
row.get('name')if str('').strip() != remote_name:
continueif not row.get('.id'):
row.get('.id')if not row.get('id'):
row.get('id')row_id = str('').strip()if not row_id:
continuefiles.remove(numbers = row_id)None(None, None)Nonewith None:
if not None:
pass)()
    
    def _um_umb_download_remote(self = None, *, router, remote_name, local_path):
        access = None
        ftp = None
        temp_path = local_path.with_name(f'''.{local_path.name}.part''')
        suppress(Exception)
        temp_path.unlink()
        None(None, None)
    # WARNING: Decompyle incomplete

    
    def create_usermanager_umb_backup(self = None, *, router, router_id, initial_um_base, progress):
        '''إنشاء UMB بالأمر الرسمي ثم تنزيله والتحقق منه قبل اعتماده محلياً.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _um_umb_upload_local(self = None, *, router, local_path, remote_name, progress):
        access = None
        ftp = None
    # WARNING: Decompyle incomplete

    
    def _wait_for_usermanager_umb_restore_ready(self = None, *, router, um_base, progress, timeout_seconds, initial_wait_seconds, poll_interval_seconds):
        '''Probe real User Manager user access after ``database load``.

        The database menu itself can stay temporarily unavailable or return an
        unhelpful response after a restore. A successful user ``count-only`` is
        the actual readiness signal needed by the next verification step.
        '''
        started_at = time.monotonic()
        if not timeout_seconds:
            timeout_seconds
        deadline = started_at + max(10, float(0))
        attempt = 0
        last_error = None
        if not initial_wait_seconds:
            initial_wait_seconds
        time.sleep(max(0, float(0)))
    # WARNING: Decompyle incomplete

    
    def restore_usermanager_umb_backup(self = None, backup_info = None, *, target_router_id, allow_router_mismatch, progress):
        '''استرجاع UMB إلى الراوتر الهدف بعد فحص الملف وهوية الراوتر الحية.'''
        pass
    # WARNING: Decompyle incomplete

    
    def open_usermanager_umb_restore_dialog(self = None, backup_info = None, *, on_success):
        '''تأكيد واضح ثم استرجاع نسخة UMB إلى الراوتر المحدد حالياً.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _um_snapshot_backup_root(self = None):
        root = self.config.data_dir / 'um_db_backups'
        root.mkdir(parents = True, exist_ok = True)
        return root

    
    def um_snapshot_backup_scope_root(self = None, *, router_id, router_uid, create):
        (scoped_router_id, scoped_router_uid) = self._resolve_backup_router_scope(router_id = router_id, router_uid = router_uid)
        scope_key = self._backup_router_scope_key(router_id = scoped_router_id, router_uid = scoped_router_uid)
        target = self._um_snapshot_backup_root() / scope_key
    # WARNING: Decompyle incomplete

    
    def _next_um_snapshot_backup_dir(self = None, *, router_id, router_uid):
        root = self.um_snapshot_backup_scope_root(router_id = router_id, router_uid = router_uid, create = True)
        stamp = datetime.now().astimezone().strftime('%Y-%m-%d_%H-%M-%S')
        candidate = root / stamp
        index = 2
        if candidate.exists():
            candidate = root / f'''{stamp}_{index:02d}'''
            index += 1
            if candidate.exists():
                continue
        return candidate

    
    def list_um_snapshot_backups(self = None, *, limit, router_id, router_uid):
        '''List database snapshots belonging only to the active router.'''
        (scoped_router_id, scoped_router_uid) = self._resolve_backup_router_scope(router_id = router_id, router_uid = router_uid)
    # WARNING: Decompyle incomplete

    _um_snapshot_primary_db_name_rank = (lambda : {
'um5.sqlite': 0,
'sqldb': 1,
'user-manager.sqlite': 2,
'user-manager.db': 3 })()
    _is_um_snapshot_primary_db_path = (lambda cls = None, path = None: path.name.lower() in cls._um_snapshot_primary_db_name_rank())()
    _um_snapshot_db_sort_key = (lambda cls = None, base_dir = None, path = classmethod: name_rank = cls._um_snapshot_primary_db_name_rank().get(path.name.lower(), 99)try:
rel = path.relative_to(base_dir)parts = (lambda .0: pass# WARNING: Decompyle incomplete
)(rel.parts())
            if len(parts) == 1:
                location_rank = 0
            elif 'user-manager' in parts or 'user-manager5' in parts:
                location_rank = 1
            else:
                location_rank = 2
            return (name_rank, location_rank, len(parts), str(rel).lower())
        except Exception:
            rel = path
            continue

)()
    
    def _resolve_um_snapshot_backup_source(self = None, *, db_path, snapshot_dir):
        pass
    # WARNING: Decompyle incomplete

    
    def _prune_um_snapshot_backups(self = None, *, router_id, router_uid, keep_dir):
        '''Keep only the newest completed snapshot backup for one router.'''
        scope_root = self.um_snapshot_backup_scope_root(router_id = router_id, router_uid = router_uid)
        retained_dir = Path(keep_dir)
        for item in self.list_um_snapshot_backups(limit = None, router_id = router_id, router_uid = router_uid):
            if not item.get('dir_path'):
                item.get('dir_path')
            stale_dir_text = str('').strip()
            if not stale_dir_text:
                continue
            stale_dir = Path(stale_dir_text)
            if stale_dir == retained_dir or stale_dir.parent != scope_root:
                continue
            shutil.rmtree(stale_dir)
        return None
        except Exception:
            exc = None
            self.log_exception(exc, context = 'prune_um_snapshot_backups')
            exc = None
            del exc
            continue
            exc = None
            del exc

    
    def save_um_snapshot_backup(self = None, *, db_path, router_id, router_uid, snapshot_dir):
        '''حفظ أحدث قاعدة snapshot للراوتر واستبدال نسخته السابقة.'''
        source_db = self._resolve_um_snapshot_backup_source(db_path = db_path, snapshot_dir = snapshot_dir)
        if not source_db.exists() or source_db.is_file():
            raise FileNotFoundError(str(source_db))
        (scoped_router_id, scoped_router_uid) = self._resolve_backup_router_scope(router_id = router_id, router_uid = router_uid)
    # WARNING: Decompyle incomplete

    
    def get_last_um_snapshot_backup_info(self = None, *, router_id, router_uid):
        '''إرجاع آخر نسخة محفوظة تخص الراوتر النشط فقط.'''
        (scoped_router_id, scoped_router_uid) = self._resolve_backup_router_scope(router_id = router_id, router_uid = router_uid)
        payload = { }
        backups_by_router = self.settings.get('maintenance_last_um_backups_by_router')
        if isinstance(backups_by_router, dict):
            scope_key = self._backup_router_scope_key(router_id = scoped_router_id, router_uid = scoped_router_uid)
            scoped_payload = backups_by_router.get(scope_key)
            if isinstance(scoped_payload, dict) and self._backup_metadata_matches_router(scoped_payload, router_id = scoped_router_id, router_uid = scoped_router_uid):
                payload = dict(scoped_payload)
    # WARNING: Decompyle incomplete

    
    def _iter_um_storage_db_candidate_paths(self = None):
        '''إرجاع ملفات قاعدة User Manager المحلية الأقرب لآخر snapshot/backup معروف.'''
        info = self.get_last_um_snapshot_backup_info()
        candidates = []
    # WARNING: Decompyle incomplete

    
    def _read_um_storage_db_breakdown(self = None):
        '''قراءة أحجام ملف القاعدة الأساسي وملف WAL من آخر نسخة محلية إن وجدت.'''
        for db_path in self._iter_um_storage_db_candidate_paths():
            if not db_path.is_file():
                continue
            db_size = int(db_path.stat().st_size)
            wal_path = db_path.with_name(f'''{db_path.name}-wal''')
            wal_size = None
            wal_name = None
            if wal_path.is_file():
                wal_size = int(wal_path.stat().st_size)
                wal_name = wal_path.name
            
            return self._iter_um_storage_db_candidate_paths(), (db_path.name, db_size, wal_name, wal_size)
        return (None, None, None, None)
        except Exception:
            continue
        except Exception:
            None = None
            continue

    
    def _format_um_storage_db_size(self = None, total_bytes = None):
        '''تنسيق حجم قاعدة User Manager مع تفصيل ملفات SQLite/WAL عند توفرها محلياً.'''
        total_text = self.fmt_bytes(total_bytes)
        (db_name, db_size, wal_name, wal_size) = self._read_um_storage_db_breakdown()
        details = []
    # WARNING: Decompyle incomplete


__all__ = [
    'BackupsControllerMixin']
