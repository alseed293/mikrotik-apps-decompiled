# Source Generated with Decompyle++
# File: usermanager_v6_snapshot.pyc (Python 3.12)

'''Dedicated snapshot parser for legacy User Manager v6 / UM5 layouts.

هذا المسار معزول عن parser الخاص بـ v7 حتى يبقى اختلاف schema داخل طبقة مستقلة:
- جداول users/profiles في UM5 تأتي غالباً برسائل M2 داخل عمود `msg`.
- جداول session قد تظهر بشكل flat واضح، أو بشكل حقول رقمية/hex في بعض نسخ UM5.
'''
from __future__ import annotations
import re
import socket
import sqlite3
from collections.abc import Iterable
from contextlib import suppress
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from mkcards.infra.text_encoding import decode_legacy_text
UmV6SnapshotSyncData = <NODE:12>()
_M2Record = <NODE:12>()
_M2_TYPE_BOOLEAN = 0
_M2_TYPE_SHORT_LENGTH = 16777216
_M2_TYPE_UINT32 = 134217728
_M2_TYPE_UINT64 = 268435456
_M2_TYPE_UINT128 = 402653184
_M2_TYPE_STRING = 536870912
_M2_TYPE_RAW = 805306368
_M2_TYPE_UINT32_ARRAY = 0x88000000
_M2_TYPE_MESSAGE_ARRAY = 0xA8000000
_UM5_USER_ALLOWED_KEYS = {
    1,
    16646145,
    2,
    3,
    4,
    5,
    8,
    16646153,
    16646160,
    500,
    501,
    502}
_UM5_PROFILE_ALLOWED_KEYS = {
    1,
    16646145,
    2,
    3,
    4,
    16646153,
    16646160}
_UM5_USERPROFILE_ALLOWED_KEYS = {
    1,
    16646145,
    2,
    3,
    4}
_UM5_LIMITATION_ALLOWED_KEYS = {
    1,
    16646145,
    2,
    3,
    16646153,
    16646160,
    80,
    81,
    82,
    83,
    84,
    85,
    86,
    87,
    88,
    89,
    90}
_UM5_PROFILELIMIT_ALLOWED_KEYS = {
    1,
    16646145,
    2,
    3,
    16646153}
_MKCARDS_CREATED_RE = re.compile('mkcards_created\\s*[:=]\\s*([0-9]{4}-[0-9]{2}-[0-9]{2}(?:[ T][0-9]{2}:[0-9]{2}(?::[0-9]{2})?)?)')
_MIN_REASONABLE_EPOCH = 946684800
_MAX_REASONABLE_EPOCH = 0xF4865700

def _decode_raw_text(raw = None):
    if not decode_legacy_text(raw, strip = False):
        decode_legacy_text(raw, strip = False)
    return ''


def _decode_sqlite_text(raw = None):
    return _decode_raw_text(raw)


def _connect_snapshot_db(db_path = None, *, timeout):
    conn = sqlite3.connect(str(db_path), timeout = timeout)
    conn.text_factory = _decode_sqlite_text
    return conn


def _decode_text(value = None):
    pass
# WARNING: Decompyle incomplete


def _as_int(value = None):
    pass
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
    if num < _MIN_REASONABLE_EPOCH or num > _MAX_REASONABLE_EPOCH:
        return 0
    return num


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


def _decode_ipv4_int(value = None):
    num = _as_int(value)
# WARNING: Decompyle incomplete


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


def _table_exists(conn = None, name = None):
    row = conn.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name = ? LIMIT 1", (name,)).fetchone()
    return bool(row)


def _read_rows(conn = None, sql = None):
    return conn.execute(sql).fetchall()


def _table_columns(conn = None, name = None):
    out = set()
    suppress(Exception)
    rows = conn.execute(f'''PRAGMA table_info("{name}")''').fetchall()
    for row in rows:
        col_name = row['name'] if isinstance(row, sqlite3.Row) else row[1]
        if not col_name:
            col_name
        text = str('').strip()
        if not text:
            continue
        out.add(text)
    None(None, None)
    return out
    with None:
        if not None:
            pass
    return out


def _parse_m2_record_at(raw = None, start = None):
    if not isinstance(raw, (bytes, bytearray, memoryview)):
        return None
    data = bytes(raw)
    if start < 0 or start >= len(data):
        return None
    idx = start
    record = _M2Record(bools = { }, u32s = { }, u64s = { }, u128s = { }, strings = { }, raws = { }, u32_arrays = { })
    
    try:
        if len(data) - idx > 4:
            var_type_name = int.from_bytes(data[idx:idx + 4], 'little')
            idx += 4
            var_type = var_type_name & 0xF8000000
            var_name = var_type_name & 16777215
            if var_type == _M2_TYPE_BOOLEAN:
                record.bools[var_name] = bool(var_type_name & _M2_TYPE_SHORT_LENGTH)
                continue
            if var_type == _M2_TYPE_UINT32:
                if var_type_name & _M2_TYPE_SHORT_LENGTH:
                    if idx >= len(data):
                        return None
                        
                        try:
                            record.u32s[var_name] = int(data[idx])
                            idx += 1
                        if len(data) - idx < 4:
                            return None
                            
                            try:
                                record.u32s[var_name] = int.from_bytes(data[idx:idx + 4], 'little')
                                idx += 4
                                continue
                                if var_type == _M2_TYPE_UINT64:
                                    if var_type_name & _M2_TYPE_SHORT_LENGTH:
                                        if idx >= len(data):
                                            return None
                                            
                                            try:
                                                raw_len = int(data[idx])
                                                idx += 1
                                                if raw_len <= 0 or len(data) - idx < raw_len:
                                                    return None
                                                    
                                                    try:
                                                        record.u64s[var_name] = int.from_bytes(data[idx:idx + raw_len], 'little')
                                                        idx += raw_len
                                                    if len(data) - idx < 8:
                                                        return None
                                                        
                                                        try:
                                                            record.u64s[var_name] = int.from_bytes(data[idx:idx + 8], 'little')
                                                            idx += 8
                                                            continue
                                                            if var_type == _M2_TYPE_UINT128:
                                                                raw_len = 16
                                                                if var_type_name & _M2_TYPE_SHORT_LENGTH:
                                                                    if idx >= len(data):
                                                                        return None
                                                                        
                                                                        try:
                                                                            raw_len = int(data[idx])
                                                                            idx += 1
                                                                            if raw_len <= 0 or len(data) - idx < raw_len:
                                                                                return None
                                                                                
                                                                                try:
                                                                                    record.u128s[var_name] = data[idx:idx + raw_len]
                                                                                    idx += raw_len
                                                                                    continue
                                                                                    if var_type in {
                                                                                        _M2_TYPE_STRING,
                                                                                        _M2_TYPE_RAW}:
                                                                                        if var_type_name & _M2_TYPE_SHORT_LENGTH:
                                                                                            if idx >= len(data):
                                                                                                return None
                                                                                                
                                                                                                try:
                                                                                                    raw_len = int(data[idx])
                                                                                                    idx += 1
                                                                                                if len(data) - idx < 2:
                                                                                                    return None
                                                                                                    
                                                                                                    try:
                                                                                                        raw_len = int.from_bytes(data[idx:idx + 2], 'little')
                                                                                                        idx += 2
                                                                                                        if raw_len < 0 or len(data) - idx < raw_len:
                                                                                                            return None
                                                                                                            
                                                                                                            try:
                                                                                                                value = data[idx:idx + raw_len]
                                                                                                                idx += raw_len
                                                                                                                if var_type == _M2_TYPE_STRING:
                                                                                                                    record.strings[var_name] = value
                                                                                                                else:
                                                                                                                    record.raws[var_name] = value
                                                                                                                continue
                                                                                                                if var_type == _M2_TYPE_UINT32_ARRAY:
                                                                                                                    if len(data) - idx < 2:
                                                                                                                        return None
                                                                                                                        
                                                                                                                        try:
                                                                                                                            count = int.from_bytes(data[idx:idx + 2], 'little')
                                                                                                                            idx += 2
                                                                                                                            values = []
                                                                                                                            for _ in range(count):
                                                                                                                                if len(data) - idx < 4:
                                                                                                                                    range(count)
                                                                                                                                    return None
                                                                                                                                    
                                                                                                                                    try:
                                                                                                                                        values.append(int.from_bytes(data[idx:idx + 4], 'little'))
                                                                                                                                        idx += 4
                                                                                                                                        continue
                                                                                                                                        record.u32_arrays[var_name] = values
                                                                                                                                        continue
                                                                                                                                        if var_type == _M2_TYPE_MESSAGE_ARRAY:
                                                                                                                                            if var_type_name & _M2_TYPE_SHORT_LENGTH:
                                                                                                                                                if idx >= len(data):
                                                                                                                                                    return None
                                                                                                                                                    
                                                                                                                                                    try:
                                                                                                                                                        raw_len = int(data[idx])
                                                                                                                                                        idx += 1
                                                                                                                                                    if len(data) - idx < 2:
                                                                                                                                                        return None
                                                                                                                                                        
                                                                                                                                                        try:
                                                                                                                                                            raw_len = int.from_bytes(data[idx:idx + 2], 'little')
                                                                                                                                                            idx += 2
                                                                                                                                                            if raw_len < 0 or len(data) - idx < raw_len:
                                                                                                                                                                return None
                                                                                                                                                                
                                                                                                                                                                try:
                                                                                                                                                                    idx += raw_len
                                                                                                                                                                    continue
                                                                                                                                                                    return None
                                                                                                                                                                    if idx == len(data):
                                                                                                                                                                        return record
                                                                                                                                                                    return None
                                                                                                                                                                except Exception:
                                                                                                                                                                    return None


















def _m2_record_keys(record = None):
    return set(record.bools) | set(record.u32s) | set(record.u64s) | set(record.u128s) | set(record.strings) | set(record.raws) | set(record.u32_arrays)


def _pick_um5_record(raw = None, *, allowed_keys, preferred_string_keys, preferred_numeric_keys):
    best = None
    max_start = min(32, max(0, len(raw) - 4))
# WARNING: Decompyle incomplete


def _m2_text(record = None, *keys):
    pass
# WARNING: Decompyle incomplete


def _m2_number(record = None, *keys):
    pass
# WARNING: Decompyle incomplete


def _extract_comment_created_epoch(comment = None):
    text = _decode_text(comment)
    if not text:
        return 0
    match = _MKCARDS_CREATED_RE.search(text)
    if not match:
        return 0
    if not match.group(1):
        match.group(1)
    raw = str('').strip().replace('T', ' ')
    if not raw:
        return 0
    
    try:
        dt = datetime.fromisoformat(raw)
        return _normalize_reasonable_epoch(int(dt.timestamp()))
    except Exception:
        for fmt in ('%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M', '%Y-%m-%d'):
            suppress(Exception)
            dt = datetime.strptime(raw, fmt)
            None(None, None)
            ('%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M', '%Y-%m-%d')
        with None:
            if not None:
                pass
        continue
        return 0

    continue


def _collect_v6_userprofile_created_epochs(conn = None):
    created_by_user = { }
    if not _table_exists(conn, 'userprofile'):
        return created_by_user
    rows = None(conn, 'SELECT id, msg FROM "userprofile" ORDER BY id DESC')
# WARNING: Decompyle incomplete


def load_v6_snapshot_created_by_username(*, db_path):
    conn = _connect_snapshot_db(db_path, timeout = 5)
    conn.row_factory = sqlite3.Row
    
    try:
        if not _table_exists(conn, 'user'):
            conn.close()
            return { }
        profile_created_by_user = None(conn)
        out = { }
        user_rows = _read_rows(conn, 'SELECT id, msg FROM "user" ORDER BY id ASC')
        for row in user_rows:
            parsed = _pick_um5_record(row['msg'], allowed_keys = _UM5_USER_ALLOWED_KEYS, preferred_string_keys = (16646160,), preferred_numeric_keys = (16646145, 500, 501, 502))
            username = _m2_text(parsed, 16646160)
            if not username:
                continue
            if not _as_int(row['id']):
                _as_int(row['id'])
                if not _m2_number(parsed, 16646145):
                    _m2_number(parsed, 16646145)
            user_id = 0
            if user_id <= 0:
                continue
            comment_created = _extract_comment_created_epoch(_m2_text(parsed, 16646153))
            if not comment_created:
                comment_created
            created_epoch = profile_created_by_user.get(int(user_id), 0)
            if not created_epoch > 0:
                continue
                
                try:
                    out[username] = created_epoch
                    continue
                    conn.close()
                    return out
                except:
                    conn.close()




def load_v6_snapshot_userprofile_created_by_username(*, db_path):
    '''Return UM5 addition timestamps sourced strictly from ``userprofile``.'''
    conn = _connect_snapshot_db(db_path, timeout = 5)
    conn.row_factory = sqlite3.Row
    
    try:
        if not _table_exists(conn, 'user'):
            conn.close()
            return { }
        profile_created_by_user = None(conn)
        out = { }
        for row in _read_rows(conn, 'SELECT id, msg FROM "user" ORDER BY id ASC'):
            parsed = _pick_um5_record(row['msg'], allowed_keys = _UM5_USER_ALLOWED_KEYS, preferred_string_keys = (16646160,), preferred_numeric_keys = (16646145, 500, 501, 502))
            username = _m2_text(parsed, 16646160)
            if not _as_int(row['id']):
                _as_int(row['id'])
                if not _m2_number(parsed, 16646145):
                    _m2_number(parsed, 16646145)
            user_id = 0
            created_epoch = profile_created_by_user.get(int(user_id), 0) if user_id > 0 else 0
            if not username:
                continue
                
                try:
                    if not created_epoch > 0:
                        continue
                        
                        try:
                            out[username] = created_epoch
                            continue
                            conn.close()
                            return out
                        except:
                            conn.close()





def _star_id(value = None):
    return f'''*{max(0, int(value)):X}'''


def _load_flat_sessions(conn = None, *, user_id_to_username):
    pass
# WARNING: Decompyle incomplete


def _load_numeric_sessions(conn = None, *, user_id_to_username):
    pass
# WARNING: Decompyle incomplete


def _load_v6_user_id_to_username(conn = None, *, user_ids):
    out = { }
    if not user_ids:
        user_ids
# WARNING: Decompyle incomplete


def load_v6_snapshot_selected_session_usage(*, db_path, user_ids, include_user_counters):
    '''Read display-only session totals and current identities for selected UM5 users.

    Aggregate in SQLite instead of loading session rows. Optional cumulative
    user counters remain usable when sessions are absent; overlapping sources
    are compared, never added. Missing measurements stay unknown, while present
    columns containing NULL represent zero usage. The snapshot is read-only.
    '''
    selected_ids = set()
# WARNING: Decompyle incomplete


def _load_flat_sessions_page(conn = None, *, user_id_to_username, limit, offset, sort_desc, where_sql, params):
    pass
# WARNING: Decompyle incomplete


def _load_numeric_sessions_page(conn = None, *, user_id_to_username, limit, offset, sort_desc, where_sql, params):
    pass
# WARNING: Decompyle incomplete


def load_v6_snapshot_sessions_page(*, db_path, limit, offset, sort_desc, date_from, date_to, search_term, search_field, address_prefix):
    conn = _connect_snapshot_db(db_path, timeout = 5)
    conn.row_factory = sqlite3.Row
# WARNING: Decompyle incomplete


def sum_v6_snapshot_sessions_bytes(*, db_path, date_from, date_to, search_term, search_field, address_prefix):
    conn = _connect_snapshot_db(db_path, timeout = 5)
    conn.row_factory = sqlite3.Row
# WARNING: Decompyle incomplete


def load_v6_snapshot_db(*, db_path, include_sessions, snapshot_dir):
    conn = _connect_snapshot_db(db_path, timeout = 5)
    conn.row_factory = sqlite3.Row
# WARNING: Decompyle incomplete

__all__ = [
    'UmV6SnapshotSyncData',
    '_connect_snapshot_db',
    '_decode_sqlite_text',
    'load_v6_snapshot_created_by_username',
    'load_v6_snapshot_sessions_page',
    'load_v6_snapshot_selected_session_usage',
    'load_v6_snapshot_db']
