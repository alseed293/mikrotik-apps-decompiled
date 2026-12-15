# Source Generated with Decompyle++
# File: usermanager_v7_snapshot.pyc (Python 3.12)

'''
Best-effort User Manager snapshot sync via FTP + local SQLite parsing.

المسار هذا مخصص للقراءة فقط:
- يسحب مجلد `user-manager` محلياً كنسخة snapshot/back-up.
- يقرأ `sqldb` محلياً لبناء بيانات المزامنة بدون استعلامات API كثيفة.
- عند الفشل يجب أن يكون المستدعي قادراً على الرجوع إلى مزامنة الـ API التقليدية.

ملاحظة مهمة:
- توثيق MikroTik الرسمي يذكر أن User Manager v7 يستخدم SQLite محلياً،
  لكن بنية الجداول نفسها ليست public API ثابتة. لذلك parser هنا best-effort.
'''
from __future__ import annotations
import ftplib
import ipaddress
import logging
import os
import shutil
import socket
import sqlite3
import subprocess
import sys
import time
import urllib.parse as urllib
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import suppress
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Iterable
from mkcards.domain.entities import Router
from mkcards.infra.text_encoding import decode_legacy_text
from mkcards.infra.mikrotik.temporary_ftp_firewall import FtpFirewallCandidateError, TemporaryFtpFirewallLease, install_ftp_passive_port_hook, is_ftp_firewall_candidate, probe_ftp_passive_data_path, temporary_ftp_firewall_access
from mkcards.infra.mikrotik.usermanager_v6_snapshot import load_v6_snapshot_db, load_v6_snapshot_sessions_page, sum_v6_snapshot_sessions_bytes
from mkcards.infra.mikrotik.usermanager_compat import UM_BASE_CANDIDATES, is_no_such_command_error, um_path
from mkcards.infra.mikrotik.routeros_version import detect_routeros_version
_SQLITE_SIDECAR_SUFFIXES = ('-wal', '-shm', '-journal')
_DEFAULT_RECENT_SNAPSHOT_MAX_AGE_S = 0
_DEFAULT_INTERNAL_RECENT_SNAPSHOT_MAX_AGE_S = 300
_DEFAULT_FTP_DOWNLOAD_BLOCK_SIZE = 16777216
_DEFAULT_FTP_SEGMENT_MIN_SIZE = 4194304
_UM_DATABASE_READ_ATTEMPTS = 3
_UM_DATABASE_READ_RETRY_DELAY_S = 0.5
_UM_DATABASE_NOT_READY_MESSAGES = ('database is not accessible, yet', 'database is not acceseble, yet', 'database is not accessibile, yet')
_PRIMARY_SNAPSHOT_DB_NAME_RANK = {
    'um5.sqlite': 0,
    'sqldb': 1,
    'user-manager.sqlite': 2,
    'user-manager.db': 3 }
_SNAPSHOT_INTEGRITY_CACHE: 'dict[str, tuple[int, int, bool]]' = { }

def _snapshot_core_tables_readable(conn = None):
    
    try:
        conn.execute('SELECT name FROM sqlite_master LIMIT 1').fetchone()
        for table_name in ('user', 'customer', 'session'):
            row = conn.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name = ? LIMIT 1", (table_name,)).fetchone()
            if row:
                cursor = conn.execute(f'''SELECT * FROM "{table_name}" NOT INDEXED''')
                if cursor.fetchmany(512) and cursor.fetchmany(512):
                    continue
        continue
        return True
    except Exception:
        return False
        except Exception:
            exc = None
            logging.getLogger('mkcards').warning('um_snapshot: core table unreadable db_table=%s error=%s', table_name, exc)
            exc = None
            del exc
            return False
            exc = None
            del exc



def _utcnow():
    return datetime.now(timezone.utc)

UmV7SnapshotSyncData = <NODE:12>()
_ManagedFtpAccess = <NODE:12>()
ResolvedUmDatabasePath = <NODE:12>()
_ResolvedUmDatabasePath = ResolvedUmDatabasePath

class _RouterOsCompatibleFtp(ftplib.FTP):
    pass
# WARNING: Decompyle incomplete


def _env_bool(name = dataclass(frozen = True), default = dataclass(frozen = True)):
    raw = os.environ.get(name)
# WARNING: Decompyle incomplete


def _env_int(name = None, default = None):
    raw = os.environ.get(name)
# WARNING: Decompyle incomplete


def _decode_raw_text(raw = None):
    if not decode_legacy_text(raw, strip = False):
        decode_legacy_text(raw, strip = False)
    return ''


def _decode_sqlite_text(raw = None):
    
    try:
        return raw.decode('utf-8')
    except UnicodeDecodeError:
        return 



def _connect_snapshot_db(db_path = None, *, timeout):
    conn = sqlite3.connect(str(db_path), timeout = timeout)
    conn.text_factory = _decode_sqlite_text
    return conn


def _snapshot_db_integrity_ok(db_path = None):
    if not db_path.is_file():
        return False
# WARNING: Decompyle incomplete


def is_local_snapshot_unreadable(db_path = None):
    '''Report a known read failure only while it matches the current file.

    An unsupported optional page reader can return None for a healthy legacy
    snapshot; that is different from a corrupt or unreadable database.
    '''
    cached = _SNAPSHOT_INTEGRITY_CACHE.get(str(db_path))
# WARNING: Decompyle incomplete


def _decode_text(value = None):
    pass
# WARNING: Decompyle incomplete


def _as_int(value = None):
    pass
# WARNING: Decompyle incomplete


def _as_bool(value = None):
    if isinstance(value, bool):
        return value
    if None(value, (int, float)):
        return bool(value)
    text = None(value)
# WARNING: Decompyle incomplete


def _normalize_epoch(value = None):
    if not _as_int(value):
        _as_int(value)
    num = 0
    if num <= 0:
        return 0
    if num > 0x2540BE400:
        num //= 1000
    return num


def _normalize_reasonable_epoch(value = None):
    num = _normalize_epoch(value)
    if  <= 946684800, num or 946684800, num <= 0xF4865700:
        return num
    return 0


def _decode_ip_blob(value = None):
    if not isinstance(value, (bytes, bytearray, memoryview)):
        return None
    raw = bytes(value)
    if raw or set(raw) == {
        0}:
        return None
    if len(raw) == 4:
        suppress(Exception)
        None(None, None)
        return 
    if None(raw) == 16 and hasattr(socket, 'inet_ntop'):
        suppress(Exception)
        None(None, None)
        return 
    with None:
        if not None:
            pass
    continue
    with None:
        if not None:
            pass


def _ipv4_prefix_blob(prefix = None):
    if not prefix:
        prefix
    parts = str('').strip().split('.')
    if len(parts) != 3:
        return None
# WARNING: Decompyle incomplete


def _ipv4_prefix_from_blob(value = None):
    if not isinstance(value, (bytes, bytearray, memoryview)):
        return None
    raw = bytes(value)
    if len(raw) < 3 or set(raw[:3]) == {
        0}:
        return None
    return (lambda .0: pass# WARNING: Decompyle incomplete
)(raw[:3]())


def _safe_name(value = None):
    if not value:
        value
    text = ''.strip()
    if not text:
        return 'router'
    out = []
    for ch in text:
        if ch.isalnum():
            out.append(ch.lower())
            continue
        out.append('_')
    slug = ''.join(out).strip('_')
    if not slug:
        slug
    return 'router'


def _snapshot_root(data_dir = None, router = None):
    pass
# WARNING: Decompyle incomplete


def _snapshot_root_candidates(data_dir = None, router = None):
    preferred = _snapshot_root(data_dir, router)
    out = [
        preferred]
    seen = {
        preferred}
    router_id = getattr(router, 'id', None)
# WARNING: Decompyle incomplete


def _list_snapshot_dirs(root = None):
    items = []
    suppress(Exception)
    for entry in root.iterdir():
        if not entry.is_dir():
            continue
        if not entry.name.startswith('snapshot_'):
            continue
        items.append(entry)
    None(None, None)
    items.sort(key = (lambda p: p.name), reverse = True)
    return items
    with None:
        if not None:
            pass
    continue


def local_snapshot_acquired_at(snapshot_dir = None):
    """Return the managed snapshot's acquisition start as naive UTC."""
    path = Path(snapshot_dir)
    if path.name == 'files':
        path.name == 'files'
        if path.parent.parent.parent.name == 'usermanager':
            path.parent.parent.parent.name == 'usermanager'
    cloud_files_dir = path.parent.parent.parent.parent.name == 'cloud-files'
    if cloud_files_dir:
        path = path.parent
    name = path.name
    if not name.startswith('snapshot_') and cloud_files_dir:
        stamp = name[len('snapshot_'):]
        fmt = '%Y%m%dT%H%M%SZ'
    elif path.parent.parent.name == 'usermanager' and path.parent.parent.parent.name == 'cloud-files':
        stamp = name
        fmt = '%Y%m%dT%H%M%S%fZ'
    else:
        return None
    
    try:
        acquired_at = datetime.strptime(stamp, fmt)
        if acquired_at.strftime(fmt) == stamp:
            return acquired_at
        return None
    except ValueError:
        return None



def _is_primary_snapshot_db_file(path = None):
    return path.name.lower() in _PRIMARY_SNAPSHOT_DB_NAME_RANK


def _snapshot_db_sort_key(base_dir = None, path = None):
    name = path.name.lower()
    name_rank = _PRIMARY_SNAPSHOT_DB_NAME_RANK.get(name, 99)
    
    try:
        rel = path.relative_to(base_dir)
        parts = (lambda .0: pass# WARNING: Decompyle incomplete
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



def _locate_db_in_dir(base_dir = None):
    pass
# WARNING: Decompyle incomplete


def _latest_snapshot(root = None):
    pass
# WARNING: Decompyle incomplete


def _latest_local_snapshot_source(router = None, *, data_dir):
    latest = None
# WARNING: Decompyle incomplete


def _purge_old_snapshots(root = None, *, keep):
    if keep < 1:
        keep = 1
    for old_dir in _list_snapshot_dirs(root)[keep:]:
        suppress(Exception)
        shutil.rmtree(old_dir)
        None(None, None)
    return None
    with None:
        if not None:
            pass
    continue


def _default_routeros_session_factory(*, router):
    RouterOsApiSession = RouterOsApiSession
    RouterOsOptions = RouterOsOptions
    import mkcards.infra.mikrotik.routeros_api
    return RouterOsApiSession(router = router, options = RouterOsOptions(socket_timeout = 8))


def _ftp_port_override():
    if not os.environ.get('MKCARDS_UM_SNAPSHOT_FTP_PORT'):
        os.environ.get('MKCARDS_UM_SNAPSHOT_FTP_PORT')
    raw = str('').strip()
    if not raw:
        return None
    
    try:
        value = int(raw)
        if value > 0:
            return value
        return None
    except Exception:
        return None



def _host_uses_domain_name(host = None):
    if not host:
        host
    text = str('').strip()
    if not text:
        return False
    if text.startswith('[') and text.endswith(']'):
        text = text[1:-1].strip()
    
    try:
        ipaddress.ip_address(text)
        return False
    except Exception:
        return True



def _should_manage_ftp_service(*, router, ftp_host, manage_service_default):
    manage_service = _env_bool('MKCARDS_UM_SNAPSHOT_MANAGE_FTP_SERVICE', manage_service_default)
    if not manage_service:
        return False
    if not getattr(router, 'host', ''):
        getattr(router, 'host', '')
    router_host = str('').strip()
    if not ftp_host:
        ftp_host
    ftp_host_clean = str('').strip()
    if ftp_host_clean == router_host:
        return True
    return _env_bool('MKCARDS_UM_SNAPSHOT_MANAGE_FTP_SERVICE_REMOTE_HOST', False)


def _ros_set(resource = None, rid = None, payload = None, *, name):
    attempts = []
# WARNING: Decompyle incomplete


def _read_ftp_service_row(session = None):
    rows = session.resource('/ip/service').get()
    if isinstance(rows, dict):
        rows = [
            rows]
    if not isinstance(rows, list):
        rows = []
    for row in rows:
        if not isinstance(row, dict):
            continue
        if not row.get('name'):
            row.get('name')
        service_name = _decode_text(row.get('service'))
        if not service_name:
            service_name
        if str('').strip().lower() != 'ftp':
            continue
        if not row.get('.id'):
            row.get('.id')
        rid = _decode_text(row.get('id'))
        port = _as_int(row.get('port'))
        disabled = _as_bool(row.get('disabled'))
        if not service_name:
            service_name
        
        return rows, (rid, 'ftp', port, bool(disabled))
    raise RuntimeError('RouterOS FTP service row not found')


def _first_mapping(rows = None):
    if isinstance(rows, dict):
        return rows
    if None(rows, list):
        for row in rows:
            if not isinstance(row, dict):
                continue
            
            return rows, row


def _usermanager_database_api_path(*, routeros_is_v7):
    if routeros_is_v7:
        return '/user-manager/database'


def _usermanager_database_api_paths(*, routeros_is_v7):
    """Return the version-preferred path followed by the compatibility path.

    RouterOS' major version is a useful ordering hint, but it is not proof of
    the installed User Manager command tree.  Probe both known read-only
    database resources and only fall through when RouterOS explicitly reports
    that the command path does not exist.
    """
    preferred = _usermanager_database_api_path(routeros_is_v7 = routeros_is_v7)
    candidates = [
        preferred]
    for base in UM_BASE_CANDIDATES:
        candidate = um_path(base, 'database')
        if not candidate not in candidates:
            continue
        candidates.append(candidate)
    return tuple(candidates)


def _is_um_database_temporarily_unavailable(exc = None):
    pass
# WARNING: Decompyle incomplete


def _read_usermanager_database_row(session = None, api_path = None):
    log = logging.getLogger('mkcards')
    attempts = max(1, int(_UM_DATABASE_READ_ATTEMPTS))
    for attempt in range(1, attempts + 1):
        
        return range(1, attempts + 1), _first_mapping(session.resource(api_path).get())
    return None
    except Exception:
        if _is_um_database_temporarily_unavailable(exc) or attempt >= attempts:
            raise 
        log.info('um_snapshot: database not ready api=%s attempt=%s/%s', api_path, attempt, attempts)
        time.sleep(_UM_DATABASE_READ_RETRY_DELAY_S)
        None = None
        del exc
        continue
        exc = None
        del exc


def _db_path_to_ftp_dir(value = None):
    if not value:
        value
    text = str('').strip().replace('\\', '/')
    if not text:
        raise ValueError('User Manager database db-path is empty')
    parsed = urllib.parse.urlparse(text)
    if parsed.scheme and parsed.path:
        text = parsed.path
# WARNING: Decompyle incomplete


def resolve_usermanager_database_path(router = None, *, routeros_is_v7, session_factory):
    if not session_factory:
        session_factory
    session_factory = _default_routeros_session_factory
    session = session_factory(router = router)
    version_info = None
# WARNING: Decompyle incomplete


def _resolve_usermanager_database_ftp_dir(router = None, *, routeros_is_v7, session_factory):
    '''Backward-compatible alias for the public path-only resolver.'''
    return resolve_usermanager_database_path(router, routeros_is_v7 = routeros_is_v7, session_factory = session_factory)


def _prepare_ftp_access(router = None, *, session_factory):
    log = logging.getLogger('mkcards')
    if not os.environ.get('MKCARDS_UM_SNAPSHOT_FTP_HOST'):
        os.environ.get('MKCARDS_UM_SNAPSHOT_FTP_HOST')
    host = router.host
    if not os.environ.get('MKCARDS_UM_SNAPSHOT_FTP_USER'):
        os.environ.get('MKCARDS_UM_SNAPSHOT_FTP_USER')
    user = router.username
    if not os.environ.get('MKCARDS_UM_SNAPSHOT_FTP_PASSWORD'):
        os.environ.get('MKCARDS_UM_SNAPSHOT_FTP_PASSWORD')
    password = router.password
    passive = _env_bool('MKCARDS_UM_SNAPSHOT_FTP_PASSIVE', True)
    port_override = _ftp_port_override()
    domain_host = _host_uses_domain_name(host)
# WARNING: Decompyle incomplete


def _restore_ftp_access(router = None, access = None, *, session_factory):
    if not access.temporarily_enabled and access.disable_after_use:
        return None
    if not access.service_id:
        return None
    if not session_factory:
        session_factory
    session_factory = _default_routeros_session_factory
    session = session_factory(router = router)
    if not access.service_name:
        access.service_name
    _ros_set(session.resource('/ip/service'), access.service_id, {
        'disabled': 'yes' }, name = 'ftp')
    None(None, None)
    return None
    with None:
        if not None:
            pass


def _can_use_temporary_ftp_firewall(access = None):
    router = access.router
# WARNING: Decompyle incomplete


def _activate_ftp_data_firewall(ftp = None, access = None):
    firewall_context = temporary_ftp_firewall_access(router = access.router, ftp_port = access.port, session_factory = access.session_factory)
    lease = firewall_context.__enter__()
    
    try:
        setattr(ftp, '_mkcards_temporary_ftp_firewall', firewall_context)
        if not install_ftp_passive_port_hook(ftp, lease):
            raise RuntimeError('FTP connection cannot install a passive port hook')
        logging.getLogger('mkcards').info('um_snapshot: temporary FTP firewall data fallback active router_id=%s port=%s', getattr(access.router, 'id', None), access.port)
        return None
    except Exception:
        suppress(Exception)
        setattr(ftp, '_mkcards_temporary_ftp_firewall', None)
        None(None, None)
    except:
        with None:
            if not None:
                pass

    firewall_context.__exit__(None, None, None)
    raise 


def _open_ftp_once(access = None, *, probe_passive, firewall_lease):
    ftp = _RouterOsCompatibleFtp()
# WARNING: Decompyle incomplete


def _connect_ftp(access = None, *, probe_passive):
    default_attempts = 6 if access.temporarily_enabled else 2
    attempts = max(1, _env_int('MKCARDS_UM_SNAPSHOT_FTP_CONNECT_ATTEMPTS', default_attempts))
    retry_delay_s = max(0, float(_env_int('MKCARDS_UM_SNAPSHOT_FTP_CONNECT_RETRY_DELAY_MS', 350)) / 1000)
    last_exc = None
    for attempt in range(1, attempts + 1):
        
        return range(1, attempts + 1), _open_ftp_once(access, probe_passive = probe_passive)
# WARNING: Decompyle incomplete


def _close_ftp_connection(ftp = None, *, context):
    pass
# WARNING: Decompyle incomplete


def _curl_config_quote(value = None):
    if not value:
        value
    text = str('')
    return text.replace('\\', '\\\\').replace('"', '\\"')


def _curl_ftp_url(access = None, remote_path = None):
    if not access.host:
        access.host
    host = str('').strip()
    if ':' in host:
        if not host.startswith('[') or host.endswith(']'):
            host = f'''[{host}]'''
    if not remote_path:
        remote_path
    path = urllib.parse.quote(str('').lstrip('/'), safe = '/')
    return f'''ftp://{host}:{int(access.port)}/{path}'''


def _curl_ftp_binary():
    if not _env_bool('MKCARDS_UM_SNAPSHOT_USE_CURL', os.name == 'nt'):
        return None
    if not shutil.which('curl.exe'):
        shutil.which('curl.exe')
    return shutil.which('curl')


def _single_ftp_session_mode():
    default_val = False if 'pytest' in sys.modules or 'unittest' in sys.modules else True
    return _env_bool('MKCARDS_UM_SNAPSHOT_SINGLE_FTP_SESSION', default_val)


def _windows_hidden_subprocess_kwargs():
    if os.name != 'nt':
        return { }
    kwargs = {
        None: getattr(subprocess, 'CREATE_NO_WINDOW', 0) }
    startupinfo_cls = getattr(subprocess, 'STARTUPINFO', None)
# WARNING: Decompyle incomplete


def _download_file_with_curl(access = None, *, remote_path, local_path, block_size, log_failure):
    curl = _curl_ftp_binary()
    if not curl:
        return False
    local_path.parent.mkdir(parents = True, exist_ok = True)
    url = _curl_ftp_url(access, remote_path)
    if not access.timeout_s:
        access.timeout_s
    timeout_s = max(1, int(float(20)))
    domain_host = _host_uses_domain_name(access.host)
    default_max_time_s = 1800 if domain_host else 240
    max_time_s = max(timeout_s + 30, _env_int('MKCARDS_UM_SNAPSHOT_CURL_MAX_TIME', default_max_time_s))
    args = [
        curl,
        '--fail',
        '--silent',
        '--show-error',
        '--connect-timeout',
        str(timeout_s),
        '--max-time',
        str(max_time_s),
        '--ftp-method',
        'nocwd',
        '--output',
        str(local_path),
        '--config',
        '-']
    if access.passive:
        args.append('--ftp-pasv')
    else:
        args.extend([
            '--ftp-port',
            '-'])
    args.append(url)
    config = f'''user = "{_curl_config_quote(access.user)}:{_curl_config_quote(access.password)}"\n'''
    started = time.monotonic()
# WARNING: Decompyle incomplete


def _download_optional_sqlite_sidecars_with_curl(access = None, *, remote_path, local_path, block_size):
    if not _env_bool('MKCARDS_UM_SNAPSHOT_DOWNLOAD_SIDECARS', True):
        return []
    if not remote_path:
        remote_path
    (parent, _sep, filename) = None('').rpartition('/')
    if not parent:
        parent
    remote_dir = '/'
    if not filename:
        filename
    base_name = str('').strip()
    if not base_name:
        return []
    downloaded = None
    for suffix in _SQLITE_SIDECAR_SUFFIXES:
        sidecar_remote_path = _remote_join(remote_dir, f'''{base_name}{suffix}''')
        sidecar_local_path = local_path.with_name(f'''{local_path.name}{suffix}''')
        if not _download_file_with_curl(access, remote_path = sidecar_remote_path, local_path = sidecar_local_path, block_size = block_size, log_failure = False):
            continue
        downloaded.append(sidecar_local_path)
    return downloaded


def _known_remote_db_paths(root = None, remote_dir = None):
    pass
# WARNING: Decompyle incomplete


def _download_known_db_with_curl(access = None, *, root, remote_dir, tmp_dir):
    pass
# WARNING: Decompyle incomplete


def _list_remote(ftp = None, path = None):
